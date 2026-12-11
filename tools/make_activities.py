"""Gera as atividades exatas do livro (labirinto, caca-palavras, ligue os pontos) e suas solucoes.

Uso (opcional; os PNGs gerados ja ficam no repositorio):
    python tools/make_activities.py books/B0001-arca-de-noe/production/activities.json

Requer Python 3 e Pillow. Saida: PNG preto e branco a 300 DPI na pasta indicada no JSON.
Resultado deterministico: a mesma semente gera sempre as mesmas atividades.
"""
import json
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DPI = 300
BLACK, WHITE = 0, 255
FONT_DIR = Path(__file__).resolve().parent / "fonts"


def font(size, bold=True):
    name = "Andika-Bold.ttf" if bold else "Andika-Regular.ttf"
    return ImageFont.truetype(str(FONT_DIR / name), size)


def new_canvas(w_in, h_in):
    img = Image.new("L", (int(w_in * DPI), int(h_in * DPI)), WHITE)
    return img, ImageDraw.Draw(img)


def save(img, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, dpi=(DPI, DPI))
    print("gerado:", path)


def draw_ark_icon(d, cx, cy, w, line):
    """Arca simples em contorno: casco, casa com telhado, porta."""
    h = w * 0.55
    hull = [(cx - w / 2, cy), (cx + w / 2, cy), (cx + w * 0.38, cy + h * 0.45), (cx - w * 0.38, cy + h * 0.45)]
    d.polygon(hull, outline=BLACK, width=line)
    hx0, hx1 = cx - w * 0.28, cx + w * 0.28
    d.rectangle([hx0, cy - h * 0.42, hx1, cy], outline=BLACK, width=line)
    d.polygon([(hx0 - w * 0.05, cy - h * 0.42), (cx, cy - h * 0.8), (hx1 + w * 0.05, cy - h * 0.42)], outline=BLACK, width=line)
    d.rectangle([cx - w * 0.07, cy - h * 0.32, cx + w * 0.07, cy], outline=BLACK, width=line)


# ---------------- Labirinto ----------------
def make_maze(cfg, out_dir):
    rnd = random.Random(cfg["seed"])
    cols, rows = cfg["cols"], cfg["rows"]
    w_in, h_in = cfg["width_in"], cfg["height_in"]
    img, d = new_canvas(w_in, h_in)
    W, H = img.size
    top_band = int(0.55 * DPI)
    bottom_band = int(1.2 * DPI)
    cell = min((W - 2 * 40) / cols, (H - top_band - bottom_band) / rows)
    ox = (W - cell * cols) / 2
    oy = top_band
    line = int(cfg.get("wall_px", 16))

    # Labirinto perfeito por backtracking
    walls = {(c, r): {"N": True, "S": True, "E": True, "W": True} for c in range(cols) for r in range(rows)}
    moves = {"N": (0, -1, "S"), "S": (0, 1, "N"), "E": (1, 0, "W"), "W": (-1, 0, "E")}
    stack, seen = [(0, 0)], {(0, 0)}
    parent = {(0, 0): None}
    while stack:
        c, r = stack[-1]
        opts = [(k, c + dx, r + dy, back) for k, (dx, dy, back) in moves.items()
                if 0 <= c + dx < cols and 0 <= r + dy < rows and (c + dx, r + dy) not in seen]
        if not opts:
            stack.pop()
            continue
        k, nc, nr, back = rnd.choice(opts)
        walls[(c, r)][k] = False
        walls[(nc, nr)][back] = False
        seen.add((nc, nr))
        parent[(nc, nr)] = (c, r)
        stack.append((nc, nr))

    start, end = (0, 0), (cols - 1, rows - 1)
    walls[start]["N"] = False
    walls[end]["S"] = False

    def draw_walls(drw):
        for (c, r), wl in walls.items():
            x0, y0 = ox + c * cell, oy + r * cell
            x1, y1 = x0 + cell, y0 + cell
            if wl["N"]:
                drw.line([(x0, y0), (x1, y0)], fill=BLACK, width=line)
            if wl["S"]:
                drw.line([(x0, y1), (x1, y1)], fill=BLACK, width=line)
            if wl["W"]:
                drw.line([(x0, y0), (x0, y1)], fill=BLACK, width=line)
            if wl["E"]:
                drw.line([(x1, y0), (x1, y1)], fill=BLACK, width=line)
        # cantos arredondados nas juncoes
        for c in range(cols + 1):
            for r in range(rows + 1):
                x, y = ox + c * cell, oy + r * cell
                drw.ellipse([x - line / 2, y - line / 2, x + line / 2, y + line / 2], fill=BLACK)

    draw_walls(d)
    f = font(int(0.32 * DPI))
    d.text((ox + cell / 2, oy - 0.08 * DPI), cfg["start_label"], font=f, fill=BLACK, anchor="ms")
    draw_ark_icon(d, ox + cell * (cols - 0.5), oy + rows * cell + 0.5 * DPI, cell * 2.0, line)
    save(img, out_dir / cfg["file"])

    # Solucao: caminho de start ate end
    path, node = [], end
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    sol = img.copy()
    sd = ImageDraw.Draw(sol)
    pts = [(ox + (c + 0.5) * cell, oy + (r + 0.5) * cell) for c, r in path]
    pts = [(pts[0][0], oy - 0.02 * DPI)] + pts + [(pts[-1][0], oy + rows * cell + 0.1 * DPI)]
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        steps = max(1, int(max(abs(x1 - x0), abs(y1 - y0)) / (line * 1.6)))
        for s in range(steps):
            x = x0 + (x1 - x0) * s / steps
            y = y0 + (y1 - y0) * s / steps
            sd.ellipse([x - line * 0.45, y - line * 0.45, x + line * 0.45, y + line * 0.45], fill=BLACK)
    save(sol, out_dir / cfg["solution_file"])


# ---------------- Caca-palavras ----------------
def make_wordsearch(cfg, out_dir):
    rnd = random.Random(cfg["seed"])
    n = cfg["size"]
    words = [w.upper() for w in cfg["words"]]
    for attempt in range(2000):
        grid = [[None] * n for _ in range(n)]
        placed = {}
        ok = True
        for w in sorted(words, key=len, reverse=True):
            spots = []
            for horiz in (True, False):
                for r in range(n):
                    for c in range(n):
                        cells = [(r, c + i) if horiz else (r + i, c) for i in range(len(w))]
                        if all(rr < n and cc < n for rr, cc in cells) and all(grid[rr][cc] in (None, w[i]) for i, (rr, cc) in enumerate(cells)):
                            spots.append(cells)
            if not spots:
                ok = False
                break
            cells = rnd.choice(spots)
            for i, (rr, cc) in enumerate(cells):
                grid[rr][cc] = w[i]
            placed[w] = cells
        if ok:
            break
    else:
        raise RuntimeError("Nao foi possivel montar o caca-palavras")
    alphabet = cfg.get("filler", "ABCDEFGHIJLMNOPRSTUVZ")
    for r in range(n):
        for c in range(n):
            if grid[r][c] is None:
                grid[r][c] = rnd.choice(alphabet)

    def render(solution):
        img, d = new_canvas(cfg["width_in"], cfg["height_in"])
        W, H = img.size
        list_h = int(2.1 * DPI)
        cell = min(W - 60, H - list_h - 40) / n
        ox, oy = (W - cell * n) / 2, 20
        line = 8
        d.rounded_rectangle([ox - 20, oy - 10, ox + cell * n + 20, oy + cell * n + 10], radius=40, outline=BLACK, width=line)
        f = font(int(cell * 0.55))
        for r in range(n):
            for c in range(n):
                d.text((ox + (c + 0.5) * cell, oy + (r + 0.5) * cell), grid[r][c], font=f, fill=BLACK, anchor="mm")
        if solution:
            for w, cells in placed.items():
                (r0, c0), (r1, c1) = cells[0], cells[-1]
                pad = cell * 0.42
                d.rounded_rectangle([ox + c0 * cell + cell / 2 - pad, oy + r0 * cell + cell / 2 - pad,
                                     ox + c1 * cell + cell / 2 + pad, oy + r1 * cell + cell / 2 + pad],
                                    radius=pad, outline=BLACK, width=10)
        # lista de palavras com caixinha para marcar
        fl = font(int(0.3 * DPI))
        per_row = 3
        y0 = oy + cell * n + 0.45 * DPI
        col_w = W / per_row
        for i, w in enumerate(cfg["display_words"]):
            x = (i % per_row) * col_w + 0.15 * DPI
            y = y0 + (i // per_row) * 0.55 * DPI
            d.rectangle([x, y - 0.13 * DPI, x + 0.26 * DPI, y + 0.13 * DPI], outline=BLACK, width=7)
            d.text((x + 0.38 * DPI, y), w, font=fl, fill=BLACK, anchor="lm")
        return img

    save(render(False), out_dir / cfg["file"])
    save(render(True), out_dir / cfg["solution_file"])


# ---------------- Ligue os pontos ----------------
def make_dots(cfg, out_dir):
    img, d = new_canvas(cfg["width_in"], cfg["height_in"])
    W, H = img.size
    margin = 0.35 * DPI
    pts = [(margin + x * (W - 2 * margin), margin + y * (H - 2 * margin) * 0.82) for x, y in cfg["points"]]
    f = font(int(0.2 * DPI), bold=False)
    rdot = 0.05 * DPI
    for i, (x, y) in enumerate(pts, start=1):
        d.ellipse([x - rdot, y - rdot, x + rdot, y + rdot], fill=BLACK)
        dx, dy = cfg.get("label_offsets", {}).get(str(i), [0.0, -0.16])
        d.text((x + dx * DPI, y + dy * DPI), str(i), font=f, fill=BLACK, anchor="mm")
    # ondas ja desenhadas na base (contorno fechado simples)
    base = H - 0.9 * DPI
    for k in range(6):
        cx = W * (k + 0.5) / 6
        d.arc([cx - W / 12, base - 0.25 * DPI, cx + W / 12, base + 0.25 * DPI], 180, 360, fill=BLACK, width=14)
    save(img, out_dir / cfg["file"])
    sol = img.copy()
    sd = ImageDraw.Draw(sol)
    sd.line(pts + [pts[0]] if cfg.get("closed", True) else pts, fill=BLACK, width=12, joint="curve")
    save(sol, out_dir / cfg["solution_file"])


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    cfg_path = Path(sys.argv[1]).resolve()
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    out_dir = (cfg_path.parent / cfg["output_dir"]).resolve()
    make_maze(cfg["maze"], out_dir)
    make_wordsearch(cfg["wordsearch"], out_dir)
    make_dots(cfg["dots"], out_dir)


if __name__ == "__main__":
    main()
