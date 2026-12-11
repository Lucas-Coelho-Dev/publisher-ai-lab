# Capa — B0001 A Arca de Noé e a Pombinha Lia

## Posicionamento (a partir de `research/N0001-arca-de-noe-hibrido/market-research.md`)
- A capa precisa dizer em 1 segundo: **Arca de Noé + para colorir + atividades + 6 a 8 anos**.
- Padrões genéricos do nicho (sem copiar nenhuma capa): arca grande no centro, animais em pares, céu claro, arco-íris, título grande no topo, faixa indicando o tipo de livro.
- Diferencial visível: os personagens fixos (Lia e Noé) e uma faixa "História + colorir + atividades".
- Evitar: selos falsos ("best-seller", "premiado"), marcas, personagens de outras obras, título parecido com títulos existentes.

## Medidas (paperback, papel branco, 24 páginas, 8,5 x 11 pol)
| Item | Valor | Observação |
|---|---|---|
| Lombada | 24 × 0,002252 = **0,054 pol** | Fator de papel branco; **confirmar na calculadora oficial do KDP** |
| Capa completa com sangria | **17,304 x 11,25 pol** (0,125 + 8,5 + 0,054 + 8,5 + 0,125) | |
| Em pixels a 300 DPI | **5192 x 3375 px** | |
| Texto na lombada | **Não** | O KDP não permite texto na lombada com menos de 79 páginas |
| Área do código de barras | canto inferior direito da contracapa, deixar livre cerca de 2 x 1,2 pol | O KDP insere o código |

Baixe o modelo oficial (PDF/PNG com guias) na calculadora de capa do KDP, com: paperback, 8,5 x 11, papel branco, tinta preta, 24 páginas.

## Passo 1: arte da frente (ChatGPT Images, na conversa das folhas-modelo)
- Mesma conversa de `chatgpt-references.md`, para usar CS-01 e CS-02 como referência · Formato **retrato 3:4** (a frente com sangria tem 8,75 x 11,25 pol, proporção 0,78) · Salvar em `assets/cover/C-01_frente.png`
- Resolução: o ChatGPT entrega cerca de 1024 a 1536 px; a frente precisa de 2625 x 3375 px. Aumente a resolução (upscale 2x) antes de montar, ou me envie que eu indico a ferramenta.
```
Cover art. Use CS-01 and CS-02 from this chat as the exact character designs. Keep Lia and Noah identical: same proportions, face, beard, crest, wing marks, tail feathers and clothing patterns.

Full color children's book cover illustration: a big friendly wooden ark on a grassy hill under a bright clear sky with a soft rainbow. Noah stands in front of the ark smiling and waving with his staff in the other hand. Lia the small white dove flies in the foreground at the right, large and clearly visible. Pairs of friendly animals peek out: two giraffes with their heads above the ark roof, two elephants and two lions beside the ramp, two rabbits at Noah's feet.

Composition: portrait; the top 30% is plain open sky with no important elements, reserved for the title; the ark and characters fill the middle and lower part; nothing important within 6% of any edge.

LIA = a small round white dove shaped like a lying teardrop, round head, short triangular beak, big round eyes with one small highlight always on the upper left, a three-feather curled crest on top of the head (exactly three feathers), a leaf-shaped mark on each wing, a fan tail with exactly five feathers

NOE = Noah, a kind strong elderly man, broad shoulders, round face, warm smile, long wavy white beard reaching the chest, bald crown with white hair only on the sides and back of the head, ankle-length tunic, a wide belt with a band of diamond shapes, a cloak draped over one shoulder, sandals, wooden staff with a spiral-curled top

Colors: sky light blue, rainbow soft saturated colors, ark warm honey brown wood, grass fresh green, Noah's tunic cream with a terracotta red cloak and a dark brown belt with golden diamonds, Lia pure white with very light blue shading, animals in natural friendly colors. Cheerful, warm, high contrast, readable at thumbnail size.

Style: professional children's picture book illustration for ages 6-8, rounded friendly shapes, clean outlines, soft shading, no text, no letters, no logos, no watermark, no border.

Avoid: text, letters, logos, watermark, dark or stormy mood, water flood, cropped characters, extra fingers, distorted faces, realistic photo style, anime style.
```

## Passo 2: contracapa (ChatGPT Images)
- Retrato 3:4 · Salvar em `assets/cover/C-02_verso.png`
```
Full color simple children's book back cover background matching a Noah's ark cover: light blue sky with a few soft white clouds at the top, a soft rainbow at the upper right, a gentle green grassy hill at the bottom. Lia, a small round white dove with a three-feather crest, leaf marks on her wings and a five-feather fan tail, flies near the upper left. The center of the image is calm open sky with no objects, reserved for text. No text, no letters, no logos.
```

## Passo 3: montagem no Canva
1. Crie um design personalizado de **5192 x 3375 px** e coloque o modelo do KDP como camada de guia (depois apague).
2. Frente (metade direita): arte C-01 cobrindo até a borda externa da sangria.
3. Verso (metade esquerda): arte C-02, também até a borda externa.
4. Textos da frente: título **"A Arca de Noé"** (grande) e **"e a Pombinha Lia"** (menor), no topo; faixa inferior: **"História + colorir + atividades · 6 a 8 anos"**; nome do autor ou selo.
   Fonte: arredondada e bem legível (ex.: Baloo, Fredoka ou Andika), branca com contorno escuro ou escura sobre faixa clara. Teste em miniatura de 150 px de largura.
5. Texto da contracapa (centro, fonte 14 a 16 pt equivalente):
   > Embarque com Noé e a pombinha Lia na história da arca! Neste livro, a criança lê uma versão curta e acolhedora de Gênesis 6 a 9, pinta 14 ilustrações grandes e se diverte com labirinto, caça-palavras, ligue os pontos e perguntas para conversar em família. No final, cria o seu próprio "arco-íris de promessas".
   > • Linhas grossas e áreas grandes, ideais para 6 a 8 anos • Personagens que se repetem em todas as páginas • Recomendado: lápis de cor ou giz de cera
6. Deixe livre a área do código de barras.
7. Exporte em **PDF para impressão**, sem marcas de corte. Salve em `assets/cover/B0001_capa_pt.pdf`.
8. Passe o PDF no verificador gratuito de capa KDP do Color Koala (Amazon KDP Cover Checker: tamanho, sangria, margens, resolução e fontes) e me envie o PDF e o resultado.
