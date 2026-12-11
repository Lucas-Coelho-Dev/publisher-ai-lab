# Bíblia visual — B0001 A Arca de Noé

Referência permanente. As descrições em inglês estão copiadas dentro do prompt único `prompts/color-koala.md` (fluxo sem imagens prévias); ao mudar algo aqui, mude lá também.

## 1. Estilo
- Cartum infantil profissional, formas arredondadas, expressões acolhedoras, anatomia reconhecível.
- Desenho de contorno preto puro sobre fundo branco puro. Pronto para colorir.
- Contorno externo grosso (cerca de 3 pt no tamanho impresso); linhas internas firmes (cerca de 1,5 a 2 pt). Todas as formas fechadas.
- Cenário simplificado, no máximo três planos (frente, meio e fundo).
- Proibido: tons de cinza, hachuras, sombras preenchidas, áreas pretas grandes, texturas finas, texto dentro do desenho (o texto da história fica na faixa de cima), moldura, assinatura, elementos cortados pela borda.
- Permitido: preenchimentos pretos pequenos e necessários (pupilas, narinas, bico entreaberto), nunca áreas grandes.
- Nenhuma área para pintar menor que cerca de 8 mm no tamanho impresso.
- Não imitar artistas, estúdios ou franquias.

**Bloco de estilo (STYLE)**
```
children's coloring book page, professional cartoon style for ages 6-8, rounded friendly shapes, warm expressions, clean pure black line art on pure white background, thick bold outer contours, medium clean inner lines, all shapes fully closed, large open areas easy to color, simplified background with at most three depth layers, no shading, no grey tones, no hatching, small solid black fills only for pupils and tiny details, no large black areas, no textures, no text, no letters, no border, no signature, every important element fully inside the frame with generous empty margin around it
```

**Bloco de restrições (NEGATIVE)** (usar no campo negativo, se a ferramenta tiver; senão, no fim do prompt como "Avoid: ...")
```
grey, gradient, shading, hatching, cross-hatching, large solid black areas, black backgrounds, color, text, letters, watermark, signature, frame, cropped characters, extra fingers, missing fingers, fused limbs, extra legs, distorted faces, realistic photo style, anime style, tiny details, thin sketchy lines, open gaps in outlines
```

## 2. Personagens (descrições fixas)

| ID | Personagem | Marcas que nunca mudam |
|---|---|---|
| LIA | Lia, a pombinha | Topete de exatamente 3 penas curvadas; folha em cada asa; cauda em leque de exatamente 5 penas; brilho do olho sempre do mesmo lado |
| LIA2 | Par de Lia | Mesma pomba **sem topete** |
| NOE | Noé | Careca no alto com cabelo branco nas laterais e atrás; barba longa ondulada até o peito; cinto de losangos; cajado em espiral nas cenas externas |
| WIFE | Esposa de Noé | Véu com barra de pequenos círculos; cesto de vime |
| SHEM | Sem | O mais alto; faixa na testa; túnicas listradas na vertical; martelo |
| HAM | Cam | Musculoso; cachos volumosos; túnica sem mangas; corda no ombro |
| JAPHETH | Jafé | O mais baixo; sem barba; coque baixo; barra em zigue-zague |
| W-SHEM, W-HAM, W-JAPH | Noras (só em I-07) | Véu listrado e jarro / véu de bolinhas e cachos na frente / lenço de folhinhas e trança |

Nenhuma das mulheres recebe nome. Altura relativa: Sem > Noé ≈ Cam > Jafé > esposa de Noé.

```
LIA: a small round white dove shaped like a lying teardrop, round head, short triangular beak, big round eyes with one small highlight always on the upper left, a three-feather curled crest on top of the head (exactly three feathers), a leaf-shaped mark on each wing, a fan tail with exactly five feathers, small enough to fit in an adult's palm

LIA2: a second small round white dove identical in body shape to Lia but with NO crest on the head, plain wings without leaf marks

NOE: Noah, a kind strong elderly man, broad shoulders, firm posture, round face, warm smile, long wavy white beard reaching the chest, bald crown with white hair only on the sides and back of the head, ankle-length tunic, a wide belt with a band of diamond shapes, a cloak draped over one shoulder, sandals; outdoors he holds a wooden staff with a spiral-curled top

WIFE: Noah's wife, a kind elderly woman slightly shorter than Noah, round face, smiling eyes, a long head veil with a border of small circles, a tunic with wide sleeves, carrying a woven wicker basket

SHEM: Shem, the tallest son, slim build, short straight hair with a headband across the forehead, full short beard, tunic with vertical stripes, holding a wooden mallet

HAM: Ham, the middle son, medium height, muscular build, short voluminous curly hair with nothing on the head, short curly beard, sleeveless tunic with a plain hem, a coil of rope over one shoulder

JAPHETH: Japheth, the youngest son, the shortest and slimmest brother, clean-shaven, straight hair tied in a low bun, tunic with a zigzag hem, holding a small scroll or a basket of seeds

W-SHEM: Shem's wife, young woman, head veil with stripes, holding a water jar
W-HAM: Ham's wife, young woman, head veil with polka dots, curly hair showing at the front
W-JAPH: Japheth's wife, young woman, short headscarf with small leaf pattern, one long braid
```

Etnia: povo do antigo Oriente Médio, com traços variados entre os irmãos. Em preto e branco a diferença vem de silhueta, cabelo, barba e padrões das roupas.

## 3. Animais
Pares da mesma espécie e tamanho: elefantes, girafas, leões (macho com juba, fêmea sem), camelos, zebras, ovelhas, coelhos, tartarugas, ursos. Nenhuma outra espécie, exceto Lia e LIA2.
```
ANIMALS: friendly cartoon animals in matching pairs of the same species and size, expressive eyes and gentle smiles, anatomically correct number of legs, ears, horns and tail, zebras with few wide stripes, giraffes with large simple patches, no clothes or human accessories on animals
```

## 4. Representações bíblicas
- Deus: **nunca** como pessoa, mão ou rosto. Só raios de luz suaves saindo de nuvens.
- Nada de pessoas ou animais na água, destruição ou tempestade assustadora. Chuva em gotas grandes e arredondadas.
- Arca: casco de madeira com tábuas largas, telhado de duas águas, **uma porta grande na lateral** e uma fileira de **janelas pequenas** sob o telhado. Mesma forma em todas as cenas.
```
ARK: a large wooden ark with wide horizontal planks, a gently curved hull, a simple gabled roof, one big door on the side with a ramp, and one row of small square windows under the roof
```

## 5. Formato técnico
Páginas em retrato 8,5 × 11 pol, sem sangria, margem de 0,5 pol. Nada de imagem quadrada no meio de página vertical.
Nas cenas, os 20% de cima ficam para o texto da história. A capa colorida e os PDFs (interior e capa, 300 DPI) são
gerados pelo Color Koala em Publishing Mode, com medidas para 24 páginas.
Linhas: contorno externo grosso, linhas internas médias, formas fechadas, áreas grandes para pintar.
