<#
  Gera todas as ilustracoes do livro no Picsart pela CLI oficial (gen-ai), em 3 fases:
    1) arte da frente da capa (serve de referencia dos personagens)
    2) paginas do miolo e verso da capa, usando a frente como referencia
    3) ampliacao da capa para 300 DPI (Topaz), so se existir manifest-3-ampliar.json
  Rodar no Windows, dentro desta pasta:  powershell -ExecutionPolicy Bypass -File .\gerar.ps1
  O login e feito pelo proprio Picsart no navegador. Nenhuma senha ou chave fica salva no projeto.
  No fim, envie ao Claude so o arquivo saida\resultados.json (as imagens ficam no servidor da Picsart).
#>
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot

if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Host 'Node.js nao encontrado. Instale a versao LTS (22 ou mais nova) em https://nodejs.org e rode de novo.' -ForegroundColor Red
    exit 1
}
if (-not (Get-Command gen-ai -ErrorAction SilentlyContinue)) {
    Write-Host 'Instalando a CLI do Picsart (npm install -g @picsart/gen-ai)...'
    npm install -g @picsart/gen-ai
}
gen-ai login
foreach ($m in 'manifest-1-capa.json', 'manifest-2-paginas.json', 'manifest-3-ampliar.json') {
    if (-not (Test-Path $m)) { continue }
    gen-ai batch run $m --dry-run
}
$n = (Get-Content manifest-1-capa.json, manifest-2-paginas.json -Raw | ForEach-Object { ($_ | ConvertFrom-Json).jobs.Count } | Measure-Object -Sum).Sum
Write-Host "Preco por imagem no seu plano:"; gen-ai pricing gpt-image-2
$ok = Read-Host "Gerar $n imagens agora? Usa creditos da sua conta Picsart (s/n)"
if ($ok -ne 's') { Write-Host 'Cancelado. Nada foi gerado.'; exit 0 }

gen-ai batch run manifest-1-capa.json -c 1 -o .\saida\1-capa
gen-ai batch run manifest-2-paginas.json -c 4 -o .\saida\2-paginas
gen-ai batch resume .\saida\2-paginas -c 4
if (Test-Path manifest-3-ampliar.json) { gen-ai batch run manifest-3-ampliar.json -c 2 -o .\saida\3-ampliar }

$all = @()
foreach ($d in '1-capa', '2-paginas', '3-ampliar') {
    $f = Join-Path .\saida "$d\results.json"
    if (Test-Path $f) { $all += (Get-Content $f -Raw | ConvertFrom-Json).jobs }
}
@{ jobs = $all } | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 .\saida\resultados.json
$falhas = @($all | Where-Object { $_.status -ne 'completed' })
Write-Host ''
Write-Host "Pronto: $($all.Count - $falhas.Count) imagens ok, $($falhas.Count) com falha."
Write-Host 'Envie ao Claude o arquivo saida\resultados.json. Ele baixa as imagens e monta os livros.'
