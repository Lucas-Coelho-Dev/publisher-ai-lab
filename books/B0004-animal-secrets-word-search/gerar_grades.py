"""Le puzzles.txt, gera as 100 grades (grids.json) e confere todas. Uso: python3 gerar_grades.py

Regras: cada palavra aparece uma unica vez em toda a grade (8 direcoes); as primeiras letras nao usadas,
lidas da esquerda para a direita e de cima para baixo, formam a resposta secreta; sem palavroes nas 8 direcoes.
"""
import json
import random
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
E, S, SE, NE = (0, 1), (1, 0), (1, 1), (-1, 1)
DIRS8 = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
NIVEIS = {
    "easy": (12, 10, [E, S]),
    "medium": (14, 12, [E, S, SE, NE]),
    "hard": (15, 14, DIRS8),
}
BLOQ = ("ASS TIT CUM FAG FUK FUCK SHIT CUNT DICK COCK PISS SEX NIG NAZI KKK RAPE SLUT WHORE CRAP DAMN HELL ANUS ANAL BOOB "
        "PENIS VAGINA BITCH TWAT PORN NUDE KILL DRUG METH COKE GUN DIE DEAD HATE JEW GAY HOMO TARD PUSSY PUBE SUCK WTF STFU ARSE WANK SPIC KIKE COON GOOK DYKE HOE THOT").split()


def limpa(t):
    return re.sub("[^A-Z]", "", t.upper())


def ler():
    caps, atual = [], None
    linhas = [l.strip() for l in (AQUI / "puzzles.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    i = 0
    while i < len(linhas):
        if linhas[i].startswith("# "):
            atual = {"name": linhas[i][2:], "puzzles": []}
            caps.append(atual)
            i += 1
            continue
        titulo, pergunta, resposta, fato = [x.strip() for x in linhas[i].split("|")]
        atual["puzzles"].append({"title": titulo, "question": pergunta, "answer": resposta, "fact": fato,
                                 "words": [w.strip() for w in linhas[i + 1].split(",")]})
        i += 2
    return caps


def ocorrencias(g, w):
    n, tot = len(g), 0
    for r in range(n):
        for c in range(n):
            if g[r][c] != w[0]:
                continue
            for dr, dc in DIRS8:
                rr, cc = r + dr * (len(w) - 1), c + dc * (len(w) - 1)
                if 0 <= rr < n and 0 <= cc < n and all(g[r + dr * k][c + dc * k] == w[k] for k in range(len(w))):
                    tot += 1
    return tot // 2 if w == w[::-1] else tot


def proibidas(g, permitidas):
    """Palavroes na grade que nao sejam parte das palavras do proprio jogo."""
    return [b for b in BLOQ if ocorrencias(g, b) > sum(ocorr_txt(p, b) for p in permitidas)]


def ocorr_txt(p, b):
    return sum(p[i:i + len(b)] in (b, b[::-1]) for i in range(len(p)))


def tentar(pz, n, dirs, rng):
    g = [[None] * n for _ in range(n)]
    pos = {}
    pal = sorted((limpa(w) for w in pz["words"]), key=len, reverse=True)
    ciclo = dirs[:]
    rng.shuffle(ciclo)
    for i, w in enumerate(pal):
        ordem = ciclo[i % len(ciclo):] + ciclo[:i % len(ciclo)]
        achou = False
        for dr, dc in ordem:
            cand = []
            for r in range(n):
                for c in range(n):
                    rr, cc = r + dr * (len(w) - 1), c + dc * (len(w) - 1)
                    if 0 <= rr < n and 0 <= cc < n and all(g[r + dr * k][c + dc * k] in (None, w[k]) for k in range(len(w))):
                        cand.append((r, c))
            if cand:
                if rng.random() < 0.6:  # palavras perto do topo quebram a resposta secreta em pedacos
                    cand = sorted(cand, key=lambda q: min(q[0], q[0] + dr * (len(w) - 1)))[:max(4, len(cand) // 8)]
                r, c = rng.choice(cand)
                for k in range(len(w)):
                    g[r + dr * k][c + dc * k] = w[k]
                pos[w] = (r, c, dr, dc)
                achou = True
                break
        if not achou:
            return None
    resp = limpa(pz["answer"])
    livres = [(r, c) for r in range(n) for c in range(n) if g[r][c] is None]
    for (r, c), l in zip(livres, resp):
        g[r][c] = l
    resto = livres[len(resp):]
    for _ in range(60):
        for r, c in resto:
            g[r][c] = rng.choice("AAABBCCDDEEEEFFGGHHIIIJKLLLMMNNNOOOPPQRRRSSSTTTUUVWWXYYZ")
        if all(ocorrencias(g, w) == 1 for w in pal) and not proibidas(g, pal + [resp]):
            return ["".join(l) for l in g], pos, livres[:len(resp)]
    return None


def maior_trecho(cel):
    """Maior sequencia de letras da resposta coladas na mesma linha (se grande, a crianca le sem jogar)."""
    m = t = 1
    for a, b in zip(cel, cel[1:]):
        t = t + 1 if a[0] == b[0] and b[1] == a[1] + 1 else 1
        m = max(m, t)
    return m


def conferir(pz, n, dirs):
    """Conferencia independente: resolve a grade do zero, sem usar as posicoes gravadas."""
    g = pz["grid"]
    assert len(g) == n and all(len(l) == n for l in g)
    usadas = set()
    for w in map(limpa, pz["words"]):
        achados = []
        for r in range(n):
            for c in range(n):
                for dr, dc in DIRS8:
                    cel = [(r + dr * k, c + dc * k) for k in range(len(w))]
                    if all(0 <= a < n and 0 <= b < n for a, b in cel) and "".join(g[a][b] for a, b in cel) == w:
                        achados.append(((dr, dc), cel))
        assert len(achados) == 1, (pz["title"], w, len(achados))
        assert achados[0][0] in dirs, (pz["title"], w, "direcao")
        usadas.update(achados[0][1])
    sobra = "".join(g[r][c] for r in range(n) for c in range(n) if (r, c) not in usadas)
    assert sobra.startswith(limpa(pz["answer"])), pz["title"]


def main():
    caps = ler()
    num, erros = 0, []
    assert len(caps) == 10
    for ci, cap in enumerate(caps):
        nivel = "easy" if ci < 3 else "medium" if ci < 7 else "hard"
        n, qtd, dirs = NIVEIS[nivel]
        cap["level"] = nivel
        assert len(cap["puzzles"]) == 10, (cap["name"], len(cap["puzzles"]))
        for pz in cap["puzzles"]:
            num += 1
            pz["n"] = num
            ws = [limpa(w) for w in pz["words"]]
            if len(ws) != qtd or len(set(ws)) != qtd:
                erros.append((num, pz["title"], "quantidade", len(ws)))
            erros += [(num, a, "dentro de", b) for a in ws for b in ws if a != b and (a in b or a[::-1] in b)]
            erros += [(num, w, "tamanho") for w in ws if not 3 <= len(w) <= n]
            if limpa(pz["answer"]) in ws:
                erros.append((num, "resposta na lista"))
    if erros:
        raise SystemExit("\n".join(map(str, erros)))
    trechos = []
    for cap in caps:
        n, qtd, dirs = NIVEIS[cap["level"]]
        for pz in cap["puzzles"]:
            res, melhor = None, 99
            for semente in range(1500):
                t = tentar(pz, n, dirs, random.Random(f"{pz['n']}-{semente}"))
                if t and maior_trecho(t[2]) < melhor:
                    res, melhor = t, maior_trecho(t[2])
                    if melhor <= 2:
                        break
            if not res:
                raise SystemExit(f"sem solucao: {pz['title']}")
            trechos.append(melhor)
            pz["grid"], pos, pz["secret"] = res[0], res[1], res[2]
            pz["pos"] = {w: pos[limpa(w)] for w in pz["words"]}
            conferir(pz, n, dirs)
    (AQUI / "grids.json").write_text(json.dumps(caps, indent=1), encoding="utf-8")
    todas = [w for c in caps for p in c["puzzles"] for w in p["words"]]
    print("jogos", num, "| palavras", len(todas), "| diferentes", len(set(todas)), "| todas as grades conferidas | maior trecho visivel da resposta:", max(trechos))


if __name__ == "__main__":
    main()
