<#
  B0001: amplia a arte da frente e do verso da capa (Topaz, 2 creditos-imagem) para a capa chegar a 300 DPI.
  Rodar no Windows, dentro desta pasta:  powershell -ExecutionPolicy Bypass -File .\ampliar-capa.ps1
  No fim, envie ao Claude o arquivo saida\ampliar\results.json.
#>
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Get-Command gen-ai -ErrorAction SilentlyContinue)) { npm install -g @picsart/gen-ai }
gen-ai login
gen-ai pricing topaz-upscale-image
$ok = Read-Host 'Ampliar as 2 imagens da capa agora? Usa creditos da sua conta Picsart (s/n)'
if ($ok -ne 's') { Write-Host 'Cancelado.'; exit 0 }
gen-ai batch run manifest-ampliar-capa.json -c 2 -o .\saida\ampliar
Write-Host 'Pronto. Envie ao Claude o arquivo saida\ampliar\results.json.'
