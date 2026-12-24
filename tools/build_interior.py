"""Monta o PDF do interior de um livro a partir de production/layout.json.

Uso:
    python tools/build_interior.py books/B0001-arca-de-noe/production/layout.json

Requer Python 3, Pillow e reportlab. Fontes: tools/fonts (Andika, licenca OFL, incorporada no PDF).
Imagens ausentes viram caixas tracejadas com o ID, para revisar a diagramacao antes das ilustracoes.
O PDF so e "final" quando nenhuma caixa de substituicao aparece e a revisao tecnica passa.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

PT = 72.0
FONT_DIR = Path(__file__).resolve().parent / "fonts"
pdfmetrics.registerFont(TTFont("Andika", str(FONT_DIR / "Andika-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Andika-Bold", str(FONT_DIR / "Andika-Bold.ttf")))


class Book:
    def __init__(self, cfg, base):
        self.cfg = cfg
        self.base = base
        self.w = cfg["trim_in"][0] * PT
        self.h = cfg["trim_in"][1] * PT
        self.m = cfg["safety_margin_in"] * PT
        self.missing = []
        self.low_res = []

    # ---------- utilidades ----------
    def wrap(self, text, font, size, width):
        lines = []
        for para in text.split("\n"):
            words, line = para.split(" "), ""
            for w in words:
                test = (line + " " + w).strip()
                if pdfmetrics.stringWidth(test, font, size) <= width:
                    line = test
                else:
                    lines.append(line)
                    line = w
            lines.append(line)
        return lines

    def text_block(self, c, text, top, size, font="Andika", align="center", leading=1.3, width=None):
        width = width or (self.w - 2 * self.m)
        y = top - size
        for line in self.wrap(text, font, size, width):
            c.setFont(font, size)
            if align == "center":
                c.drawCentredString(self.w / 2, y, line)
            else:
                c.drawString(self.m, y, line)
            y -= size * leading
        return y + size * leading - size * 0.3  # base do bloco

    def image(self, c, ref, x, y, w, h, label=None):
        """Desenha a imagem ajustada (sem distorcer) e centralizada no retangulo."""
        spec = self.cfg["images"].get(ref, {"file": ref})
        path = (self.base / spec["file"]).resolve()
        crop = spec.get("crop")
        if not path.exists():
            self.missing.append(f"{ref} -> {spec['file']}")
            c.setDash(6, 4)
            c.setLineWidth(1.5)
            c.rect(x, y, w, h)
            c.setDash()
            c.setFont("Andika-Bold", 16)
            c.drawCentredString(x + w / 2, y + h / 2 + 8, f"[{ref}]")
            c.setFont("Andika", 11)
            c.drawCentredString(x + w / 2, y + h / 2 - 12, label or spec.get("note", "imagem pendente"))
            return
        img = Image.open(path)
        if spec.get("erase"):  # retangulos (fracoes da imagem inteira) apagados antes do corte
            img = img.convert("L")
            d = ImageDraw.Draw(img)
            for x0, y0, x1, y1 in spec["erase"]:
                d.rectangle((x0 * img.width, y0 * img.height, x1 * img.width, y1 * img.height), fill=255)
        if crop:
            W, H = img.size
            img = img.crop((int(crop[0] * W), int(crop[1] * H), int(crop[2] * W), int(crop[3] * H)))
        iw, ih = img.size
        scale = min(w / iw, h / ih)
        dw, dh = iw * scale, ih * scale
        dpi = iw / (dw / PT)
        if dpi < self.cfg.get("min_dpi", 300) - 1:
            self.low_res.append(f"{ref}: {dpi:.0f} DPI efetivo")
        c.drawImage(ImageReader(img.convert("L")), x + (w - dw) / 2, y + (h - dh) / 2, dw, dh)
        return x + (w - dw) / 2, y + (h - dh) / 2, dw, dh

    # ---------- tipos de pagina ----------
    def page(self, c, p):
        t = p["type"]
        top = self.h - self.m
        left, inner_w = self.m, self.w - 2 * self.m
        bottom = self.m

        if t == "title":
            y = self.text_block(c, p["title"], top, 40, "Andika-Bold", leading=1.15)
            y = self.text_block(c, p["subtitle"], y - 10, 20)
            self.image(c, p["image"], left, bottom, inner_w, y - 20 - bottom)

        elif t == "scene":
            # Ilustracao de pagina inteira (retrato) com faixa branca no topo; o texto entra sobre essa faixa.
            self.image(c, p["image"], left, bottom, inner_w, top - bottom)
            self.text_block(c, p["text"], top - 6, p.get("size", 20))

        elif t == "story":
            # Texto no topo e ilustracao ajustada no espaco abaixo (funciona com qualquer imagem, com ou sem faixa vazia).
            y = self.text_block(c, p["text"], top, p.get("size", 19), p.get("font", "Andika"))
            if p.get("subtext"):
                y = self.text_block(c, p["subtext"], y - 4, p.get("subsize", 16))
            self.image(c, p["image"], left, bottom, inner_w, y - 16 - bottom)

        elif t == "cast":
            # Apresentacao de personagens: faixas de imagem com os nomes logo abaixo de cada figura.
            y = self.text_block(c, p["heading"], top, 26, "Andika-Bold") - 10
            rows = p["rows"]
            row_h = (y - bottom - 34 * len(rows)) / len(rows)
            for r in rows:
                box = self.image(c, r["image"], left, y - row_h, inner_w, row_h)
                if box:
                    bx, by, bw, bh = box
                    c.setFont("Andika-Bold", 16)
                    for fx, name in r["labels"]:
                        c.drawCentredString(bx + fx * bw, by - 20, name)
                y -= row_h + 34

        elif t == "certificate_art":
            # Moldura desenhada na propria ilustracao; o texto entra no miolo da moldura.
            bx, by, bw, bh = self.image(c, p["image"], left, bottom, inner_w, top - bottom)
            y = self.text_block(c, p["heading"], by + bh * 0.74, 30, "Andika-Bold", width=bw * 0.62)
            c.setLineWidth(1.5)
            c.line(self.w / 2 - bw * 0.27, y - 40, self.w / 2 + bw * 0.27, y - 40)
            self.text_block(c, p["text"], y - 56, 17, width=bw * 0.58)

        elif t == "full_image":
            self.image(c, p["image"], left, bottom, inner_w, top - bottom)
            y = self.text_block(c, p["heading"], top - 4, 22, "Andika-Bold")
            if p.get("subheading"):
                self.text_block(c, p["subheading"], y - 4, 17)

        elif t == "title_overlay":
            self.image(c, p["image"], left, bottom, inner_w, top - bottom)
            y = self.text_block(c, p["title"], top - 4, 40, "Andika-Bold", leading=1.15)
            self.text_block(c, p["subtitle"], y - 8, 20)

        elif t == "activity":
            y = self.text_block(c, p["heading"], top, 22, "Andika-Bold")
            if p.get("subheading"):
                y = self.text_block(c, p["subheading"], y - 4, 17)
            self.image(c, p["image"], left, bottom, inner_w, y - 14 - bottom)

        elif t == "owner":
            y = self.text_block(c, p.get("heading", "Este livro pertence a:"), top - 40, 30, "Andika-Bold")
            c.setLineWidth(2)
            c.line(left + 40, y - 50, self.w - self.m - 40, y - 50)
            y2 = y - 80
            if p.get("intro"):
                y2 = self.text_block(c, p["intro"], y2, 18) - 20
            self.image(c, p["image"], left, bottom + 60, inner_w, y2 - bottom - 60)
            self.text_block(c, p["credits"], bottom + 40, 10)

        elif t == "sequence":
            y = self.text_block(c, p["heading"], top, 22, "Andika-Bold")
            cell_w, cell_h = (inner_w - 20) / 2, (y - 14 - bottom - 20) / 2
            for i, ref in enumerate(p["images"]):
                cx = left + (i % 2) * (cell_w + 20)
                cy = y - 14 - (i // 2 + 1) * cell_h - (i // 2) * 20
                self.image(c, ref, cx, cy + 40, cell_w, cell_h - 50)
                c.setLineWidth(2.5)
                c.rect(cx + cell_w / 2 - 20, cy, 40, 34)

        elif t == "questions":
            y = self.text_block(c, p["heading"], top, 26, "Andika-Bold")
            y -= 16
            for i, q in enumerate(p["questions"], 1):
                y = self.text_block(c, f"{i}. {q}", y, 17, align="left") - 18
            # Grande de proposito: a arte muito reduzida fica com linhas abaixo de 0,75 pt.
            self.image(c, p["image"], self.w / 2 - 180, bottom, 360, min(y - 20 - bottom, 360))

        elif t == "certificate":
            c.setLineWidth(5)
            c.roundRect(left, bottom, inner_w, self.h - 2 * self.m, 30)
            c.setLineWidth(2)
            c.roundRect(left + 12, bottom + 12, inner_w - 24, self.h - 2 * self.m - 24, 22)
            y = self.text_block(c, p["heading"], top - 50, 36, "Andika-Bold")
            y = self.text_block(c, "______________________________", y - 40, 20)
            y = self.text_block(c, p["text"], y - 20, 20, width=inner_w - 100)
            self.image(c, p["image"], self.w / 2 - 120, bottom + 90, 240, y - bottom - 130)
            self.text_block(c, p.get("date_label", "Data: ____ / ____ / ________"), bottom + 70, 16)

        elif t == "answers":
            y = self.text_block(c, p["heading"], top, 24, "Andika-Bold")
            cell_w = (inner_w - 20) / 2
            cell_h = (y - 20 - bottom - 20) / 2
            for i, item in enumerate(p["items"]):
                cx = left + (i % 2) * (cell_w + 20)
                cy = y - 20 - (i // 2 + 1) * cell_h - (i // 2) * 20
                c.setFont("Andika-Bold", 13)
                c.drawCentredString(cx + cell_w / 2, cy + cell_h - 12, item["label"])
                if "image" in item:
                    self.image(c, item["image"], cx, cy, cell_w, cell_h - 24)
                else:
                    self.text_block(c, item["text"], cy + cell_h - 40, 15, width=cell_w)

        elif t == "text":
            y = self.text_block(c, p["heading"], top - 20, 24, "Andika-Bold")
            for para in p["paragraphs"]:
                y = self.text_block(c, para, y - 14, p.get("size", 14), align="left") - 6
            if p.get("image"):
                self.image(c, p["image"], self.w / 2 - 150, bottom, 300, min(y - 30 - bottom, 260))

        elif t == "draw":
            # Pagina livre para desenhar (usada para completar o minimo de paginas de uma plataforma).
            y = self.text_block(c, p["heading"], top, 24, "Andika-Bold")
            c.setLineWidth(3)
            c.roundRect(left, bottom, inner_w, y - 20 - bottom, 24)

        elif t == "end":
            y = self.text_block(c, p["text"], top - 120, 32, "Andika-Bold")
            self.image(c, p["image"], self.w / 2 - 150, y - 360, 300, 320)

        else:
            raise ValueError(f"Tipo de pagina desconhecido: {t}")

    def build(self, out):
        out.parent.mkdir(parents=True, exist_ok=True)
        c = canvas.Canvas(str(out), pagesize=(self.w, self.h), initialFontName="Andika")  # sem Helvetica: o KDP exige fontes incorporadas
        c.setTitle(self.cfg["title"])
        c.setAuthor(self.cfg.get("author", ""))
        for p in self.cfg["pages"]:
            self.page(c, p)
            c.showPage()
        c.save()
        n = len(self.cfg["pages"])
        print(f"PDF: {out} ({n} paginas)")
        if n % 2 or n < 24:
            print("ATENCAO: KDP paperback exige numero par de paginas e minimo de 24.")
        print(f"Imagens pendentes: {len(self.missing)}")
        for m in self.missing:
            print("  -", m)
        if self.low_res:
            print("Resolucao abaixo do minimo:")
            for m in self.low_res:
                print("  -", m)
        return not self.missing and not self.low_res


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    cfg_path = Path(sys.argv[1]).resolve()
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    book = Book(cfg, cfg_path.parent.parent)
    ready = book.build(cfg_path.parent / cfg["output"])
    print("Status:", "SEM PENDENCIAS DE IMAGEM" if ready else "RASCUNHO (pendencias acima)")


if __name__ == "__main__":
    main()
