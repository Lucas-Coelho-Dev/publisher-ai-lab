# Prompts de revisão e correção de imagens — B0001

Use quando uma imagem falhar na checagem. Sempre anexe a imagem com problema **e** as folhas-modelo dos personagens envolvidos. Registre cada correção em `production/production-log.csv`.

## R-01 Personagem diferente da folha-modelo
```
Redraw this exact image keeping the same composition, poses and background, but make [CHARACTER] match the attached character reference sheet exactly: same head shape, hair, beard, clothing patterns and accessories. Change nothing else. Keep clean pure black line art on white, no shading, no grey, no text.
```
Troque [CHARACTER] pelo nome em inglês: Lia, Noah, Noah's wife, Shem, Ham, Japheth.

## R-02 Lia com topete, asas ou cauda errados
```
Fix only the small white dove in this image so it matches the attached reference exactly: a curled crest of exactly three feathers on top of the head, one leaf-shaped mark on each wing, a fan tail of exactly five feathers, big round eyes with one small highlight on the upper left. Keep everything else in the image unchanged. Clean black line art on white, no grey, no text.
```

## R-03 Anatomia errada (mãos, patas, olhos)
```
Fix the anatomy in this image: [PROBLEM, e.g. "Noah's left hand has six fingers" / "the zebra has five legs"]. Every human hand must have five fingers, every four-legged animal exactly four legs, two eyes and two ears. Keep the same composition, characters and style. Clean black line art on white, no grey, no text.
```

## R-04 Cinza, sombra, hachura ou preenchimento preto
```
Convert this image into pure coloring-book line art: keep only black outlines on a pure white background. Remove all grey tones, shading, gradients, hatching and solid black areas, replacing them with white fill. Keep every outline closed and the same composition and characters.
```

## R-05 Linhas finas, abertas ou detalhes pequenos demais
```
Redraw this image as a coloring page for children aged 6 to 8: thicker bold outer outlines, clean medium inner lines, every shape fully closed with no gaps, remove tiny details and small textures, enlarge small areas so each one is easy to color. Keep the same composition, characters and poses. No grey, no text.
```

## R-06 Elemento cortado pela borda ou muito perto dela
```
Recompose this image so that all characters and important objects are fully inside the frame with a generous empty white margin on every side (about 8% of the image width). Scale the scene down slightly if needed. Keep the same characters, poses and style. No grey, no text.
```

## R-07 Texto, letras ou marca d'água na imagem
```
Remove all text, letters, numbers, logos and watermarks from this image and fill those areas with matching plain line art or white background. Change nothing else.
```

## U-01 Resolução insuficiente
1. No Picsart, use a ferramenta de aumento de resolução (upscale) em 2x ou 4x, se o seu plano tiver. Confirme o nome da ferramenta e anote em `production/production-log.csv`.
2. Confira se as linhas continuam nítidas e sem cinza nas bordas. Se aparecer cinza, aplique R-04.
3. Meta: 2250 px de largura nas cenas quadradas e 2250 x 2813 px nas páginas 4:5.

## Checagem que eu faço em toda imagem recebida
Consistência com a folha-modelo · anatomia · linhas fechadas e espessura · ausência de cinza e texto · margem · repetição de composição com outras páginas · resolução · adequação à idade e às decisões bíblicas (Deus só como luz, ninguém na água, sem sacrifício).
