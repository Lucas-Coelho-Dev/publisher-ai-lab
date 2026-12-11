<#
  Gera as 24 paginas e a arte da capa do B0001 no Picsart, em lote, pela CLI oficial (gen-ai).
  Rodar no Windows, dentro desta pasta:  powershell -ExecutionPolicy Bypass -File .\gerar-paginas.ps1
  O login e feito pelo proprio Picsart no navegador. Nenhuma senha ou chave fica salva neste projeto.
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

Write-Host 'Abrindo o login do Picsart no navegador (se ja estiver logado, segue direto)...'
gen-ai login

Write-Host 'Conferindo o arquivo de tarefas (nao gasta creditos)...'
gen-ai batch run manifest.json --dry-run
Write-Host 'Preco estimado por imagem no seu plano:'
gen-ai pricing gpt-image-2

$ok = Read-Host 'Gerar as 26 imagens agora? Isso usa creditos da sua conta Picsart (s/n)'
if ($ok -ne 's') { Write-Host 'Cancelado. Nada foi gerado.'; exit 0 }

gen-ai batch run manifest.json -c 4 -o .\saida
Write-Host ''
Write-Host 'Pronto. As imagens estao na pasta "saida". Se alguma falhar, rode:  gen-ai batch resume .\saida -c 4'
Write-Host 'Envie a pasta "saida" inteira (ou um zip dela) para o Claude conferir e montar o PDF.'
