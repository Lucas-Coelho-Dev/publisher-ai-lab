<#
  Refaz so as ilustracoes de manifest-refazer.json, usando como referencia as imagens que ja estao em saida\.
  powershell -NoExit -ExecutionPolicy Bypass -File .\refazer.ps1
  Resultado: saida\3-refazer\results.json (nada do que ja existe e apagado).
#>
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
gen-ai login
gen-ai batch run manifest-refazer.json --dry-run
Write-Host "Preco por imagem no seu plano:"; gen-ai pricing gpt-image-2
$n = @((Get-Content manifest-refazer.json -Raw | ConvertFrom-Json).jobs).Count
$ok = Read-Host "Refazer $n imagens agora? Usa creditos da sua conta Picsart (s/n)"
if ($ok -ne 's') { Write-Host 'Cancelado. Nada foi gerado.'; exit 0 }
gen-ai batch run manifest-refazer.json -c 4 -o .\saida\3-refazer
gen-ai batch resume .\saida\3-refazer -c 4
Write-Host ''
Write-Host 'PRONTO. Pode avisar o Claude.' -ForegroundColor Green
