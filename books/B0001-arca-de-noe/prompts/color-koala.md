# Color Koala — 14 ilustrações para colorir do B0001

O que o Color Koala faz neste livro: **só as 14 páginas ilustradas para colorir** (I-01 a I-14).
Não faz: textos, atividades, montagem das 24 páginas nem capa. O texto e as atividades entram no PDF montado pelo projeto (`tools/build_interior.py`); a capa é uma etapa separada (`cover.md`).

Fontes conferidas em 2026-12-11: [colorkoala.ai](https://colorkoala.ai/), [FAQ](https://colorkoala.ai/faq) e a [página na Capafy](https://capafy.ai/agent/color-koala-coloring-books-for-adults-kids/5879819867). Eles confirmam envio de imagens de referência, pedidos de ajuste nas páginas, PDF pronto para impressão e uso comercial liberado. O próprio FAQ avisa que a consistência de personagens é difícil e recomenda descrição detalhada e imagem de referência.

## 1. Configuração dos campos
| Campo | Escolha | Motivo |
|---|---|---|
| Modo (se pedir) | **Publishing Mode** | Gera o livro de colorir com PDF para impressão. O Storybook Mode põe texto nas páginas, e o nosso texto entra na diagramação |
| Estilo | **Cartoon** (ou a opção infantil/fofa mais parecida) | Bíblia visual: cartum infantil de formas arredondadas |
| Nível de detalhes | **o mais simples disponível** (Simple / Low / Kids) | 6 a 8 anos: linhas grossas e áreas grandes |
| Quantidade de páginas | **14** | São 14 ilustrações. O livro tem 24 páginas no total, mas as outras 10 (texto, atividades, respostas) são montadas pelo projeto |
| Tamanho | **US Letter 8,5 x 11 pol, retrato** | Mesmo formato da página do KDP; evita imagem quadrada em página vertical |
| Capa (se oferecer) | **Não gerar aqui** | A capa é colorida e tem etapa própria |
| Referências | **CS-01, CS-02, CS-03, CS-04** (geradas antes, ver `chatgpt-references.md`) | O Color Koala aceita imagens de referência para guiar personagens e estilo |

## 2. Texto para o campo de descrição (copiar tudo)
```
Children's Bible coloring book, 14 pages, for ages 6-8: "Noah's Ark and Lia the Little Dove". Every page is a full portrait US Letter coloring page.

REFERENCE IMAGES: I uploaded 4 character model sheets. Copy every character EXACTLY from them on every page: same proportions, face, hair, beard, clothing patterns and accessories. Ref 1 = Lia the dove and her partner. Ref 2 = Noah and his wife. Ref 3 = sons Shem, Ham, Japheth. Ref 4 = the three daughters-in-law. Use the references for character design only, not for composition.

STYLE FOR ALL PAGES: clean black line art on pure white, professional friendly cartoon, rounded shapes, thick bold outer outlines, medium inner lines, every shape closed, large open areas easy to color, simple background with max 3 depth layers. Small black fills only for pupils and tiny details. NO grey, NO shading, NO hatching, NO large black areas, NO textures, NO text, letters or numbers, NO border. Keep all important elements at least 5% away from the page edges.
TEXT SPACE: on pages 3 to 12 keep the TOP 20% of the page completely empty white; on pages 1, 2, 13 and 14 keep the TOP 15% empty white. Story text is added later.

FIXED CHARACTERS (never change these markers):
- LIA: small round white dove like a lying teardrop, curled crest of EXACTLY 3 feathers, a leaf-shaped mark on each wing, fan tail of EXACTLY 5 feathers, big round eyes with the highlight always upper left, fits in Noah's palm.
- LIA'S PARTNER: same dove shape, NO crest, no leaf marks.
- NOAH: strong kind elderly man, broad shoulders, round face, long wavy white beard to the chest, BALD crown with white hair only on sides and back, ankle-length tunic, wide belt with a band of diamonds, cloak over one shoulder, sandals; outdoors a wooden staff with a spiral top.
- NOAH'S WIFE: elderly, a bit shorter than Noah, smiling eyes, long veil with a border of small circles, wide-sleeved tunic, wicker basket.
- SHEM: tallest son, slim, short straight hair with a headband, short full beard, vertically striped tunic, wooden mallet.
- HAM: medium height, muscular, short voluminous curls, nothing on the head, short curly beard, sleeveless tunic, rope coil on shoulder.
- JAPHETH: shortest and slimmest son, clean-shaven, straight hair in a low bun, zigzag tunic hem, scroll or seed basket.
- WIVES (page 7 only): Shem's wife striped veil and water jar; Ham's wife polka-dot veil and curls at the front; Japheth's wife short leaf-pattern headscarf and long braid.
- ANIMALS (only these): elephants, giraffes, lions (male with mane, female without), camels, zebras (few wide stripes), sheep, rabbits, turtles, bears. Always matching pairs, friendly faces, correct number of legs, ears and tails, no clothes.
- ARK (same on every page): big wooden ark, wide horizontal planks, curved hull, simple gabled roof, one big side door with a ramp, one row of small square windows under the roof.

BIBLE RULES: Genesis 6-9 for children. God is NEVER shown as a person, face or hand, only soft light rays from clouds. No people or animals in the water, no destruction, no scary storm or lightning; rain as big round drops. No altar, fire or sacrifice.

PAGES (each composition different):
1. Title page: the ark on a gentle grassy hill seen from the side, Lia flying in front toward the upper right, a few round clouds. Top 25% empty.
2. Meet the characters: top row Noah (Lia perched on top of his staff) and his wife; bottom row Shem, Ham, Japheth. All full body, facing the viewer, same scale, nobody overlapping, empty strip under each row.
3. Noah kneeling in a field at sunrise, eyes closed, hands together praying, staff on the grass; small flat-roof house behind with Lia on the roof edge; half sun over hills.
4. Noah standing, looking up amazed, one hand on his chest, holding his staff; soft wide light rays from big round clouds at upper right (no figure in the sky); an open scroll with a simple ark outline on a rock at lower left. Slight low angle.
5. The ark's wooden frame under construction: Shem on a low scaffold tapping a plank with his mallet, Ham carrying a long plank with his rope coil, Japheth holding the plan scroll, Lia on the top beam, logs in the foreground. No modern tools.
6. Animal pairs walking up the ramp diagonally from lower left to the ark door at right: elephants, giraffes, lions, zebras; Noah beside the door raising his staff; Lia and her partner flying above.
7. Inside the ark, cozy: all 8 people (Noah, wife, 3 sons, 3 wives) in a semicircle facing the viewer around a clay oil lamp on a crate; closed big door at back left; small window with big raindrops at back right; two sheep resting on straw.
8. Cutaway of the ark with two clearly separated decks: upper deck Noah's wife giving hay to two camels and Japheth feeding two rabbits; lower deck Ham carrying a water bucket to two bears, two sheep resting; Lia and partner on a beam.
9. The ark floating safely on big smooth rounded waves, three-quarter view, calm clouds with a few big drops; a giraffe head at one window and Lia at another. Nobody in the water.
10. The ark resting on top of rounded mountain peaks, only a few wavy water lines below, a simple sun without a face between parting clouds, three swirl lines of wind, Lia at a window.
11. Close-up: Noah leaning out of an ark window, joyful, both hands open; Lia flying into his hands with an olive sprig of 3 leaves in her beak; wooden window frame along the left and bottom.
12. Outside the ark: Noah with arms raised in thanks, his wife, Shem, Ham and Japheth smiling; pairs of elephants, sheep and rabbits walking down the ramp; big rainbow with EXACTLY 5 wide empty bands; Lia flying under it; ark small on a hill at upper right.
13. Activity page: the ark's planked side wall seen up close filling the page, roof edge at top, one big completely EMPTY square window in the center for the child to draw in, Lia sitting on the window sill.
14. Activity page: big rainbow with EXACTLY 5 wide completely EMPTY bands across the upper two thirds, ends on two fluffy clouds, Lia sitting on the right cloud, small ark on a distant hill at lower left, grass line at the bottom.
```

## 3. Depois de gerar: revisão no próprio Color Koala
Peça ajustes página por página, um pedido por mensagem (cada pedido consome a cota do plano). Modelos:
- `Page 6: Lia must have exactly 3 crest feathers and 5 tail feathers like Ref 1. Keep everything else the same.`
- `Page 7: Ham must have short curly hair, sleeveless tunic and rope coil like Ref 3. Keep everything else the same.`
- `Page 9: remove all grey shading and large black areas; keep only black outlines on white. Keep the composition.`
- `Page 4: the top 20% must be empty white. Move the clouds down a little. Keep everything else the same.`

Se uma página continuar errada depois de 2 tentativas, corrija no ChatGPT com os prompts de `chatgpt-references.md` (seção 3).

## 4. O que baixar
O PDF do livro e, se houver opção, cada página em PNG na maior resolução. Me envie aqui: eu extraio as páginas, confiro resolução (mínimo 2250 x 3000 px na área útil) e consistência, e monto as 24 páginas.
