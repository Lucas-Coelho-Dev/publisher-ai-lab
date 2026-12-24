"""Amplia a arte da capa 4x com Real-ESRGAN (gratuito, CPU), para chegar a 300 DPI sem Topaz.

Uso:
    pip install ncnn pillow numpy
    baixar e extrair a pasta models/ de
    https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesrgan-ncnn-vulkan-20220424-ubuntu.zip
    python tools/ampliar_capa.py <pasta models> <entrada.png> <saida-up.png>

Cada bloco e comparado com a ampliacao comum; bloco muito diferente (corrompido) interrompe com erro.
"""
import sys

import ncnn
import numpy as np
from PIL import Image

NOME, FATOR, BLOCO, MARGEM = "realesr-animevideov3-x4", 4, 192, 12


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    modelos, entrada, saida = sys.argv[1:]
    net = ncnn.Net()
    net.opt.use_vulkan_compute = False
    if net.load_param(f"{modelos}/{NOME}.param") or net.load_model(f"{modelos}/{NOME}.bin"):
        sys.exit("modelo nao carregou")
    img = Image.open(entrada).convert("RGB")
    a = np.asarray(img)
    H, W = a.shape[:2]
    pad = np.pad(a, ((MARGEM, MARGEM), (MARGEM, MARGEM), (0, 0)), mode="edge")
    out = np.zeros((H * FATOR, W * FATOR, 3), np.uint8)
    for y in range(0, H, BLOCO):
        for x in range(0, W, BLOCO):
            h, w = min(BLOCO, H - y), min(BLOCO, W - x)
            t = pad[y:y + h + 2 * MARGEM, x:x + w + 2 * MARGEM]
            ex = net.create_extractor()
            ex.input("data", ncnn.Mat(np.ascontiguousarray(t.transpose(2, 0, 1), np.float32) / 255))
            _, r = ex.extract("output")
            r = np.clip(np.array(r).transpose(1, 2, 0) * 255 + 0.5, 0, 255).astype(np.uint8)
            m = MARGEM * FATOR
            r = r[m:m + h * FATOR, m:m + w * FATOR]
            menor = np.asarray(Image.fromarray(r).resize((w, h), Image.BOX), np.int16)
            if np.abs(menor - a[y:y + h, x:x + w]).mean() > 12:
                sys.exit(f"bloco corrompido em {x},{y}: rode de novo")
            out[y * FATOR:(y + h) * FATOR, x * FATOR:(x + w) * FATOR] = r
    Image.fromarray(out).save(saida)
    print(saida, out.shape[1], "x", out.shape[0])


if __name__ == "__main__":
    main()
