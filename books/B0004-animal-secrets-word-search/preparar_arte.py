"""Escolhe os desenhos aprovados, corrige detalhes e grava line art pronta em assets/print."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

A = Path(__file__).resolve().parent
sys.path.insert(0, str(A.parents[1] / "tools"))
from prep_lineart import prep  # noqa: E402

RAW, OUT = A / "assets" / "raw", A / "assets" / "print"
OUT.mkdir(exist_ok=True)
TROCA = {"c05": "c05b", "c07": "c07b", "c08": "c08b", "c10": "c10b", "i03": "i03b", "i06": "i06b", "i07": "i07b"}

# icone do oceano: a tartaruga recortada da abertura do capitulo
t = Image.open(RAW / "c05b.png").convert("L").crop((50, 215, 810, 770))
d = ImageDraw.Draw(t)
k = 896 / 430
for x0, y0, x1, y1 in ((0, 306, 180, 380), (0, 285, 84, 380), (304, 287, 400, 380)):
    d.rectangle([x0 * k - 50, y0 * k - 215, x1 * k - 50, y1 * k - 215], fill=255)
t.save("/tmp/i05t.png")
# caracol: a segunda antena
s = Image.open(RAW / "c01.png").convert("L")
d = ImageDraw.Draw(s)
d.line([(486, 768), (497, 738)], fill=0, width=6)
d.ellipse([489, 722, 507, 740], fill=255, outline=0, width=5)
s.save("/tmp/c01t.png")
for i in range(1, 11):
    for p in "ci":
        n = f"{p}{i:02d}"
        src = {"c01": "/tmp/c01t.png", "i05": "/tmp/i05t.png"}.get(n) or RAW / f"{TROCA.get(n, n)}.png"
        prep(src, OUT / f"{n}.png", 3, thicken=p == "c")
