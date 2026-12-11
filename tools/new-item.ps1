<#
.SYNOPSIS
    Cria uma nova pesquisa (research), livro (book) ou serie (series) a partir dos templates.
.DESCRIPTION
    Copia templates/<tipo>/ para a pasta do item, gera o proximo ID e substitui
    __ID__, __TITLE__, __DATE__ e __RESEARCH_ID__. Nao sobrescreve nada existente.
    O Claude normalmente faz isso pelos comandos /nova-pesquisa e /novo-livro;
    este script e a alternativa manual. Compativel com Windows PowerShell 5.1 e PowerShell 7.
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File tools\new-item.ps1 -Type research -Title "Colorir biblico 4-8"
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File tools\new-item.ps1 -Type book -Title "Arca de Noe" -ResearchId N0001-colorir-biblico-4-8
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][ValidateSet('research', 'book', 'series')][string]$Type,
    [Parameter(Mandatory = $true)][string]$Title,
    [string]$ResearchId = '',
    [string]$Slug = '',
    [string]$Root = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = 'Stop'

function ConvertTo-Slug([string]$text) {
    $normalized = $text.Normalize([Text.NormalizationForm]::FormD)
    $sb = New-Object System.Text.StringBuilder
    foreach ($ch in $normalized.ToCharArray()) {
        if ([Globalization.CharUnicodeInfo]::GetUnicodeCategory($ch) -ne [Globalization.UnicodeCategory]::NonSpacingMark) { [void]$sb.Append($ch) }
    }
    $s = $sb.ToString().ToLowerInvariant() -replace '[^a-z0-9]+', '-'
    $s = $s.Trim('-')
    if ($s.Length -gt 40) { $s = $s.Substring(0, 40).Trim('-') }
    return $s
}

$map = @{
    research = @{ Folder = 'research'; Prefix = 'N'; Digits = 4 }
    book     = @{ Folder = 'books';    Prefix = 'B'; Digits = 4 }
    series   = @{ Folder = 'series';   Prefix = 'S'; Digits = 3 }
}
$cfg = $map[$Type]
$targetBase = Join-Path $Root $cfg.Folder
$templateDir = Join-Path $Root (Join-Path 'templates' $Type)
if (-not (Test-Path -LiteralPath $templateDir)) { throw "Template nao encontrado: $templateDir" }

if ($Type -eq 'book') {
    if ($ResearchId) {
        $rStatus = Join-Path $Root (Join-Path 'research' (Join-Path $ResearchId 'status.json'))
        if (-not (Test-Path -LiteralPath $rStatus)) { throw "Pesquisa $ResearchId nao encontrada." }
        $r = [System.IO.File]::ReadAllText($rStatus, [System.Text.Encoding]::UTF8) | ConvertFrom-Json
        if ($r.stages.'R4-decision'.status -ne 'approved') { Write-Warning "Pesquisa $ResearchId ainda sem decisao R4: o livro segue em paralelo, registre a premissa em docs/DECISIONS.md." }
    } else {
        Write-Warning 'Livro sem pesquisa vinculada: registre o motivo em docs/DECISIONS.md.'
    }
}

# Proximo numero livre
$max = 0
if (Test-Path -LiteralPath $targetBase) {
    Get-ChildItem -LiteralPath $targetBase -Directory | ForEach-Object {
        if ($_.Name -match ('^' + $cfg.Prefix + '(\d+)-')) { $n = [int]$Matches[1]; if ($n -gt $max) { $max = $n } }
    }
}
$number = ($max + 1).ToString().PadLeft($cfg.Digits, '0')
if (-not $Slug) { $Slug = ConvertTo-Slug $Title }
if (-not $Slug) { throw 'Nao foi possivel gerar um slug; informe -Slug.' }
$id = '{0}{1}-{2}' -f $cfg.Prefix, $number, $Slug
$dest = Join-Path $targetBase $id
if (Test-Path -LiteralPath $dest) { throw "Ja existe: $dest" }

Copy-Item -LiteralPath $templateDir -Destination $dest -Recurse

$today = (Get-Date).ToString('yyyy-MM-dd')
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$jsonTitle = $Title.Replace('\', '\\').Replace('"', '\"')
Get-ChildItem -LiteralPath $dest -Recurse -File | Where-Object { $_.Extension -in @('.md', '.json', '.csv') } | ForEach-Object {
    $text = [System.IO.File]::ReadAllText($_.FullName, [System.Text.Encoding]::UTF8)
    $t = $(if ($_.Extension -eq '.json') { $jsonTitle } else { $Title })
    $text = $text.Replace('__ID__', $id).Replace('__TITLE__', $t).Replace('__DATE__', $today).Replace('__RESEARCH_ID__', $ResearchId)
    [System.IO.File]::WriteAllText($_.FullName, $text, $utf8NoBom)
}

Write-Host "Criado: $($cfg.Folder)/$id"
Write-Host 'Proximo passo: abra o Claude Code na pasta do projeto e peca /continuar ' -NoNewline
Write-Host $id
