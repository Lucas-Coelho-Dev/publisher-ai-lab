<#
.SYNOPSIS
    Verifica a consistencia do Publisher AI Lab e mostra um resumo do estado.
.DESCRIPTION
    Le config/stages.json e todos os status.json em research/ e books/.
    Nao altera nenhum arquivo. Compativel com Windows PowerShell 5.1 e PowerShell 7.
    Codigo de saida: 0 sem erros, 1 com erros.
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File tools\check-project.ps1
#>
[CmdletBinding()]
param(
    [string]$Root = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = 'Stop'
$script:Errors = New-Object System.Collections.Generic.List[string]
$script:Warnings = New-Object System.Collections.Generic.List[string]

function Add-Err([string]$msg) { $script:Errors.Add($msg) }
function Add-Warn([string]$msg) { $script:Warnings.Add($msg) }

function Read-Json([string]$path) {
    try {
        $text = [System.IO.File]::ReadAllText($path, [System.Text.Encoding]::UTF8)
        return ($text | ConvertFrom-Json)
    } catch {
        Add-Err ("JSON invalido: {0} ({1})" -f $path, $_.Exception.Message)
        return $null
    }
}

function Has-Prop($obj, [string]$name) {
    return ($null -ne $obj) -and ($obj.PSObject.Properties.Name -contains $name)
}

# ---------- Configuracao ----------
$configFiles = @('stages.json', 'scoring-model.json', 'markets.json', 'bible-policy.json', 'kdp-reference.json')
foreach ($f in $configFiles) {
    $p = Join-Path $Root (Join-Path 'config' $f)
    if (-not (Test-Path -LiteralPath $p)) { Add-Err "Arquivo de configuracao ausente: config/$f" } else { [void](Read-Json $p) }
}

$stagesCfg = Read-Json (Join-Path $Root 'config/stages.json')
if ($null -eq $stagesCfg) {
    Write-Host 'Nao foi possivel ler config/stages.json. Verificacao interrompida.' -ForegroundColor Red
    exit 1
}
$validStatus = @($stagesCfg.status_values)

$scoring = Read-Json (Join-Path $Root 'config/scoring-model.json')
if ($null -ne $scoring) {
    $sum = 0
    foreach ($c in $scoring.criteria) { $sum += [int]$c.weight }
    if ($sum -ne 100) { Add-Err "config/scoring-model.json: pesos somam $sum (esperado 100)" }
}

$kdpRef = Read-Json (Join-Path $Root 'config/kdp-reference.json')
if ($null -ne $kdpRef -and (Has-Prop $kdpRef 'paperback_royalty')) {
    $va = $kdpRef.paperback_royalty.verified_at
    if ($va) {
        $age = ((Get-Date) - [datetime]::ParseExact($va, 'yyyy-MM-dd', $null)).Days
        if ($age -gt 90) { Add-Warn "config/kdp-reference.json: royalties conferidos ha $age dias. Reconferir no KDP." }
    }
}

$agentsDir = Join-Path $Root '.claude/agents'
$knownAgents = @('coordinator', 'operator', 'claude', 'auto-checklist')
if (Test-Path -LiteralPath $agentsDir) {
    $knownAgents += (Get-ChildItem -LiteralPath $agentsDir -Filter '*.md' | ForEach-Object { $_.BaseName })
}
foreach ($pipeName in @('research', 'book')) {
    foreach ($st in $stagesCfg.pipelines.$pipeName) {
        if ($knownAgents -notcontains $st.agent) { Add-Err ("config/stages.json: etapa {0} usa agente inexistente '{1}'" -f $st.id, $st.agent) }
        foreach ($o in @($st.outputs) + @($st.inputs)) {
            if (-not $o) { continue }
            $tpl = Join-Path $Root (Join-Path (Join-Path 'templates' $pipeName) $o)
            if (-not (Test-Path -LiteralPath $tpl)) { Add-Err ("config/stages.json: {0} cita '{1}', que nao existe em templates/{2}/" -f $st.id, $o, $pipeName) }
        }
    }
}

# ---------- Itens ----------
$summary = New-Object System.Collections.Generic.List[object]
$approvedResearch = @{}

function Test-Item([string]$dir, [string]$expectedType) {
    $statusPath = Join-Path $dir 'status.json'
    $name = Split-Path -Leaf $dir
    $rel = "{0}/{1}" -f ($(if ($expectedType -eq 'book') { 'books' } else { 'research' })), $name
    if (-not (Test-Path -LiteralPath $statusPath)) { Add-Err "$rel sem status.json"; return }
    $s = Read-Json $statusPath
    if ($null -eq $s) { return }

    if ($s.type -ne $expectedType) { Add-Err "$rel/status.json: type '$($s.type)' (esperado '$expectedType')" }
    if ($s.id -ne $name) { Add-Err "$rel/status.json: id '$($s.id)' diferente do nome da pasta" }
    $idPattern = $(if ($expectedType -eq 'book') { '^B\d{4}-[a-z0-9-]+$' } else { '^N\d{4}-[a-z0-9-]+$' })
    if ($name -notmatch $idPattern) { Add-Warn "$rel`: nome fora do padrao ($idPattern)" }

    $pipeline = @($stagesCfg.pipelines.$expectedType)
    $stageIds = @($pipeline | ForEach-Object { $_.id })
    if ($stageIds -notcontains $s.current_stage) { Add-Err "$rel/status.json: current_stage '$($s.current_stage)' nao existe em config/stages.json" }

    $previousApproved = $true
    foreach ($st in $pipeline) {
        if (-not (Has-Prop $s.stages $st.id)) { Add-Err "$rel/status.json: falta a etapa $($st.id) em 'stages'"; continue }
        $entry = $s.stages.($st.id)
        if ($validStatus -notcontains $entry.status) { Add-Err "$rel`: etapa $($st.id) com status invalido '$($entry.status)'" }

        if ($entry.status -eq 'approved') {
            if (-not $previousApproved -and -not $st.per_edition) { Add-Warn "$rel`: $($st.id) aprovada antes de etapa anterior" }
            if ($st.gate -ne 'none') {
                if (-not $entry.approved_by -or $entry.approved_by -eq 'auto-checklist' -or $knownAgents -contains $entry.approved_by) {
                    Add-Err "$rel`: $($st.id) exige aprovacao humana, mas approved_by='$($entry.approved_by)'"
                }
            }
            if (-not $entry.approved_at) { Add-Err "$rel`: $($st.id) aprovada sem approved_at" }
            if ($st.gate -eq 'reviewer+human' -and -not $st.per_edition) {
                if (-not ($entry.reviewer_verdict -match '^APROVADO')) { Add-Err "$rel`: $($st.id) aprovada sem reviewer_verdict APROVADO" }
            }
            foreach ($o in $st.outputs) {
                $op = Join-Path $dir $o
                if (-not (Test-Path -LiteralPath $op)) { Add-Err "$rel`: $($st.id) aprovada, mas falta $o"; continue }
                if ($o -like '*.md') {
                    $txt = [System.IO.File]::ReadAllText($op, [System.Text.Encoding]::UTF8)
                    if ($txt -match 'PREENCHER') { Add-Warn "$rel`: $o ainda contem PREENCHER (etapa $($st.id) aprovada)" }
                }
            }
        } elseif ($entry.status -ne 'skipped') {
            $previousApproved = $false
        }

        if ($st.id -eq $s.current_stage -and $entry.status -in @('in_progress', 'in_review')) {
            foreach ($i in $st.inputs) {
                if (-not (Test-Path -LiteralPath (Join-Path $dir $i))) { Add-Warn "$rel`: etapa atual $($st.id) sem insumo $i" }
            }
        }
    }

    foreach ($p in @($s.pending_operator_actions)) {
        if ($null -eq $p) { continue }
        if ($p.prompt_file -and -not (Test-Path -LiteralPath (Join-Path $dir $p.prompt_file))) {
            Add-Err "$rel`: pendencia $($p.id) aponta para prompt inexistente $($p.prompt_file)"
        }
    }

    if ($expectedType -eq 'research' -and $s.stages.'R4-decision'.status -eq 'approved') { $approvedResearch[$name] = $true }

    $summary.Add([pscustomobject]@{
        Tipo       = $expectedType
        Id         = $name
        Etapa      = $s.current_stage
        Status     = $(if (Has-Prop $s.stages $s.current_stage) { $s.stages.($s.current_stage).status } else { '?' })
        Pendencias = @($s.pending_operator_actions | Where-Object { $_ }).Count
        Bloqueios  = @($s.blockers | Where-Object { $_ }).Count
        Atualizado = $s.updated_at
        _research  = $(if (Has-Prop $s 'research_id') { $s.research_id } else { $null })
    })
}

foreach ($pair in @(@('research', 'research'), @('books', 'book'))) {
    $base = Join-Path $Root $pair[0]
    if (-not (Test-Path -LiteralPath $base)) { Add-Err "Pasta ausente: $($pair[0])/"; continue }
    Get-ChildItem -LiteralPath $base -Directory | ForEach-Object { Test-Item $_.FullName $pair[1] }
}

foreach ($b in ($summary | Where-Object { $_.Tipo -eq 'book' })) {
    if (-not $b._research) {
        Add-Warn "books/$($b.Id): sem pesquisa vinculada (research_id vazio)"
    } elseif (-not (Test-Path -LiteralPath (Join-Path $Root (Join-Path 'research' $b._research)))) {
        Add-Err "books/$($b.Id): research_id '$($b._research)' nao existe"
    } elseif (-not $approvedResearch.ContainsKey($b._research)) {
        Add-Warn "books/$($b.Id): pesquisa $($b._research) ainda sem decisao R4 (livro em paralelo)"
    }
}

# ---------- Seguranca ----------
$suspicious = Get-ChildItem -LiteralPath $Root -Recurse -File -Force -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch '[\\/]\.git[\\/]' -and $_.Name -match '(?i)(^\.env|credential|cookie|password|senha|token)' }
foreach ($f in $suspicious) { Add-Err "Arquivo com nome de credencial encontrado: $($f.FullName). Remova-o; o projeto nao guarda credenciais." }

# ---------- Saida ----------
Write-Host ''
Write-Host '== Publisher AI Lab: estado ==' -ForegroundColor Cyan
if ($summary.Count -eq 0) {
    Write-Host 'Nenhuma pesquisa ou livro criado ainda. Comece com /nova-pesquisa <tema>.'
} else {
    $table = $summary | Select-Object Tipo, Id, Etapa, Status, Pendencias, Bloqueios, Atualizado | Format-Table -AutoSize | Out-String -Width 200
    Write-Host $table
}

foreach ($w in $script:Warnings) { Write-Host "AVISO: $w" -ForegroundColor Yellow }
foreach ($e in $script:Errors) { Write-Host "ERRO:  $e" -ForegroundColor Red }
Write-Host ''
Write-Host ("Resultado: {0} erro(s), {1} aviso(s)." -f $script:Errors.Count, $script:Warnings.Count)
if ($script:Errors.Count -gt 0) { exit 1 } else { exit 0 }
