"""Gera ilustracoes com o FLUX.2 klein 4B (pesos abertos, Apache 2.0), sem creditos e sem GPU.

Uso (no ambiente do Claude, 16 GB de RAM):
    python3 -m venv /tmp/klein && /tmp/klein/bin/pip install torch diffusers transformers accelerate safetensors huggingface_hub pillow
    /tmp/klein/bin/python tools/gerar_local.py baixar
    /tmp/klein/bin/python tools/gerar_local.py gerar jobs.json <pasta_saida> [--variacoes 2]
    /tmp/klein/bin/python tools/gerar_local.py conferir <pasta_saida>

jobs.json: [{"id": "p05", "prompt": "...", "refs": ["toby.png"], "w": 896, "h": 1184, "seed": 1}]
    refs (opcional, ate 3) sao relativas ao jobs.json. Imagens ja existentes na saida nao sao refeitas.
    Capa: acrescentar "color": true (nao recebe o texto de estilo preto e branco).

Regras aprendidas no teste de 2026-12-23:
    - Referencia = UM personagem sozinho em fundo branco. Uma cena inteira como referencia e copiada quase igual.
    - Cena com varios personagens: gerar antes a imagem de cada um e passar todas, citando "image 1", "image 2".
    - Contagem exata (pares de animais) falha com frequencia: usar --variacoes e escolher olhando.
    - Nunca pedir texto na imagem; o texto entra pelo pipeline.
Rede: precisa de huggingface.co e us.aws.cdn.hf.co liberados. Modelo com cerca de 16 GB.
"""
import argparse
import gc
import json
import os
import sys
import time
from pathlib import Path

MODELO = "black-forest-labs/FLUX.2-klein-4B"
PASTA = Path(os.environ.get("KLEIN_DIR", "/tmp/klein-model"))
ESTILO = (
    "Children's coloring book page, clean black line art on pure white background, thick bold outlines, "
    "rounded friendly cartoon shapes, large open areas easy to color, no shading, no grey, no text. "
)


def baixar():
    from huggingface_hub import snapshot_download

    snapshot_download(
        MODELO,
        local_dir=PASTA,
        allow_patterns=["*.json", "transformer/*", "text_encoder/*", "vae/*", "tokenizer/*", "scheduler/*"],
    )
    print("modelo em", PASTA)


def gerar(caminho, saida, variacoes):
    import torch
    from diffusers import Flux2KleinPipeline
    from PIL import Image
    from transformers import AutoModelForCausalLM

    base = Path(caminho).resolve().parent
    saida.mkdir(parents=True, exist_ok=True)
    fila = []
    for job in json.loads(Path(caminho).read_text(encoding="utf-8")):
        for v in range(variacoes):
            nome = job["id"] + (f"-v{v + 1}" if variacoes > 1 else "")
            if not (saida / f"{nome}.png").exists():
                fila.append((nome, job, job.get("seed", 1) + v))
    if not fila:
        print("nada a gerar")
        return

    # Texto e imagem em etapas separadas: os dois modelos juntos nao cabem em 16 GB.
    encoder = AutoModelForCausalLM.from_pretrained(PASTA / "text_encoder", dtype=torch.bfloat16)
    pipe = Flux2KleinPipeline.from_pretrained(PASTA, text_encoder=encoder, transformer=None, vae=None, torch_dtype=torch.bfloat16)
    textos = {}
    with torch.inference_mode():
        for _, job, _ in fila:
            if job["id"] not in textos:
                prompt = job["prompt"] if job.get("color") else ESTILO + job["prompt"]
                textos[job["id"]] = pipe.encode_prompt(prompt=prompt, device="cpu")[0].clone()
    del pipe, encoder
    gc.collect()

    pipe = Flux2KleinPipeline.from_pretrained(PASTA, text_encoder=None, tokenizer=None, torch_dtype=torch.bfloat16)
    for nome, job, seed in fila:
        inicio = time.time()
        refs = []
        for r in job.get("refs", []):
            img = Image.open(base / r).convert("RGB")
            img.thumbnail((768, 768), Image.LANCZOS)
            refs.append(img)
        with torch.inference_mode():
            img = pipe(
                image=refs or None,
                prompt_embeds=textos[job["id"]],
                width=job.get("w", 896),
                height=job.get("h", 1184),
                num_inference_steps=4,
                guidance_scale=1.0,
                generator=torch.Generator().manual_seed(seed),
            ).images[0]
        img.save(saida / f"{nome}.png")
        print(f"{nome}: {time.time() - inicio:.0f} s", flush=True)


def conferir(pasta):
    """Mede o que da para medir. Personagem, anatomia e contagem exigem olhar a imagem."""
    from PIL import Image

    for f in sorted(pasta.glob("*.png")):
        rgb = Image.open(f).convert("RGB")
        if sum(rgb.convert("HSV").getchannel("S").histogram()[60:]) > 0.05 * rgb.width * rgb.height:
            print(f"{f.name}: colorida, fora da conferencia de line art")
            continue
        img = rgb.convert("L")
        hist, total = img.histogram(), img.width * img.height
        cinza = sum(hist[60:200]) / total
        preto = sum(hist[:60]) / total
        tinta = img.point(lambda v: 255 if v < 128 else 0)
        w, h = img.size
        bordas = {"esquerda": (0, 0, 4, h), "direita": (w - 4, 0, w, h), "topo": (0, 0, w, 4), "base": (0, h - 4, w, h)}
        avisos = []
        if cinza > 0.06:
            avisos.append(f"muito cinza ({cinza:.1%})")
        if preto > 0.20:
            avisos.append(f"muito preto ({preto:.1%})")
        cortes = [n for n, caixa in bordas.items() if tinta.crop(caixa).getbbox()]
        if cortes:
            avisos.append("desenho encosta na borda: " + ", ".join(cortes))
        print(f"{f.name}: {'; '.join(avisos) or 'ok'} (cinza {cinza:.1%}, preto {preto:.1%})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("baixar")
    g = sub.add_parser("gerar")
    g.add_argument("jobs")
    g.add_argument("saida", type=Path)
    g.add_argument("--variacoes", type=int, default=1)
    c = sub.add_parser("conferir")
    c.add_argument("pasta", type=Path)
    a = ap.parse_args()
    if a.cmd == "baixar":
        baixar()
    elif a.cmd == "gerar":
        if not (PASTA / "model_index.json").exists():
            sys.exit(f"modelo ausente em {PASTA}: rode 'baixar' antes")
        gerar(a.jobs, a.saida, a.variacoes)
    else:
        conferir(a.pasta)


if __name__ == "__main__":
    main()
