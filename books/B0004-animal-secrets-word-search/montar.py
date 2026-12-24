"""Monta miolo e capa KDP a partir de grids.json e assets. Uso: python3 montar.py miolo|capa"""
import json
import random
import sys
from pathlib import Path

from PIL import Image
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

import gerar_grades as gg

AQUI = Path(__file__).resolve().parent
F = AQUI.parents[1] / "tools" / "fonts"
pdfmetrics.registerFont(TTFont("A", str(F / "Andika-Regular.ttf")))
pdfmetrics.registerFont(TTFont("B", str(F / "Andika-Bold.ttf")))
IN = 72
W, H = 8.5 * IN, 11 * IN
OUT = AQUI / "production" / "final"
T1, T2 = "Wild Animal Secrets", "Word Search for Kids"
SUB = "Ages 8-12: 100 Themed Puzzles with a Hidden Answer in Every Grid"
NIVEL = {"easy": ("EASY", 1, "Words go across and down."),
         "medium": ("MEDIUM", 2, "Words go across, down and diagonally."),
         "hard": ("HARD", 3, "Words go in every direction, even backwards!")}
PASTA = AQUI / "assets" / "print"


class Livro:
    def __init__(s, caminho):
        s.c = canvas.Canvas(str(caminho), pagesize=(W, H), initialFontName="A")
        s.c.setTitle(f"{T1} {T2}")
        s.p = 1

    def m(s):
        """Margens: interna 0,625 pol, externa 0,5 pol."""
        a, b = 0.625 * IN, 0.5 * IN
        return (a, W - b) if s.p % 2 else (b, W - a)

    def fim(s, numero=True):
        if numero:
            a, b = s.m()
            s.c.setFillGray(0)
            s.c.setFont("A", 11)
            s.c.drawCentredString((a + b) / 2, 0.4 * IN, str(s.p))
        s.c.showPage()
        s.p += 1

    def centro(s, t, x, y, fonte, tam, larg=None):
        while larg and pdfmetrics.stringWidth(t, fonte, tam) > larg:
            tam -= 0.5
        s.c.setFont(fonte, tam)
        s.c.drawCentredString(x, y, t)

    def texto(s, t, x, y, larg, tam=14, fonte="A", lh=1.4, centro=False):
        s.c.setFont(fonte, tam)
        for l in simpleSplit(t, fonte, tam, larg):
            (s.c.drawCentredString if centro else s.c.drawString)(x + larg / 2 if centro else x, y, l)
            y -= tam * lh
        return y

    def imagem(s, nome, x, y, w, h):
        im = Image.open(PASTA / f"{nome}.png").convert("L")
        k = min(w / im.width, h / im.height)
        s.c.drawImage(ImageReader(im.convert("1")), x + (w - im.width * k) / 2, y + (h - im.height * k) / 2, im.width * k, im.height * k)


def patas(L, x, y, cheias):
    """Tres patinhas indicam o nivel."""
    c = L.c
    for i in range(3):
        cx = x + i * 21
        for dx, dy, rx, ry in ((0, -2, 5, 4), (-6, 4, 2.1, 2.8), (-2.2, 7.5, 2.1, 2.8), (2.2, 7.5, 2.1, 2.8), (6, 4, 2.1, 2.8)):
            c.ellipse(cx + dx - rx, y + dy - ry, cx + dx + rx, y + dy + ry, stroke=1, fill=1 if i < cheias else 0)


def grade(L, pz, x, y, lado, tam, sol=False):
    """x, y = canto superior esquerdo."""
    c, g = L.c, pz["grid"]
    n = len(g)
    cel = lado / n
    if sol:
        c.saveState()
        c.setStrokeGray(0.78)
        c.setLineCap(1)
        c.setLineWidth(cel * 0.74)
        for w, (r, cc, dr, dc) in pz["pos"].items():
            k = len(gg.limpa(w)) - 1
            c.line(x + (cc + .5) * cel, y - (r + .5) * cel, x + (cc + dc * k + .5) * cel, y - (r + dr * k + .5) * cel)
        c.restoreState()
    for r in range(n):
        for k in range(n):
            c.setFont("B" if not sol or [r, k] in pz["secret"] or (r, k) in pz["secret"] else "A", tam)
            c.drawCentredString(x + (k + .5) * cel, y - (r + .5) * cel - tam * 0.36, g[r][k])
            if sol and ([r, k] in pz["secret"] or (r, k) in pz["secret"]):
                c.setLineWidth(0.7)
                c.rect(x + k * cel + .7, y - (r + 1) * cel + .7, cel - 1.4, cel - 1.4)
    c.setLineWidth(0.8 if sol else 2)
    c.roundRect(x - 3, y - lado - 3, lado + 6, lado + 6, 4 if sol else 10)


def tracos(L, resposta, x0, x1, y):
    """Um traco para cada letra; espaco maior entre palavras."""
    c = L.c
    un = sum(1 if ch != " " else 0.6 for ch in resposta)
    passo = min(31, (x1 - x0) / un)
    x = (x0 + x1 - un * passo) / 2
    c.setLineWidth(1.6)
    for ch in resposta:
        if ch != " ":
            c.line(x + passo * .1, y, x + passo * .9, y)
        x += passo if ch != " " else passo * .6


def miolo():
    caps = json.loads((AQUI / "grids.json").read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    L = Livro(OUT / "B0004_interior_en.pdf")
    c = L.c
    # 1 titulo
    L.centro(T1, W / 2, 9.35 * IN, "B", 46, 7.2 * IN)
    L.centro(T2, W / 2, 8.6 * IN, "B", 33)
    L.texto(SUB, 1.2 * IN, 8.0 * IN, 6.1 * IN, 17, centro=True)
    for k, nome in enumerate(("i04", "i05", "i10", "i08")):
        L.imagem(nome, (1.05 + (k % 2) * 3.3) * IN, (4.3 if k < 2 else 1.5) * IN, 3.1 * IN, 2.7 * IN)
    c.setFont("A", 15)
    c.drawString(1.5 * IN, 0.95 * IN, "This book belongs to:")
    c.line(3.75 * IN, 0.92 * IN, 7 * IN, 0.92 * IN)
    L.fim(False)
    # 2 creditos
    a, b = L.m()
    y = L.texto(f"{T1} {T2}", a, 4.4 * IN, b - a, 13, "B")
    y = L.texto(SUB, a, y, b - a, 12)
    y = L.texto("Copyright © 2026. All rights reserved. No part of this book may be copied or sold without written permission, "
                "except for a page used by one family or one classroom.", a, y - 14, b - a, 11)
    y = L.texto("The words and pictures in this book were created with the help of artificial intelligence tools. "
                "Every puzzle was checked by a computer program: each word on the list appears exactly once in its grid.", a, y - 10, b - a, 11)
    L.texto("Some pictures can be colored. Crayons and colored pencils work best.", a, y - 10, b - a, 11)
    L.fim(False)
    # 3 como jogar
    a, b = L.m()
    L.centro("How to Play", (a + b) / 2, 9.9 * IN, "B", 34)
    y = 9.35 * IN
    for k, t in enumerate(("Read the animal question at the top of the page.",
                           "Find all the words on the list and circle them in the grid. Words can share letters.",
                           "Now look at the letters you did not use. Start at the top left and read across, row by row.",
                           "Write the first unused letters on the blanks, one letter on each blank. You found the secret answer!",
                           "Turn to Secret Answers at the back of the book to learn more.")):
        c.circle(a + 12, y + 5, 12, stroke=0, fill=1)
        c.setFillGray(1)
        L.centro(str(k + 1), a + 12, y + .5, "B", 14)
        c.setFillGray(0)
        y = L.texto(t, a + 34, y, b - a - 34, 15, lh=1.3) - 9
    demo = {"n": 0, "title": "demo", "words": ["LION", "ZEBRA", "HIPPO", "TIGER"], "answer": "ROAR"}
    for sem in range(9999):
        r = gg.tentar(demo, 7, [gg.E, gg.S], random.Random(sem))
        if r:
            break
    demo["grid"], pos, demo["secret"] = r
    demo["pos"] = {w: pos[w] for w in demo["words"]}
    gg.conferir(demo, 7, [gg.E, gg.S])
    lado = 2.7 * IN
    ytop = y - 26
    L.centro("Example: What sound does a lion make?", (a + b) / 2, ytop + 12, "B", 16)
    ytop -= 8
    grade(L, demo, a + .35 * IN, ytop, lado, 17, sol=True)
    xx = a + lado + .9 * IN
    yy = ytop - 14
    for w in demo["words"]:
        c.setFont("A", 15)
        c.drawString(xx, yy, w)
        c.setLineWidth(1)
        c.line(xx - 2, yy + 5, xx + pdfmetrics.stringWidth(w, "A", 15) + 2, yy + 5)
        yy -= 21
    yy = L.texto("The first four unused letters are in boxes. They spell:", xx, yy - 8, b - xx, 14, lh=1.3)
    for k, ch in enumerate("ROAR"):
        c.setFont("B", 22)
        c.drawCentredString(xx + 14 + k * 30, yy - 16, ch)
        c.setLineWidth(1.6)
        c.line(xx + 2 + k * 30, yy - 21, xx + 26 + k * 30, yy - 21)
    yb = 1.45 * IN
    for k, nv in enumerate(("easy", "medium", "hard")):
        nome, q, d = NIVEL[nv]
        patas(L, a + 14, yb - k * 24 + 3, q)
        c.setFont("B", 13)
        c.drawString(a + 80, yb - k * 24, nome)
        c.setFont("A", 13)
        c.drawString(a + 150, yb - k * 24, d)
    L.fim()
    # 4 sumario
    a, b = L.m()
    L.centro("Your Animal Adventure", (a + b) / 2, 9.8 * IN, "B", 32)
    y = 9.1 * IN
    pag = 5
    for k, cap in enumerate(caps):
        L.imagem(f"i{k + 1:02d}", a, y - 20, 42, 42)
        c.setFont("B", 17)
        c.drawString(a + 56, y, cap["name"])
        patas(L, b - 120, y + 2, NIVEL[cap["level"]][1])
        c.setFont("A", 15)
        c.drawRightString(b, y, str(pag))
        pag += 11
        y -= 50
    for t, p in (("Secret Answers", 115), ("Puzzle Solutions", 119)):
        c.setFont("B", 17)
        c.drawString(a + 56, y, t)
        c.setFont("A", 15)
        c.drawRightString(b, y, str(p))
        y -= 38
    L.fim()
    for k, cap in enumerate(caps):
        a, b = L.m()
        assert L.p == 5 + 11 * k
        L.centro(cap["name"], (a + b) / 2, 9.85 * IN, "B", 36, b - a)
        nome, q, d = NIVEL[cap["level"]]
        c.setFont("A", 15)
        t = f"{nome}: {d}"
        tw = pdfmetrics.stringWidth(t, "A", 15) + 72
        patas(L, (a + b - tw) / 2 + 8, 9.4 * IN + 3, q)
        c.drawString((a + b - tw) / 2 + 72, 9.4 * IN, t)
        L.imagem(f"c{k + 1:02d}", a, .8 * IN, b - a, 8.35 * IN)
        L.fim()
        for pz in cap["puzzles"]:
            a, b = L.m()
            m = (a + b) / 2
            c.setFont("B", 13)
            c.drawString(a, 10.2 * IN, f"PUZZLE {pz['n']}")
            patas(L, b - 50, 10.2 * IN + 2, q)
            L.centro(pz["title"], m, 10.08 * IN, "B", 26, b - a - 190)
            ls = simpleSplit(pz["question"], "A", 15, b - a - 74)
            assert len(ls) <= 2, pz["title"]
            c.setLineWidth(1.4)
            c.roundRect(a, 9.18 * IN, b - a, .72 * IN, 10)
            L.imagem(f"i{k + 1:02d}", a + 6, 9.18 * IN + 3, 46, 46)
            y = 9.54 * IN + (len(ls) - 1) * 10 - 5
            for l in ls:
                c.setFont("A", 15)
                c.drawString(a + 62, y, l)
                y -= 20
            lado = 6.05 * IN
            grade(L, pz, m - lado / 2, 8.98 * IN, lado, {12: 25, 14: 22, 15: 20.5}[len(pz["grid"])])
            col = 3 if len(pz["words"]) <= 12 else 4
            if len(pz["words"]) == 10:
                col = 4
            lin = -(-len(pz["words"]) // col)
            y0 = 2.6 * IN
            for i, w in enumerate(pz["words"]):
                cx = a + (b - a) / col * (i % col + .5)
                L.centro(w.upper(), cx, y0 - (i // col) * 20, "A", 13.5, (b - a) / col - 6)
            L.centro("SECRET ANSWER", m, 1.36 * IN, "B", 12)
            tracos(L, pz["answer"], a, b, .84 * IN)
            L.fim()
    # respostas secretas
    todos = [p for cap in caps for p in cap["puzzles"]]
    assert L.p == 115
    for i in range(0, 100, 25):
        a, b = L.m()
        L.centro("Secret Answers", (a + b) / 2, 10.1 * IN, "B", 26)
        y = 9.72 * IN
        for pz in todos[i:i + 25]:
            c.setFont("B", 11.5)
            c.drawRightString(a + 24, y, str(pz["n"]))
            c.drawString(a + 32, y, pz["answer"])
            dx = pdfmetrics.stringWidth(pz["answer"] + "  ", "B", 11.5)
            pal, lin, larg = pz["fact"].split(), "", b - a - 32 - dx
            x = a + 32 + dx
            while pal:
                if pdfmetrics.stringWidth((lin + " " + pal[0]).strip(), "A", 11.5) > larg:
                    c.setFont("A", 11.5)
                    c.drawString(x, y, lin)
                    y -= 14
                    lin, x, larg = "", a + 32, b - a - 32
                lin = (lin + " " + pal.pop(0)).strip()
            c.setFont("A", 11.5)
            c.drawString(x, y, lin)
            y -= 17
        assert y > .55 * IN, y
        L.fim()
    for i in range(0, 100, 12):
        a, b = L.m()
        L.centro("Puzzle Solutions", (a + b) / 2, 10.1 * IN, "B", 26)
        lado = 2.17 * IN
        vao = (b - a - 3 * lado) / 2
        for k, pz in enumerate(todos[i:i + 12]):
            x, y = a + (k % 3) * (lado + vao), 9.62 * IN - (k // 3) * 2.32 * IN
            L.centro(f"{pz['n']}. {pz['title']}", x + lado / 2, y + 6, "B", 8.5, lado)
            grade(L, pz, x + .06 * IN, y, lado - .12 * IN, 8.4 if len(pz["grid"]) == 12 else 7.3, sol=True)
        L.fim()
    # certificado
    a, b = L.m()
    m = (a + b) / 2
    c.setLineWidth(3)
    c.roundRect(a, .8 * IN, b - a, 9.4 * IN, 20)
    c.setLineWidth(1)
    c.roundRect(a + 9, .8 * IN + 9, b - a - 18, 9.4 * IN - 18, 14)
    L.centro("Animal Expert", m, 9.05 * IN, "B", 42)
    L.centro("This certificate is awarded to", m, 8.4 * IN, "A", 18)
    c.line(a + 70, 7.65 * IN, b - 70, 7.65 * IN)
    L.centro("for finding 1,200 hidden words", m, 7.1 * IN, "A", 18)
    L.centro("and uncovering 100 animal secrets!", m, 6.75 * IN, "A", 18)
    L.imagem("i10", m - 1.9 * IN, 2.6 * IN, 3.8 * IN, 3.8 * IN)
    c.setFont("A", 14)
    c.drawString(a + 70, 1.6 * IN, "Date:")
    c.line(a + 112, 1.58 * IN, b - 70, 1.58 * IN)
    L.fim(False)
    c.save()
    print("paginas:", L.p - 1)


if __name__ == "__main__":
    {"miolo": miolo}[sys.argv[1]]()
