"""Teste ponta a ponta do pipeline sem rede e sem creditos (ilustracoes simuladas).

Uso:  python3 tools/test_pipeline.py
Cria um livro de 24 paginas em 3 idiomas numa pasta temporaria, roda check, manifest, generate --mock e build,
e confere paginas dos PDFs, medidas das capas e arquivos do pacote.
"""
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
PIPE = [sys.executable, str(ROOT / "tools" / "pipeline.py")]
L = lambda en, pt, es: {"en": en, "pt": pt, "es": es}


def fixture():
    ills = [{"id": "cover-front", "kind": "cover", "prompt": "Front cover art: a lamb on a hill, empty sky on top."},
            {"id": "cover-back", "kind": "cover", "prompt": "Back cover art: soft hills, empty sky."}]
    pages = [{"type": "title", "title": L("Test Lamb", "Cordeiro Teste", "Cordero de Prueba"),
              "subtitle": L("A coloring book", "Um livro de colorir", "Un libro para colorear"), "image": "P01"},
             {"type": "owner", "heading": L("This book belongs to:", "Este livro pertence a:", "Este libro pertenece a:"),
              "intro": L("Hello!", "Olá!", "¡Hola!"), "image": "P02", "credits": L("AI-assisted.", "Feito com IA.", "Hecho con IA.")}]
    for i in range(3, 24):
        ills.append({"id": f"p{i:02d}", "prompt": f"Scene {i}: the lamb playing."})
        pages.append({"type": "story", "text": L(f"Page {i}.", f"Página {i}.", f"Página {i}."), "image": f"P{i:02d}"})
    ills += [{"id": "p01", "prompt": "Title art."}, {"id": "p02", "prompt": "Owner art."}, {"id": "p24", "prompt": "End art."}]
    pages.append({"type": "end", "text": L("The End!", "Fim!", "¡Fin!"), "image": "P24"})
    return {
        "id": "B9999-teste", "languages": ["en", "pt", "es"], "platforms": ["kdp", "ingramspark", "lulu"],
        "title": L("Test Lamb", "Cordeiro Teste", "Cordero de Prueba"),
        "subtitle": L("A coloring book for kids", "Um livro de colorir para criancas", "Un libro para colorear"),
        "style": "Black line art.", "characters": "A small lamb.",
        "illustrations": ills, "pages": pages,
        "cover": {"front": "cover-front", "back": "cover-back", "back_text": L("Back.", "Verso.", "Reverso.")},
        "filler_page": {"type": "draw", "heading": L("Draw!", "Desenhe!", "¡Dibuja!")},
        "listing": {k: {"keywords": ["a", "b"], "description": "desc"} for k in ("en", "pt", "es")},
    }


def run(*args):
    r = subprocess.run(PIPE + list(args), capture_output=True, text=True, cwd=ROOT)
    return r.returncode, r.stdout + r.stderr


def main():
    with tempfile.TemporaryDirectory() as tmp:
        book = Path(tmp) / "B9999-teste" / "book.json"
        book.parent.mkdir()
        book.write_text(json.dumps(fixture(), ensure_ascii=False), encoding="utf-8")
        code, out = run("check", str(book))
        assert code == 0, out
        code, out = run("manifest", str(book))
        assert code == 0, out
        m2 = json.loads((book.parent / "picsart" / "manifest-2-paginas.json").read_text())
        assert len(m2["jobs"]) == 25 and m2["jobs"][0]["imageUrls"] == ["saida/1-capa/cover-front.png"], m2["jobs"][0]
        code, out = run("all", str(book), "--mock")
        assert code == 0, out
        final = book.parent / "production" / "final"
        for lang in ("en", "pt", "es"):
            assert len(PdfReader(final / lang / f"B9999_interior_{lang}.pdf").pages) == 24
            assert len(PdfReader(final / lang / f"B9999_interior_{lang}_32p.pdf").pages) == 32
            box = PdfReader(final / lang / f"B9999_cover_{lang}_kdp.pdf").pages[0].mediabox
            w_in, h_in = float(box.width) / 72, float(box.height) / 72
            assert abs(w_in - (17.25 + 24 * 0.002252)) < 0.01 and abs(h_in - 11.25) < 0.01, (w_in, h_in)
            assert (final / lang / "cadastro.md").exists()
        names = zipfile.ZipFile(final / "B9999_pacote_en-pt-es.zip").namelist()
        # por idioma: 2 miolos (24 e 32 p), 3 capas, 3 previas, cadastro; mais o relatorio
        assert "RELATORIO.md" in names and len(names) == 3 * 9 + 1, sorted(names)
        # sem chave: generate falha com orientacao, sem quebrar
        code, out = run("generate", str(book), "--only", "p03")
        assert "PICSART_API_KEY" in out, out
    print("test_pipeline: OK")


if __name__ == "__main__":
    main()
