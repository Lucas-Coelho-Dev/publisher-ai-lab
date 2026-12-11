"""Monta os prompts prontos de um livro a partir da biblia visual e das especificacoes de cena.

Uso (opcional; os arquivos gerados ja ficam no repositorio):
    python tools/build_prompts.py books/B0001-arca-de-noe

Le:
  <livro>/visual-bible.md            blocos fixos em ingles (STYLE, NEGATIVE, personagens, ANIMALS, ARK)
  <livro>/prompts/prompt-specs.json  cenas, folhas-modelo e referencias
Escreve:
  <livro>/prompts/character-sheets/CS-xx.md e <livro>/prompts/illustrations/I-xx.md

Assim as descricoes dos personagens sao sempre copiadas literalmente da biblia visual.
"""
import json
import re
import sys
from pathlib import Path


def load_blocks(bible_text):
    blocks = {}
    fences = re.findall(r"```\n(.*?)```", bible_text, flags=re.S)
    labels = re.findall(r"\*\*Bloco [^(]*\((\w+)\)\*\*", bible_text)
    for label, body in zip(labels, fences):
        blocks[label] = " ".join(body.split())
    for body in fences:
        for line in body.strip().splitlines():
            m = re.match(r"^([A-Z0-9-]+): (.+)$", line.strip())
            if m:
                blocks[m.group(1)] = m.group(2).strip()
    return blocks


def render(item, blocks, kind):
    chars = item.get("characters", [])
    refs = item.get("references", [])
    lines = [f"# {item['id']} — {item['title']}", ""]
    if item.get("page"):
        lines.append(f"- Página do livro: {item['page']}")
    lines += [
        f"- Ferramenta: {item.get('tool', 'Picsart Flow (nó de imagem)')}",
        f"- Proporção: **{item['aspect']}** · Mínimo para impressão: {item['min_px']}",
        f"- Anexar como referência: {', '.join(refs) if refs else 'nenhuma (esta imagem é a primeira referência)'}",
        f"- Gerar: {item.get('variants', 4)} variações e escolher a melhor pela checagem abaixo",
        f"- Salvar como: `assets/{'character-sheets' if kind == 'cs' else 'illustrations'}/{item['id']}.png`",
        "",
        "## Prompt (copiar tudo)",
        "```",
    ]
    prompt = []
    if refs:
        prompt.append(
            "Use the attached reference images as the exact character designs and drawing style. "
            "Keep every character identical to the references: same proportions, face, hair, beard, clothing patterns and accessories. "
            "Do not add, remove or redesign any feature."
        )
    prompt.append(item["scene"])
    prompt.append("Composition: " + item["composition"])
    for c in chars:
        prompt.append(f"{c} = {blocks[c]}")
    for extra in item.get("include", []):
        prompt.append(f"{extra} = {blocks[extra]}")
    prompt.append("Style: " + blocks["STYLE"])
    prompt.append(f"Format: {item['aspect']} aspect ratio, {item['orientation']}, for print in black ink on white paper.")
    prompt.append("Avoid: " + blocks["NEGATIVE"] + (", " + item["avoid_extra"] if item.get("avoid_extra") else ""))
    lines.append("\n\n".join(prompt))
    lines += ["```", "", "## Checagem antes de aprovar"]
    checks = item.get("checks", []) + [
        "Linhas pretas fechadas, sem cinza, sem sombra, sem texto",
        "Nada importante encostando na borda",
        "Mãos, patas, olhos e bicos corretos",
    ]
    for c in checks:
        lines.append(f"- [ ] {c}")
    lines += ["", "Se falhar: usar o prompt de correção adequado em `prompts/review-fix.md` e registrar em `production/production-log.csv`.", ""]
    return "\n".join(lines)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    book = Path(sys.argv[1]).resolve()
    blocks = load_blocks((book / "visual-bible.md").read_text(encoding="utf-8"))
    specs = json.loads((book / "prompts" / "prompt-specs.json").read_text(encoding="utf-8"))
    for kind, folder in (("cs", "character-sheets"), ("il", "illustrations")):
        out = book / "prompts" / folder
        out.mkdir(parents=True, exist_ok=True)
        for item in specs[folder]:
            missing = [c for c in item.get("characters", []) + item.get("include", []) if c not in blocks]
            if missing:
                raise SystemExit(f"{item['id']}: blocos ausentes na biblia visual: {missing}")
            (out / f"{item['id']}.md").write_text(render(item, blocks, kind), encoding="utf-8")
            print("gerado:", out / f"{item['id']}.md")


if __name__ == "__main__":
    main()
