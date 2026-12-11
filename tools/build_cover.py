"""Monta a capa completa (verso + lombada + frente) de um paperback KDP sem texto na lombada.

Uso:
    python tools/build_cover.py <frente.png> <verso.png> <paginas> <saida.pdf> [texto_do_verso]

Medidas: largura = 0,125 + 8,5 + lombada + 8,5 + 0,125 pol; altura = 11,25 pol (sangria de 0,125 pol).
Lombada = paginas x 0,002252 pol (papel branco, interior P&B; conferir na calculadora de capa do KDP).
As imagens sao cortadas para preencher cada painel e ampliadas para 300 DPI.
"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageStat
from pathlib import Path
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

DPI = 300
FONT = Path(__file__).resolve().parent / "fonts" / "Andika-Bold.ttf"


def fill(img, w, h):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def main():
    front, back, pages, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    text = sys.argv[5] if len(sys.argv) > 5 else ""
    bleed, trim_w, trim_h = 0.125, 8.5, 11.0
    spine = pages * 0.002252
    W, H = round((2 * bleed + 2 * trim_w + spine) * DPI), round((trim_h + 2 * bleed) * DPI)
    panel = round((bleed + trim_w) * DPI)
    sp = W - 2 * panel
    f = fill(Image.open(front).convert("RGB"), panel, H)
    b = fill(Image.open(back).convert("RGB"), panel, H)
    sheet = Image.new("RGB", (W, H))
    sheet.paste(b, (0, 0))
    sheet.paste(f, (panel + sp, 0))
    if sp > 0:
        edge = Image.blend(b.crop((panel - 4, 0, panel, H)).resize((sp, H)), f.crop((0, 0, 4, H)).resize((sp, H)), 0.5)
        sheet.paste(edge, (panel, 0))
    if text:
        d = ImageDraw.Draw(sheet)
        font = ImageFont.truetype(str(FONT), 64)
        margin = round((bleed + 0.6) * DPI)
        box_w = panel - 2 * margin
        lines = []
        for para in text.split("\n"):
            line = ""
            for word in para.split(" "):
                t = (line + " " + word).strip()
                if d.textlength(t, font=font) <= box_w - 120:
                    line = t
                else:
                    lines.append(line)
                    line = word
            lines.append(line)
            lines.append("")
        lines = lines[:-1]
        lh = 84
        top = round((bleed + 0.7) * DPI)
        d.rounded_rectangle((margin, top, margin + box_w, top + 80 + lh * len(lines)), radius=50, fill="white")
        y = top + 40
        for ln in lines:
            d.text((margin + box_w / 2, y), ln, font=font, fill=(25, 45, 90), anchor="ma")
            y += lh
    c = canvas.Canvas(out, pagesize=(W / DPI * 72, H / DPI * 72))
    import io
    buf = io.BytesIO()
    sheet.save(buf, "JPEG", quality=92, dpi=(DPI, DPI))
    buf.seek(0)
    c.drawImage(ImageReader(buf), 0, 0, W / DPI * 72, H / DPI * 72)
    c.save()
    sheet.resize((W // 6, H // 6)).save(Path(out).with_suffix(".preview.png"))
    print(f"Capa: {out}  {W / DPI:.3f} x {H / DPI:.3f} pol, lombada {spine:.3f} pol, {W}x{H} px")


if __name__ == "__main__":
    main()
