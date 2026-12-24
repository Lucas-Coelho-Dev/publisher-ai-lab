"""Pipeline automatico: um book.json (texto em varios idiomas + pedidos de ilustracao) vira livros prontos para imprimir.

Uso (sempre a partir da raiz do repositorio):
    python3 tools/pipeline.py check     books/<id>/book.json
    python3 tools/pipeline.py generate  books/<id>/book.json [--only p01,p02] [--mock]
    python3 tools/pipeline.py manifest  books/<id>/book.json
    python3 tools/pipeline.py import    books/<id>/book.json <resultados.json>
    python3 tools/pipeline.py build     books/<id>/book.json [--lang en,pt] [--platform kdp,lulu]
    python3 tools/pipeline.py all       books/<id>/book.json        (generate + build)

generate  usa a API REST da Picsart com a chave em PICSART_API_KEY (variavel de ambiente/segredo, nunca no repo).
          --mock desenha ilustracoes de teste localmente, sem rede e sem gastar creditos.
manifest  gera os manifestos da CLI oficial (gen-ai) e o script gerar.ps1 para o operador rodar com o login dele.
import    baixa as imagens a partir do resultados.json (CLI ou API); as URLs ficam em gcdn.picsart.com.
build     prepara a line art, monta o miolo de cada idioma, as capas de cada plataforma, os textos de cadastro
          e o RELATORIO.md em production/final/, mais um .zip com tudo.

Saidas em books/<id>/production/final/ (fora do Git). Specs de cada plataforma em config/platforms.json.
"""
import argparse
import copy
import io
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))
from build_interior import Book  # noqa: E402
from prep_lineart import prep  # noqa: E402

API_URL = "https://api.picsart.com/workflows/v1/models/execute"
FONT_BOLD = TOOLS / "fonts" / "Andika-Bold.ttf"
FONT_REG = TOOLS / "fonts" / "Andika-Regular.ttf"
DPI = 300
LANG_NAMES = {"en": "English", "pt": "Portugues", "es": "Espanol", "fr": "Francais", "de": "Deutsch", "it": "Italiano"}


# ---------------------------------------------------------------- leitura e idiomas
def load(path):
    path = Path(path).resolve()
    cfg = json.loads(path.read_text(encoding="utf-8"))
    cfg["_base"] = path.parent
    cfg["_path"] = path
    return cfg


def platforms_cfg():
    return json.loads((ROOT / "config" / "platforms.json").read_text(encoding="utf-8"))


def is_i18n(v, langs):
    return isinstance(v, dict) and v and set(v) <= set(langs) | {"_note"}


def localize(v, lang, langs):
    """Troca todo dicionario {en:..., pt:..., es:...} pelo texto do idioma pedido."""
    if is_i18n(v, langs):
        return v[lang]
    if isinstance(v, dict):
        return {k: localize(x, lang, langs) for k, x in v.items()}
    if isinstance(v, list):
        return [localize(x, lang, langs) for x in v]
    return v


def missing_langs(v, langs, where="$"):
    out = []
    if is_i18n(v, langs):
        out += [f"{where}: falta '{l}'" for l in langs if not str(v.get(l, "")).strip()]
    elif isinstance(v, dict):
        for k, x in v.items():
            if not k.startswith("_"):
                out += missing_langs(x, langs, f"{where}.{k}")
    elif isinstance(v, list):
        for i, x in enumerate(v):
            out += missing_langs(x, langs, f"{where}[{i}]")
    return out


def dirs(cfg):
    base = cfg["_base"]
    p = cfg.get("paths", {})
    raw, prt = base / p.get("raw", "assets/raw"), base / p.get("print", "assets/print")
    final = base / "production" / "final"
    return raw, prt, final


# ---------------------------------------------------------------- check
def cmd_check(cfg, quiet=False):
    langs = cfg["languages"]
    errors, warns = [], []
    for key in ("id", "languages", "title", "subtitle", "pages", "illustrations", "cover", "listing"):
        if key not in cfg:
            errors.append(f"campo obrigatorio ausente: {key}")
    if errors:
        return report_check(errors, warns, quiet)
    errors += missing_langs({k: v for k, v in cfg.items() if not k.startswith("_")}, langs)
    for lang in langs:
        if lang not in cfg["listing"]:
            errors.append(f"listing sem o idioma {lang}")
        else:
            kw = cfg["listing"][lang].get("keywords", [])
            if len(kw) > 7:
                errors.append(f"listing.{lang}: {len(kw)} palavras-chave (maximo 7 no KDP)")
            if not cfg["listing"][lang].get("description"):
                errors.append(f"listing.{lang}: falta description")
    ill_ids = {i["id"] for i in cfg["illustrations"]}
    for need in (cfg["cover"]["front"], cfg["cover"]["back"]):
        if need not in ill_ids:
            errors.append(f"capa usa a ilustracao '{need}', que nao esta em illustrations")
    refs = set()
    for p in cfg["pages"]:
        for k in ("image",):
            if k in p:
                refs.add(p[k])
        for r in p.get("rows", []):
            refs.add(r["image"])
        refs.update(p.get("images", []))
    for r in refs:
        spec = cfg.get("images", {}).get(r)
        src = (spec or {}).get("from", r.lower())
        if src not in ill_ids:
            errors.append(f"pagina usa a imagem '{r}' sem ilustracao correspondente")
    n = len(cfg["pages"])
    plats = platforms_cfg()["platforms"]
    for name in cfg.get("platforms", ["kdp"]):
        spec = plats[name]
        if n < spec["min_pages"]:
            warns.append(f"{name}: {n} paginas < minimo {spec['min_pages']}; a edicao {name} sera completada com paginas de desenho")
    if n % 2:
        errors.append(f"numero de paginas impar ({n})")
    if not cfg.get("author"):
        warns.append("autor em branco: o operador preenche no cadastro")
    return report_check(errors, warns, quiet)


def report_check(errors, warns, quiet):
    if not quiet or errors:
        for w in warns:
            print("AVISO:", w)
        for e in errors:
            print("ERRO:", e)
        print("check:", "OK" if not errors else f"{len(errors)} erro(s)")
    return not errors


# ---------------------------------------------------------------- pedidos de ilustracao
def job_prompt(cfg, ill):
    head = cfg.get("prompt_header", "")
    kind = ill.get("kind", "interior")
    if ill.get("refs"):  # refacao com referencias proprias: sem a lista de personagens, que faz o modelo repetir a capa
        rules = "interior_rules_refs" if kind == "interior" else "cover_rules"
        parts = [head, cfg.get(rules, ""), ("THIS PAGE: " if kind == "interior" else "") + ill["prompt"], cfg.get("style", "") if kind == "interior" else ""]
    elif kind == "interior":
        parts = [head, cfg.get("interior_rules", ""), "THIS PAGE: " + ill["prompt"], cfg.get("style", ""), cfg.get("characters", "")]
    else:
        parts = [head, cfg.get("cover_rules", ""), ill["prompt"], cfg.get("characters", "")]
    return "\n\n".join(x.strip() for x in parts if x and x.strip())


def jobs(cfg):
    """Tres fases: 1) arte da frente (referencia de personagens); 2) paginas e verso usando a frente; 3) ampliacao."""
    front = cfg["cover"]["front"]
    d = cfg.get("generation", {})
    model, ratio = d.get("model", "gpt-image-2"), d.get("aspectRatio", "3:4")
    phase1, phase2, phase3 = [], [], []
    for ill in cfg["illustrations"]:
        j = {"id": ill["id"], "model": ill.get("model", model), "prompt": job_prompt(cfg, ill), "aspectRatio": ill.get("aspectRatio", ratio)}
        if ill["id"] == front:
            phase1.append(j)
        else:
            j["ref_front"] = ill.get("ref_front", True)
            phase2.append(j)
        if ill.get("kind") == "cover" and d.get("upscale") != "local":
            phase3.append({"id": ill["id"] + "-up", "model": d.get("upscale_model", "topaz-upscale-image"), "source": ill["id"]})
    return phase1, phase2, phase3


def api_call(key, model, params, tries=4):
    body = json.dumps({"params": {"model": model, "params": params}}).encode()
    for attempt in range(tries):
        req = urllib.request.Request(API_URL, data=body, method="POST", headers={
            "Authorization": f"Bearer {key}", "Content-Type": "application/json", "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                resp = json.load(r)
            res = (resp.get("response") or {}).get("result") or {}
            url = res.get("url") or ((res.get("items") or [{}])[0]).get("url")
            if not url:
                raise RuntimeError("resposta sem URL: " + json.dumps(resp)[:400])
            return url
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:400]
            if e.code in (429, 500, 502, 503, 504) and attempt < tries - 1:
                time.sleep(10 * (attempt + 1))
                continue
            raise RuntimeError(f"HTTP {e.code}: {msg}")
        except urllib.error.URLError as e:
            if "403" in str(e) or "Forbidden" in str(e):
                raise RuntimeError("api.picsart.com bloqueado pela rede deste ambiente (liberar o host nas configuracoes)")
            if attempt < tries - 1:
                time.sleep(10 * (attempt + 1))
                continue
            raise


def download(url, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=300) as r:
        data = r.read()
    Image.open(io.BytesIO(data)).verify()
    dst.write_bytes(data)


def mock_image(cfg, ill_id, dst):
    """Ilustracao falsa (line art simples ou capa colorida) para testar o pipeline sem rede."""
    ill = next(i for i in cfg["illustrations"] if i["id"] == ill_id.removesuffix("-up"))
    w, h = (1024, 1360)
    color = ill.get("kind") == "cover"
    img = Image.new("RGB", (w, h), (135, 200, 240) if color else "white")
    d = ImageDraw.Draw(img)
    if color:
        d.rectangle((0, h * 0.62, w, h), fill=(120, 190, 90))
        d.ellipse((w * 0.3, h * 0.45, w * 0.7, h * 0.75), fill=(250, 250, 250), outline="black", width=6)
    else:
        top = int(h * 0.2)
        d.ellipse((w * 0.2, top + 80, w * 0.8, h - 120), outline="black", width=10)
        d.line((60, h - 100, w - 60, h - 100), fill="black", width=10)
        d.rectangle((w * 0.4, top + 300, w * 0.6, top + 420), outline="black", width=8)
    d.text((40, h - 60), f"MOCK {ill_id}", fill="black", font=ImageFont.truetype(str(FONT_BOLD), 32))
    if ill_id.endswith("-up"):
        img = img.resize((w * 2, h * 2), Image.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst)


def cmd_generate(cfg, only=None, mock=False):
    raw, _, _ = dirs(cfg)
    res_path = cfg["_base"] / "picsart" / "resultados.json"
    results = {j["id"]: j for j in json.loads(res_path.read_text())["jobs"]} if res_path.exists() else {}
    key = os.environ.get("PICSART_API_KEY", "").strip()
    if not mock and not key:
        print("PICSART_API_KEY nao configurada. Opcoes: (1) configurar a chave como segredo do ambiente e liberar "
              "api.picsart.com na rede; (2) rodar 'pipeline.py manifest' e o operador roda picsart/gerar.ps1 no PC.")
        return False
    p1, p2, p3 = jobs(cfg)
    wanted = lambda j: (not only or j["id"] in only or j.get("source") in only) and not (raw / f"{j['id']}.png").exists()

    def run(j):
        try:
            if mock:
                mock_image(cfg, j["id"], raw / f"{j['id']}.png")
                url = "mock://" + j["id"]
            else:
                if "source" in j:
                    params = {"imageUrls": [results[j["source"]]["url"]]}
                else:
                    params = {k: j[k] for k in ("prompt", "aspectRatio")}
                    own = next(i for i in cfg["illustrations"] if i["id"] == j["id"]).get("refs")
                    refs = own or ([cfg["cover"]["front"]] if j.get("ref_front") else [])
                    if refs:
                        params["imageUrls"] = [results[r]["url"] for r in refs]
                url = api_call(key, j["model"], params)
                download(url, raw / f"{j['id']}.png")
            results[j["id"]] = {"id": j["id"], "model": j["model"], "status": "completed", "url": url}
            print("ok", j["id"])
        except Exception as e:  # registra e segue; 'generate' de novo refaz so as que falharam
            results[j["id"]] = {"id": j["id"], "model": j["model"], "status": "failed", "error": str(e)}
            print("FALHOU", j["id"], e)

    for phase in (p1, p2, p3):
        todo = [j for j in phase if wanted(j)]
        if any(j.get("ref_front") for j in todo) and not mock and cfg["cover"]["front"] not in results:
            print("Sem a URL da arte da frente; gere-a primeiro (ela serve de referencia para as paginas).")
            break
        with ThreadPoolExecutor(4) as ex:
            list(ex.map(run, todo))
    res_path.parent.mkdir(parents=True, exist_ok=True)
    res_path.write_text(json.dumps({"jobs": list(results.values())}, indent=2), encoding="utf-8")
    failed = [r["id"] for r in results.values() if r["status"] != "completed"]
    print("Falharam:", failed or "nenhuma")
    return not failed


def cmd_manifest_redo(cfg, only):
    """manifest --only: um manifesto so com as imagens a refazer; usa como referencia as ja geradas em saida/."""
    out = cfg["_base"] / "picsart"
    p1, p2, _ = jobs(cfg)
    front = cfg["cover"]["front"]
    ills = {i["id"]: i for i in cfg["illustrations"]}
    where = lambda r: f"saida/{'1-capa' if r == front else '2-paginas'}/{r}.png"
    todo = []
    for j in p1 + p2:
        if j["id"] in only:
            refs = ills[j["id"]].get("refs") or ([front] if j.get("ref_front") else [])
            todo.append({**{k: j[k] for k in ("id", "model", "prompt", "aspectRatio")}, **({"imageUrls": [where(r) for r in refs]} if refs else {})})
    unknown = set(only) - {j["id"] for j in todo}
    if unknown:
        print("Ilustracao desconhecida:", ", ".join(sorted(unknown)))
        return False
    (out / "manifest-refazer.json").write_text(json.dumps({"jobs": todo}, indent=2, ensure_ascii=False), encoding="utf-8")
    shutil.copy(TOOLS / "picsart" / "refazer.ps1", out / "refazer.ps1")
    print(f"{out / 'manifest-refazer.json'}: {len(todo)} imagens. O operador roda refazer.ps1.")
    return True


def cmd_manifest(cfg):
    out = cfg["_base"] / "picsart"
    out.mkdir(parents=True, exist_ok=True)
    p1, p2, p3 = jobs(cfg)
    front = cfg["cover"]["front"]
    m1 = {"jobs": [{k: j[k] for k in ("id", "model", "prompt", "aspectRatio")} for j in p1]}
    m2 = {"jobs": []}
    for j in p2:
        x = {k: j[k] for k in ("id", "model", "prompt", "aspectRatio")}
        if j.get("ref_front"):
            x["imageUrls"] = [f"saida/1-capa/{front}.png"]
        m2["jobs"].append(x)
    m3 = {"jobs": [{"id": j["id"], "model": j["model"],
                    "imageUrls": [f"saida/{'1-capa' if j['source'] == front else '2-paginas'}/{j['source']}.png"]} for j in p3]}
    for name, m in (("manifest-1-capa.json", m1), ("manifest-2-paginas.json", m2), ("manifest-3-ampliar.json", m3)):
        if m["jobs"]:
            (out / name).write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")
        else:
            (out / name).unlink(missing_ok=True)
    shutil.copy(TOOLS / "picsart" / "gerar.ps1", out / "gerar.ps1")
    print(f"Manifestos em {out}: {len(m1['jobs']) + len(m2['jobs'])} imagens + {len(m3['jobs'])} ampliacoes. "
          "O operador roda gerar.ps1 e devolve saida/resultados.json.")
    return True


def cmd_import(cfg, results_file):
    raw, _, _ = dirs(cfg)
    data = json.loads(Path(results_file).read_text(encoding="utf-8-sig"))
    items = data["jobs"] if isinstance(data, dict) else data
    ok, bad = 0, []
    for j in items:
        if j.get("status") != "completed" or not j.get("url"):
            bad.append(j.get("id"))
            continue
        dst = raw / f"{j['id']}.png"
        if not dst.exists():
            download(j["url"], dst)
        ok += 1
    dst = cfg["_base"] / "picsart" / "resultados.json"
    dst.parent.mkdir(parents=True, exist_ok=True)
    merged = {j["id"]: j for j in json.loads(dst.read_text(encoding="utf-8-sig"))["jobs"]} if dst.exists() else {}
    merged.update({j["id"]: j for j in items})
    dst.write_text(json.dumps({"jobs": list(merged.values())}, indent=2), encoding="utf-8")
    print(f"Importadas: {ok}. Sem resultado: {bad or 'nenhuma'}")
    return not bad


# ---------------------------------------------------------------- miolo
def prepare_art(cfg):
    raw, prt, _ = dirs(cfg)
    prt.mkdir(parents=True, exist_ok=True)
    thr = cfg.get("generation", {}).get("threshold", 170)
    for ill in cfg["illustrations"]:
        if ill.get("kind", "interior") != "interior":
            continue
        src, dst = raw / f"{ill['id']}.png", prt / f"{ill['id']}.png"
        if src.exists() and (not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime):
            prep(src, dst, 3, thr, thicken=cfg.get("generation", {}).get("thicken", False))


def layout_for(cfg, lang, min_pages):
    _, prt, final = dirs(cfg)
    langs = cfg["languages"]
    pages = localize(copy.deepcopy(cfg["pages"]), lang, langs)
    filler = localize(cfg.get("filler_page", {"type": "draw", "heading": "Draw!"}), lang, langs)
    added = 0
    while len(pages) < min_pages:
        pages.insert(len(pages) - 1, dict(filler))
        added += 1
    images = {}
    ill_ids = [i["id"] for i in cfg["illustrations"]]
    for i in ill_ids:
        images[i.upper()] = {"file": str((prt / f"{i}.png").relative_to(cfg["_base"]))}
    for k, v in cfg.get("images", {}).items():
        images[k] = {"file": str((prt / f"{v['from']}.png").relative_to(cfg["_base"])), **{o: v[o] for o in ("crop", "erase") if o in v}}
    return {
        "title": localize(cfg["title"], lang, langs), "author": cfg.get("author", ""),
        "trim_in": cfg.get("trim_in", [8.5, 11]), "safety_margin_in": cfg.get("safety_margin_in", 0.5),
        "min_dpi": cfg.get("min_dpi", 300), "images": images, "pages": pages,
    }, added


def build_interior(cfg, lang, min_pages, out):
    layout, added = layout_for(cfg, lang, min_pages)
    book = Book(layout, cfg["_base"])
    import contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        book.build(out)
    return {"pages": len(layout["pages"]), "added": added, "missing": book.missing, "low_res": book.low_res}


# ---------------------------------------------------------------- capa
def fill(img, w, h):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def fit_font(draw, text, max_w, start, path=FONT_BOLD, min_size=40):
    size = start
    while size > min_size:
        f = ImageFont.truetype(str(path), size)
        if max(draw.textlength(ln, font=f) for ln in text.split("\n")) <= max_w:
            return f
        size -= 4
    return ImageFont.truetype(str(path), min_size)


def wrap_px(draw, text, font, max_w):
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            t = (line + " " + word).strip()
            if draw.textlength(t, font=font) <= max_w:
                line = t
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def title_panel(front, title, subtitle, band, colors):
    """Cobre a faixa de cima da arte (onde fica o titulo) com um degrade do ceu e escreve o titulo no idioma."""
    W, H = front.size
    bh = int(H * band)
    top_c = front.crop((0, 0, W, max(4, H // 50))).resize((1, 1), Image.LANCZOS).getpixel((0, 0))
    bot_c = front.crop((0, bh, W, bh + max(4, H // 50))).resize((1, 1), Image.LANCZOS).getpixel((0, 0))
    grad = Image.new("RGB", (1, bh))
    for y in range(bh):
        t = y / max(1, bh - 1)
        grad.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(top_c, bot_c)))
    grad = grad.resize((W, bh))
    mask = Image.new("L", (W, bh), 255)
    feather = max(6, bh // 30)
    md = ImageDraw.Draw(mask)
    for i in range(feather):
        md.line((0, bh - 1 - i, W, bh - 1 - i), fill=round(255 * i / feather))
    front.paste(grad, (0, 0), mask)
    draw_title(front, title, subtitle, colors, top=int(H * 0.045), max_h=int(bh * 0.88))


def draw_title(img, title, subtitle, colors, top, max_h):
    """Titulo em ate 2 linhas (o maior tamanho que cabe) e subtitulo numa faixa arredondada logo abaixo."""
    W, _ = img.size
    d = ImageDraw.Draw(img)
    max_w = W - 2 * int(W * 0.07)
    sub_w = int(W * 0.78)
    size = int(W * 0.12)
    while True:
        tf = ImageFont.truetype(str(FONT_BOLD), size)
        lines = wrap_px(d, title, tf, max_w)
        sf = ImageFont.truetype(str(FONT_BOLD), max(24, int(size * 0.36)))
        sl = wrap_px(d, subtitle, sf, sub_w - int(sf.size * 1.2)) if subtitle else []
        asc, desc = tf.getmetrics()
        step = asc + desc
        total = step * len(lines) + (int(sf.size * 1.2) * len(sl) + int(sf.size * 1.1) if sl else 0)
        fits = len(lines) <= 2 and max(d.textlength(l, font=tf) for l in lines) <= max_w and total <= max_h
        if fits or size <= 48:
            break
        size -= 4
    y = top
    stroke = max(4, tf.size // 9)
    for ln in lines:
        d.text((W / 2, y), ln, font=tf, fill=colors.get("title", (20, 40, 100)), anchor="ma",
               stroke_width=stroke, stroke_fill=colors.get("title_stroke", "white"))
        y += step
    if sl:
        lh = int(sf.size * 1.2)
        box_h = lh * len(sl) + int(sf.size * 0.7)
        y += stroke
        d.rounded_rectangle(((W - sub_w) / 2, y, (W + sub_w) / 2, y + box_h), radius=int(sf.size * 0.6),
                            fill=colors.get("ribbon", (255, 214, 70)))
        yy = y + int(sf.size * 0.35)
        for ln in sl:
            d.text((W / 2, yy), ln, font=sf, fill=colors.get("ribbon_text", (20, 40, 100)), anchor="ma")
            yy += lh


def draw_title_fit(img, title, subtitle, colors, widths, top):
    """Cada linha do titulo ocupa a fracao da largura pedida em `widths` (a ultima fracao e a do subtitulo na faixa).

    Devolve (texto, tamanho, x central, linha de base, cor) de cada linha, para repetir como texto real no PDF."""
    live = []
    W, _ = img.size
    d = ImageDraw.Draw(img)
    y = top
    for ln, frac in zip(title.split("\n"), widths):
        f = fit_font(d, ln, W * frac, int(W * 0.2))
        box = d.textbbox((W / 2, 0), ln, font=f, anchor="ma")
        st = max(6, f.size // 11)
        d.text((W / 2, y - box[1] + st), ln, font=f, fill=colors.get("title", "white"), anchor="ma", stroke_width=st, stroke_fill=colors.get("title_stroke", "white"))
        live.append((ln, f.size, W / 2, y - box[1] + st + f.getmetrics()[0], colors.get("title", (255, 255, 255))))
        y += box[3] - box[1] + 2 * st + int(W * 0.012)
    f = fit_font(d, subtitle, W * widths[-1], int(W * 0.06))
    h = int(f.size * 1.7)
    w = d.textlength(subtitle, font=f) + f.size * 1.6
    y += int(W * 0.008)
    d.rounded_rectangle(((W - w) / 2, y, (W + w) / 2, y + h), radius=h // 2, fill=colors.get("ribbon", (255, 214, 70)))
    base = y + h / 2 + (f.getmetrics()[0] - f.getmetrics()[1]) / 2
    d.text((W / 2, base), subtitle, font=f, fill=colors.get("ribbon_text", (20, 40, 100)), anchor="ms")
    live.append((subtitle, f.size, W / 2, base, colors.get("ribbon_text", (20, 40, 100))))
    return live


def back_text(img, text, colors, safe_px, left=0):
    if not text:
        return
    W, H = img.size
    x0 = max(safe_px, int(W * left))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(str(FONT_BOLD), int(W * 0.036))
    box_w = W - safe_px - x0
    lines = wrap_px(d, text, f, box_w - int(W * 0.08))
    lh = int(f.size * 1.3)
    top = safe_px + int(H * 0.02)
    d.rounded_rectangle((x0, top, x0 + box_w, top + lh * len(lines) + int(f.size * 1.2)), radius=int(f.size), fill="white")
    y = top + int(f.size * 0.6)
    for ln in lines:
        d.text((x0 + box_w / 2, y), ln, font=f, fill=colors.get("back_text", colors.get("title", (20, 40, 100))), anchor="ma")
        y += lh


def art(cfg, ill_id):
    raw, _, _ = dirs(cfg)
    for name in (f"{ill_id}-up.png", f"{ill_id}.png"):
        if (raw / name).exists():
            return Image.open(raw / name).convert("RGB"), name.endswith("-up.png")
    return None, False


def build_cover(cfg, lang, pages, plat_name, spec, out):
    langs = cfg["languages"]
    cov = cfg["cover"]
    trim_w, trim_h = cfg.get("trim_in", [8.5, 11])
    bleed = platforms_cfg()["common"]["cover_bleed_in"]
    spine = pages * spec["spine_in_per_page"] + spec.get("spine_add_in", 0)
    W, H = round((2 * bleed + 2 * trim_w + spine) * DPI), round((trim_h + 2 * bleed) * DPI)
    panel = round((bleed + trim_w) * DPI)
    sp = W - 2 * panel
    issues = []
    f_img, f_up = art(cfg, cov["front"])
    b_img, b_up = art(cfg, cov["back"])
    if f_img is None or b_img is None:
        return {"missing": True}
    for name, im, up in (("frente", f_img, f_up), ("verso", b_img, b_up)):
        eff = min(im.width / (panel / DPI), im.height / (H / DPI))
        if eff < DPI * 0.95 and not up:
            issues.append(f"capa: arte da {name} com {eff:.0f} DPI (precisa da ampliacao Topaz, fase 3)")
    colors = {k: tuple(v) if isinstance(v, list) else v for k, v in cov.get("colors", {}).items()}
    front = fill(f_img, panel, H)
    live = []
    title, subtitle = localize(cfg["title"], lang, langs), localize(cfg["subtitle"], lang, langs)
    cover_title = localize(cov["title_lines"], lang, langs) if cov.get("title_lines") else title
    if lang in cov.get("title_in_art", []):
        pass
    elif cov.get("title_band"):
        title_panel(front, cover_title, subtitle, cov["title_band"], colors)
    elif cov.get("title_fit"):
        live = draw_title_fit(front, cover_title, subtitle, colors, cov["title_fit"], top=round((bleed + 0.4) * DPI))
    else:
        draw_title(front, cover_title, subtitle, colors, top=round((bleed + 0.45) * DPI), max_h=int(H * cov.get("title_max_h", 0.3)))
    back = fill(b_img, panel, H)
    back_text(back, localize(cov.get("back_text", ""), lang, langs), colors, round((bleed + 0.5) * DPI), cov.get("back_box_left", 0))
    bw, bh = spec["barcode_box_in"]
    bx1 = panel - round((0.25 + 0.125 + 0.25) * DPI)
    by1 = H - round((0.25 + 0.125 + 0.25) * DPI)
    if not cov.get("barcode_in_art"):
        ImageDraw.Draw(back).rectangle((bx1 - round(bw * DPI), by1 - round(bh * DPI), bx1, by1), fill="white")
    sheet = Image.new("RGB", (W, H), "white")
    sheet.paste(back, (0, 0))
    sheet.paste(front, (panel + sp, 0))
    if sp > 0:
        edge = Image.blend(back.crop((panel - 4, 0, panel, H)).resize((sp, H)), front.crop((0, 0, 4, H)).resize((sp, H)), 0.5)
        sheet.paste(edge.filter(ImageFilter.GaussianBlur(2)), (panel, 0))
    if pages >= spec["spine_text_min_pages"]:
        st = Image.new("RGB", (H, sp), colors.get("spine", (20, 40, 100)))
        sd = ImageDraw.Draw(st)
        sf = fit_font(sd, title, H * 0.8, int(sp * 0.55), min_size=12)
        sd.text((H / 2, sp / 2), title, font=sf, fill="white", anchor="mm")
        sheet.paste(st.rotate(-90, expand=True), (panel, 0))
    mode = "CMYK" if spec["cover_color"] == "CMYK" else "RGB"
    from reportlab.lib.utils import ImageReader
    from reportlab.pdfgen import canvas
    out.parent.mkdir(parents=True, exist_ok=True)
    pw, ph = (2 * bleed + 2 * trim_w + spine) * 72, (trim_h + 2 * bleed) * 72  # medida exata, sem arredondar para pixel
    c = canvas.Canvas(str(out), pagesize=(pw, ph), initialFontName="Andika")
    c.setTitle(f"{title} - capa {plat_name}")
    buf = io.BytesIO()
    sheet.convert(mode).save(buf, "JPEG", quality=94, dpi=(DPI, DPI))
    buf.seek(0)
    c.drawImage(ImageReader(buf), 0, 0, pw, ph)
    k = 72 / DPI  # titulo como texto real: nitido na impressao e legivel pela verificacao automatica do KDP
    for text, size, x, base, color in live:
        c.setFillColorRGB(*(v / 255 for v in color))
        c.setFont("Andika-Bold", size * k)
        c.drawCentredString((panel + sp + x) * k, ph - base * k, text)
    c.save()
    prev = sheet.resize((W // 5, H // 5))
    pd = ImageDraw.Draw(prev)
    for x in (round(bleed * DPI) // 5, panel // 5, (panel + sp) // 5, (W - round(bleed * DPI)) // 5):
        pd.line((x, 0, x, H // 5), fill=(255, 0, 0), width=1)
    prev.save(out.with_suffix(".preview.png"))
    return {"size_in": (W / DPI, H / DPI), "spine_in": spine, "color": mode, "issues": issues}


# ---------------------------------------------------------------- textos de cadastro
def listing_md(cfg, lang, rows):
    L = cfg["listing"][lang]
    langs = cfg["languages"]
    t = [f"# {localize(cfg['title'], lang, langs)} ({LANG_NAMES.get(lang, lang)})", ""]
    t += [f"- **Titulo:** {L.get('title') or localize(cfg['title'], lang, langs)}",
          f"- **Subtitulo:** {L.get('subtitle') or localize(cfg['subtitle'], lang, langs)}",
          f"- **Autor:** {cfg.get('author') or '(o operador preenche)'}",
          f"- **Idioma:** {LANG_NAMES.get(lang, lang)}",
          f"- **Marketplaces sugeridos:** {', '.join(L.get('marketplaces', []))}",
          f"- **Categorias sugeridas:** {'; '.join(L.get('categories', []))}",
          f"- **Faixa etaria:** {cfg.get('age_range', '')}",
          "- **Conteudo de IA (KDP):** texto e imagens gerados por IA (ver ai-content-log.csv)", "",
          "## Palavras-chave (7)", ""] + [f"{i}. {k}" for i, k in enumerate(L["keywords"], 1)]
    t += ["", "## Descricao", "", L["description"], "", "## Arquivos", ""]
    for r in rows:
        t.append(f"- {r}")
    if L.get("notes"):
        t += ["", "## Observacoes", "", L["notes"]]
    return "\n".join(t) + "\n"


def cmd_build(cfg, langs=None, plats=None, ship=True):
    if not cmd_check(cfg, quiet=True):
        return False
    prepare_art(cfg)
    _, _, final = dirs(cfg)
    pc = platforms_cfg()["platforms"]
    langs = langs or cfg["languages"]
    plats = plats or cfg.get("platforms", ["kdp"])
    bid = cfg["id"].split("-")[0]
    report = [f"# Relatorio de producao - {cfg['id']}", "", f"Gerado por tools/pipeline.py em {time.strftime('%Y-%m-%d %H:%M')} UTC.", ""]
    all_ok = True
    files = []
    for lang in langs:
        ldir = final / lang
        rows = []
        report += [f"## {LANG_NAMES.get(lang, lang)} ({lang})", "", "| Plataforma | Miolo | Paginas | Capa | Lombada | Pendencias |", "|---|---|---|---|---|---|"]
        built = {}
        for plat in plats:
            spec = pc[plat]
            minp = max(spec["min_pages"], len(cfg["pages"]))
            minp += minp % 2
            if minp not in built:
                name = f"{bid}_interior_{lang}" + ("" if minp == len(cfg["pages"]) else f"_{minp}p") + ".pdf"
                built[minp] = (name, build_interior(cfg, lang, minp, ldir / name))
            iname, info = built[minp]
            cname = f"{bid}_cover_{lang}_{plat}.pdf"
            cov = build_cover(cfg, lang, info["pages"], plat, spec, ldir / cname)
            blocking = [f"imagem ausente: {m}" for m in info["missing"]] + [f"resolucao: {m}" for m in info["low_res"]]
            notes = []
            if cov.get("missing"):
                blocking.append("arte da capa ausente")
                cdesc, sdesc = "-", "-"
            else:
                blocking += cov["issues"]
                cdesc = f"{cname} ({cov['size_in'][0]:.3f} x {cov['size_in'][1]:.3f} pol, {cov['color']})"
                sdesc = f"{cov['spine_in']:.3f} pol"
            if info["added"]:
                notes.append(f"{info['added']} paginas de desenho acrescentadas (minimo {spec['min_pages']})")
            problems = [f"**{b}**" for b in blocking] + notes
            all_ok &= not blocking
            report.append(f"| {spec['name']} | {iname} | {info['pages']} | {cdesc} | {sdesc} | {'; '.join(problems) or 'nenhuma'} |")
            rows.append(f"{spec['name']}: miolo `{iname}`, capa `{cname}`")
            files += [ldir / iname, ldir / cname, (ldir / cname).with_suffix(".preview.png")]
        (ldir / "cadastro.md").write_text(listing_md(cfg, lang, rows), encoding="utf-8")
        files.append(ldir / "cadastro.md")
        report.append("")
    report += ["## Antes de publicar (operador)", "",
               "1. Abrir cada PDF e conferir paginas e capa (as previas .preview.png mostram as linhas de corte e lombada em vermelho).",
               "2. KDP: enviar miolo e capa; conferir a previa do KDP; autor e preco sao decisao do operador.",
               "3. IngramSpark: exige ISBN proprio; conferir a lombada com o template gerado na conta deles.",
               "4. Lulu: usar o miolo de 32 paginas e a capa `_lulu`.",
               "5. Declarar conteudo gerado por IA no formulario de cada plataforma.", "",
               f"Specs usadas: `config/platforms.json`. Status geral: {'SEM PENDENCIAS BLOQUEANTES' if all_ok else 'RASCUNHO (ver pendencias)'}."]
    (final / "RELATORIO.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    files.append(final / "RELATORIO.md")
    zpath = final / f"{bid}_pacote_{'-'.join(langs)}.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in dict.fromkeys(files):
            z.write(f, f.relative_to(final))
    print("\n".join(report))
    print(f"\nPacote: {zpath}")
    return all_ok


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["check", "generate", "manifest", "import", "build", "all"])
    ap.add_argument("book")
    ap.add_argument("results", nargs="?")
    ap.add_argument("--only")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--lang")
    ap.add_argument("--platform")
    a = ap.parse_args()
    cfg = load(a.book)
    split = lambda s: [x.strip() for x in s.split(",")] if s else None
    if a.cmd == "check":
        ok = cmd_check(cfg)
    elif a.cmd == "generate":
        ok = cmd_generate(cfg, split(a.only), a.mock)
    elif a.cmd == "manifest":
        ok = cmd_manifest_redo(cfg, split(a.only)) if a.only else cmd_manifest(cfg)
    elif a.cmd == "import":
        ok = cmd_import(cfg, a.results)
    elif a.cmd == "build":
        ok = cmd_build(cfg, split(a.lang), split(a.platform))
    else:
        ok = cmd_generate(cfg, split(a.only), a.mock) and cmd_build(cfg, split(a.lang), split(a.platform))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
