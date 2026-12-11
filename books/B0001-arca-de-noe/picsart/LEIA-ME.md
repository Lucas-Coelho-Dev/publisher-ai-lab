# B0001 no Picsart, em lote

Uma imagem por página (24) + arte da frente e do verso da capa, geradas pela CLI oficial do Picsart com o modelo GPT Image 2.
Cada página usa como referência a miniatura correspondente da prancha que o operador gerou no Picsart Flow
(`refs/pNN.png`) e a capa (`refs/cover-front.png`) para os personagens. As ilustrações saem **sem texto**:
o texto da história entra depois, exato e na fonte Andika, pelo `tools/build_interior.py`.

1. Baixe esta pasta (`picsart/`) para o computador.
2. Rode `gerar-paginas.ps1` (clique direito > Executar com PowerShell, ou o comando no topo do arquivo).
3. Envie a pasta `saida` ao Claude.

Depois: o Claude confere cada página, devolve as que precisam ser refeitas, amplia as aprovadas para 300 DPI
(modelo `topaz-upscale-image`, mesmo processo em lote) e monta o PDF do interior e a capa completa do KDP.
