"""Capa KDP completa (verso + lombada + frente) com sangria. Uso: python3 capa.py <paginas>"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

import montar as mt

IN = 72
A = mt.AQUI
pdfmetrics.registerFont(TTFont("L", str(mt.F / "LuckiestGuy-Regular.ttf")))
NAVY, YEL, ORG = HexColor("#12304f"), HexColor("#ffd23f"), HexColor("#f2542d")
CORES = [HexColor(x) for x in ("#ffd23f", "#8fd694", "#ff9f80", "#a7d8ff", "#d9b3ff")]
FRENTE = ["LIONQBKFOX", "XSHARKMOWL", "TIGERWPBEE"]


def contorno(c, t, x, y, tam, cor, esp):
    c.saveState()
    for modo, larg in ((1, esp), (0, 0)):
        o = c.beginText()
        o.setFont("L", tam)
        o.setTextOrigin(x - pdfmetrics.stringWidth(t, "L", tam) / 2, y)
        o.setTextRenderMode(2 if modo else 0)
        c.setLineJoin(1)
        c.setStrokeColor(NAVY)
        c.setFillColor(NAVY if modo else cor)
        c.setLineWidth(larg)
        o.textOut(t)
        c.drawText(o)
    c.restoreState()


def move_tucano(im):
    """Tira o tucano de tras do titulo e o recoloca menor, ao lado do quadro de letras."""
    ceu = im.getpixel((2400, 1400))
    caixa = (0, 0, 1400, 1520)
    rec = im.crop(caixa)
    dif = ImageChops.difference(rec, Image.new("RGB", rec.size, ceu)).convert("L")
    masc = dif.point(lambda v: 255 if v > 22 else 0).filter(ImageFilter.GaussianBlur(1.5))
    # folhas cortadas pela borda de cima da arte: completa com o reflexo delas
    alto = 260
    cheio, cm = Image.new("RGB", (1400, 1520 + alto), ceu), Image.new("L", (1400, 1520 + alto), 0)
    cheio.paste(rec, (0, alto))
    cm.paste(masc, (0, alto))
    rf, rm = ImageOps.flip(rec.crop((0, 0, 1400, alto))), ImageOps.flip(masc.crop((0, 0, 1400, alto)))
    zona = Image.new("L", (1400, alto), 0)
    d = ImageDraw.Draw(zona)
    d.polygon([(490, alto), (900, alto), (870, alto - 100), (740, alto - 205), (560, alto - 240), (490, alto - 240)], fill=255)
    d.polygon([(0, alto), (0, 0), (250, alto)], fill=255)
    cheio.paste(rf, (0, 0), ImageChops.multiply(rm, zona))
    cm.paste(ImageChops.multiply(rm, zona), (0, 0))
    rec, masc = cheio, cm
    im.paste(ceu, caixa)
    t = (round(rec.width * .56), round(rec.height * .56))
    im.paste(rec.resize(t, Image.LANCZOS), (0, 1250), masc.resize(t, Image.LANCZOS))
    return im


def painel(c, nome, x, w, h):
    im = Image.open(A / "assets" / "raw" / nome).convert("RGB")
    if "front" in nome:
        im = move_tucano(im)
    k = max(w / im.width, h / im.height)
    cw, ch = w / k, h / k
    im = im.crop((round((im.width - cw) / 2), round(im.height - ch), round((im.width + cw) / 2), im.height))
    im = im.resize((round(w / 72 * 300), round(h / 72 * 300)), Image.LANCZOS)
    im.save("/tmp/painel.jpg", quality=93)
    c.drawImage(ImageReader("/tmp/painel.jpg"), x, 0, w, h)
    print(nome, "ppi de origem", round(im.width / (w / 72)))


def letras(c, linhas, x, y, cel, marcas):
    """Quadro de letras com palavras marcadas; marcas = [(linha, coluna, dl, dc, tamanho)]."""
    n, m = len(linhas), len(linhas[0])
    c.setFillColor(white)
    c.setStrokeColor(NAVY)
    c.setLineWidth(4)
    c.roundRect(x - 8, y - n * cel - 8, m * cel + 16, n * cel + 16, 14, fill=1)
    c.setLineCap(1)
    for k, (r, q, dr, dc, t) in enumerate(marcas):
        c.setStrokeColor(CORES[k % 5])
        c.setLineWidth(cel * .8)
        c.line(x + (q + .5) * cel, y - (r + .5) * cel, x + (q + dc * (t - 1) + .5) * cel, y - (r + dr * (t - 1) + .5) * cel)
    c.setFillColor(NAVY)
    c.setFont("B", cel * .66)
    for r, l in enumerate(linhas):
        for q, ch in enumerate(l):
            c.drawCentredString(x + (q + .5) * cel, y - (r + .5) * cel - cel * .235, ch)


def main(pag):
    s = pag * 0.002252 * IN
    b, tw, H = .125 * IN, 8.5 * IN, 11.25 * IN
    W = 2 * (b + tw) + s
    c = canvas.Canvas(str(mt.OUT / "B0004_cover_en_kdp.pdf"), pagesize=(W, H), initialFontName="A")
    c.setTitle(f"{mt.T1} {mt.T2}")
    painel(c, "cover-back-up.png", 0, b + tw, H)
    painel(c, "cover-front-up.png", b + tw + s, b + tw, H)
    c.setFillColor(NAVY)
    c.rect(b + tw, 0, s, H, stroke=0, fill=1)
    # frente
    m = b + tw + s + tw / 2
    contorno(c, "WILD ANIMAL", m, H - 1.45 * IN, 82, white, 13)
    contorno(c, "SECRETS", m, H - 2.55 * IN, 100, YEL, 14)
    c.setFillColor(ORG)
    c.setStrokeColor(NAVY)
    c.setLineWidth(4)
    c.roundRect(m - 2.85 * IN, H - 3.42 * IN, 5.7 * IN, .62 * IN, 20, fill=1)
    c.setFillColor(white)
    c.setFont("L", 33)
    c.drawCentredString(m, H - 3.24 * IN, "WORD SEARCH FOR KIDS")
    letras(c, FRENTE, m - 2.3 * IN, H - 3.72 * IN, .46 * IN, [(0, 0, 0, 1, 4), (0, 7, 0, 1, 3), (1, 1, 0, 1, 5), (1, 7, 0, 1, 3), (2, 0, 0, 1, 5), (2, 7, 0, 1, 3)])
    y = H - 6.05 * IN
    c.setFillColor(NAVY)
    c.roundRect(m - 3.65 * IN, y - .2 * IN, 7.3 * IN, .82 * IN, 14, stroke=0, fill=1)
    c.setFillColor(YEL)
    c.setFont("L", 25)
    c.drawCentredString(m, y + .29 * IN, "AGES 8-12: 100 THEMED PUZZLES")
    c.setFillColor(white)
    c.setFont("L", 19)
    c.drawCentredString(m, y - .02 * IN, "WITH A HIDDEN ANSWER IN EVERY GRID")
    # lombada
    c.saveState()
    c.translate(b + tw + s / 2, H / 2)
    c.rotate(-90)
    c.setFillColor(white)
    c.setFont("L", 10)
    c.drawCentredString(0, -3.6, "WILD ANIMAL SECRETS   WORD SEARCH FOR KIDS   AGES 8-12")
    c.restoreState()
    # verso
    m, x, w = b + tw / 2, b + .6 * IN, tw - 1.2 * IN
    contorno(c, "CAN YOU CRACK THE SECRET?", m, H - 1.2 * IN, 36, YEL, 9)
    txt = ["How many hearts does an octopus have? What is a shark's skeleton made of? What is bigger than an ostrich's brain?",
           "Find the words. Read the letters that are left. Uncover the answer!"]
    pontos = ["100 animal puzzles in 10 habitats", "1,200 words to find", "3 levels: easy, medium and hard",
              "100 true animal facts", "10 pictures to color", "All solutions included"]
    c.setFillColor(white)
    c.setStrokeColor(NAVY)
    c.setLineWidth(4)
    c.roundRect(x, H - 5.75 * IN, w, 4.25 * IN, 18, fill=1)
    c.setFillColor(NAVY)
    y = H - 1.92 * IN
    for k, t in enumerate(txt):
        f = "A" if k == 0 else "B"
        c.setFont(f, 17)
        for l in simpleSplit(t, f, 17, w - 50):
            c.drawCentredString(m, y, l)
            y -= 24
        y -= 8
    pz = json.loads((A / "grids.json").read_text())[0]["puzzles"][0]
    for t in pontos:
        c.setFillColor(ORG)
        c.circle(m - 1.75 * IN, y + 5, 5, stroke=0, fill=1)
        c.setFillColor(NAVY)
        c.setFont("B", 16)
        c.drawString(m - 1.55 * IN, y, t)
        y -= 25.5
    # area do codigo de barras do KDP
    c.setFillColor(white)
    c.rect(b + tw - .25 * IN - 2 * IN, b + .25 * IN, 2 * IN, 1.2 * IN, stroke=0, fill=1)
    c.save()
    print(f"capa {W / IN:.3f} x {H / IN:.3f} pol, lombada {s / IN:.3f}")


if __name__ == "__main__":
    main(int(sys.argv[1]))
