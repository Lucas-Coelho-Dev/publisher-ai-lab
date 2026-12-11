"""Prepara ilustracoes de colorir para impressao: escala de cinza, ampliacao, linhas pretas nitidas e corte do branco.

Uso:
    python tools/prep_lineart.py <pasta_entrada> <pasta_saida> [fator=3] [limiar=170]

Ampliar line art e depois binarizar (preto ou branco) gera linhas nitidas em 300 DPI sem custo de ferramenta externa.
Nao serve para imagens coloridas (capa): essas usam ampliacao simples ou um upscaler dedicado.
"""
import sys
from pathlib import Path

from PIL import Image, ImageFilter


def prep(src, dst, factor=3, threshold=170, pad=0.02):
    img = Image.open(src).convert("L")
    img = img.resize((img.width * factor, img.height * factor), Image.LANCZOS)
    img = img.filter(ImageFilter.GaussianBlur(0.6))
    img = img.point(lambda v: 255 if v > threshold else 0)
    bbox = Image.eval(img, lambda v: 255 - v).getbbox()
    if bbox:
        px, py = int(img.width * pad), int(img.height * pad)
        bbox = (max(0, bbox[0] - px), max(0, bbox[1] - py), min(img.width, bbox[2] + px), min(img.height, bbox[3] + py))
        img = img.crop(bbox)
    img.save(dst, dpi=(300, 300))
    return img.size


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    factor = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    threshold = int(sys.argv[4]) if len(sys.argv) > 4 else 170
    dst.mkdir(parents=True, exist_ok=True)
    for f in sorted(src.glob("p*.png")):
        print(f.name, prep(f, dst / f.name, factor, threshold))


if __name__ == "__main__":
    main()
