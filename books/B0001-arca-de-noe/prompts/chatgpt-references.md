# ChatGPT Images — folhas-modelo (antes do Color Koala) e correções pontuais

Por que esta ferramenta complementar: o Color Koala recebe imagens de referência, mas não cria folhas-modelo controladas. O ChatGPT gera as folhas a partir das descrições fixas e, na mesma conversa, mantém o personagem ao editar ([OpenAI, Images 2.5](https://openai.com/index/introducing-chatgpt-images-2-5/)). Use uma conversa nova, só para este livro.

## 1. Primeira mensagem (copiar tudo)
```
You are the character designer for a children's coloring book (ages 6-8) about Noah's Ark. In this chat you will draw model sheets, one image per request, in this fixed style:
clean pure black line art on pure white background, professional friendly cartoon for ages 6-8, rounded shapes, thick bold outer outlines, medium clean inner lines, every shape closed, large open areas easy to color, small solid black fills only for pupils and tiny details, no large black areas, no grey, no shading, no hatching, no textures, no text, no labels, no border, no known artist or studio style.
Landscape format, plain white background, all figures full body on the same ground line, same scale, evenly spaced, nothing overlapping.
Never change a character's fixed markers once drawn. When I ask for a correction, change only what I ask and keep everything else identical.
First image, CS-01: Lia the dove model sheet with six figures in one row: Lia front view, side view facing left, back view, flying with wings open, standing holding a small olive sprig with 3 leaves in her beak, and finally her partner dove for comparison.
LIA: a small round white dove shaped like a lying teardrop, round head, short triangular beak, big round eyes with one small highlight always on the upper left, a three-feather curled crest on top of the head (exactly three feathers), a leaf-shaped mark on each wing, a fan tail with exactly five feathers.
PARTNER: same dove body shape but NO crest and NO leaf marks on the wings.
```

## 2. Próximas mensagens (uma por vez, na mesma conversa)
**CS-02**
```
CS-02: model sheet of Noah and his wife, six figures in one row, same style: Noah front, side and back view holding his staff; his wife front, side and back view holding her basket.
NOAH: kind strong elderly man, broad shoulders, firm posture, round face, warm smile, long wavy white beard reaching the chest, bald crown with white hair only on the sides and back of the head, ankle-length tunic, a wide belt with a band of diamond shapes, a cloak draped over one shoulder, sandals, wooden staff with a spiral-curled top.
WIFE: kind elderly woman slightly shorter than Noah, round face, smiling eyes, long head veil with a border of small circles, tunic with wide sleeves, woven wicker basket.
```
**CS-03**
```
CS-03: model sheet of Noah's three sons, same style as CS-02, six figures in one row: Shem front and three-quarter, Ham front and three-quarter, Japheth front and three-quarter. Heights clearly different: Shem tallest, Ham medium, Japheth shortest.
SHEM: tallest, slim, short straight hair with a headband across the forehead, full short beard, tunic with vertical stripes, wooden mallet.
HAM: medium height, muscular, short voluminous curly hair with nothing on the head, short curly beard, sleeveless tunic with a plain hem, coil of rope over one shoulder.
JAPHETH: shortest and slimmest, clean-shaven, straight hair tied in a low bun, tunic with a zigzag hem, small scroll.
```
**CS-04**
```
CS-04: model sheet of the three daughters-in-law, front view, side by side, same style and same face style as CS-02.
Shem's wife: young woman, head veil with stripes, holding a water jar. Ham's wife: young woman, head veil with polka dots, curly hair showing at the front. Japheth's wife: young woman, short headscarf with a small leaf pattern, one long braid.
```
**CS-05** (poses de Lia para as páginas 2, 19, 21 e 24; formato quadrado)
```
CS-05: square image, four separate poses of Lia exactly as in CS-01, arranged in an invisible 2x2 grid, each pose centered in its quadrant with wide white space, nothing crossing the middle lines, no grid lines: top left sitting calmly; top right head tilted, curious; bottom left flying with wings wide open; bottom right standing and waving one wing.
```

Baixe cada imagem como `CS-01.png` a `CS-05_lia-poses.png`. Confira: 3 penas no topete e 5 na cauda de Lia; Noé careca no alto com barba até o peito; o par de Lia sem topete; os três filhos fáceis de distinguir. Me envie as cinco folhas antes de rodar o Color Koala.

## 3. Correção de uma página do Color Koala (se 2 pedidos lá não resolverem)
Na mesma conversa, anexe a página com problema e mande:
```
Fix this coloring page. Keep the exact composition, poses, background and the empty white band at the top. Change only: [PROBLEM, e.g. "Ham must match CS-03: short curly hair, sleeveless tunic, rope coil" / "Lia must have exactly 3 crest feathers and 5 tail feathers as in CS-01" / "remove all grey and large black areas"]. Same black line art on white style, portrait US Letter proportions, no text.
```
Outros modelos de correção: `review-fix.md`.
