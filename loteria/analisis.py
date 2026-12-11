#!/usr/bin/env python3
"""Análisis de 25 años de sorteos (Florida y nacionales) y 5 combinaciones por juego.
Aviso: cada sorteo es independiente; ningún análisis cambia la probabilidad de ganar.
Lo único útil: evitar combinaciones populares (fechas, secuencias) para no compartir el premio.
Uso: python3 analisis.py CARPETA_DATOS > resultado.json
"""
import csv, html, json, random, re, sys
from collections import Counter
from datetime import date, datetime
from math import comb

D = sys.argv[1]
DESDE = date(2000, 12, 1)  # 25 años

def fl(g):
    s = open(f"{D}/fl_{g}.raw", errors="ignore").read()
    t = html.unescape(re.sub(r"<[^>]+>", "|", s))
    t = re.sub(r"[|\s]+", " ", t)
    return t

def parse_fl(g, n, extra=None):
    t = fl(g)
    pat = r"(\d\d/\d\d/\d\d) " + ("(?:[EM] )?" if g in ("p3","p4") else "") + r" - ".join([r"(\d+)"]*n)
    out = []
    for m in re.finditer(pat, t):
        d = datetime.strptime(m.group(1), "%m/%d/%y").date()
        nums = [int(x) for x in m.groups()[1:]]
        tail = t[m.end():m.end()+12]
        if g == "l6" and "DP" in tail[:9]:
            continue  # Double Play es otro sorteo
        out.append((d, nums))
    return out

def parse_ny(f, col_extra):
    out = []
    for r in csv.DictReader(open(f"{D}/{f}.raw")):
        d = datetime.strptime(r["Draw Date"], "%m/%d/%Y").date()
        nums = [int(x) for x in r["Winning Numbers"].split()]
        if col_extra and r.get(col_extra):
            nums.append(int(r[col_extra]))
        out.append((d, nums))
    return out

def chi2(counter, k, total):
    e = total / k
    return sum((counter.get(i, 0) - e) ** 2 / e for i in range(1, k + 1)), k - 1

def popular(c):
    s = sorted(c)
    seq = sum(1 for a, b in zip(s, s[1:]) if b == a + 1)
    return sum(1 for x in s if x <= 31) == len(s) or seq >= 2 or len({x % 10 for x in s}) <= 2

def combos(main_freq, kmain, nmain, bonus_freq=None, kb=0, seed=20261212, cuantas=5, rango_suma=None):
    rnd = random.Random(seed)
    pesos = [main_freq.get(i, 0) + 1 for i in range(1, kmain + 1)]
    res, usados = [], set()
    while len(res) < cuantas:
        c = set()
        while len(c) < nmain:
            c.add(rnd.choices(range(1, kmain + 1), weights=pesos)[0])
        c = sorted(c)
        if popular(c) or (rango_suma and not rango_suma[0] <= sum(c) <= rango_suma[1]):
            continue
        if any(len(set(c) & u) > 1 for u in usados):
            continue  # que se repartan los números
        usados.add(frozenset(c))
        b = None
        if kb:
            bp = [bonus_freq.get(i, 0) + 1 for i in range(1, kb + 1)]
            b = rnd.choices(range(1, kb + 1), weights=bp)[0]
        res.append({"numeros": c, "bola": b} if kb else {"numeros": c})
    return res

def rango_central(draws):
    sums = sorted(sum(x) for x in draws)
    return sums[len(sums) // 4], sums[3 * len(sums) // 4]

R = {}
def juego(nombre, draws, nmain, kmain, kb=0, desde_matriz=None, nota=""):
    d25 = [x for x in draws if x[0] >= DESDE]
    actual = [x for x in d25 if not desde_matriz or x[0] >= desde_matriz]
    mf = Counter(n for _, x in actual for n in x[:nmain])
    bf = Counter(x[nmain] for _, x in actual if len(x) > nmain) if kb else None
    c2, gl = chi2(mf, kmain, sum(mf.values()))
    rc = rango_central([x[:nmain] for _, x in actual])
    R[nombre] = {
        "sorteos_25_anos": len(d25), "desde": str(min(x[0] for x in d25)), "hasta": str(max(x[0] for x in d25)),
        "sorteos_matriz_actual": len(actual),
        "mas_salidos": mf.most_common(8), "menos_salidos": sorted(mf.items(), key=lambda t: t[1])[:8],
        "chi2": round(c2, 1), "grados_libertad": gl,
        "lectura": "compatible con azar puro" if c2 < gl + 3 * (2 * gl) ** 0.5 else "desviación a revisar",
        "probabilidad_premio_mayor": f"1 en {comb(kmain, nmain) * (kb or 1):,}",
        "suma_central_50pct": rc, "nota": nota,
        "combinaciones": combos(mf, kmain, nmain, bf, kb, seed=sum(map(ord, nombre)) * 7919, rango_suma=rc),
    }

pb = parse_ny("pb", None)
juego("Powerball", pb, 5, 69, 26, date(2015, 10, 7), "Matriz actual 5/69 + 1/26 desde oct 2015. Sorteos lunes, miércoles y sábado.")
mm = parse_ny("mm", "Mega Ball")
juego("Mega Millions", mm, 5, 70, 24, date(2025, 4, 8), "Matriz 5/70 + 1/24 desde abr 2025 (pocas jugadas con la nueva bola); frecuencia de las 5 bolas desde oct 2017. Sorteos martes y viernes.")
# Para Mega Millions las 5 bolas blancas 1-70 se usan desde oct 2017
mf = Counter(n for d, x in mm if d >= date(2017, 10, 31) for n in x[:5])
R["Mega Millions"]["mas_salidos"] = mf.most_common(8)
R["Mega Millions"]["combinaciones"] = combos(mf, 70, 5, Counter(x[5] for d, x in mm if d >= date(2025, 4, 8) and len(x) > 5), 24, seed=4242, rango_suma=R["Mega Millions"]["suma_central_50pct"])
juego("Florida Lotto", parse_fl("l6", 6), 6, 53, 0, date(1999, 10, 24), "6/53. Sorteos miércoles y sábado. Datos oficiales hasta ago 2025.")
juego("Jackpot Triple Play", parse_fl("jtp", 6), 6, 46, 0, None, "6/46. Sorteos martes y viernes. Datos hasta ago 2025.")
juego("Fantasy 5", parse_fl("ff", 5), 5, 36, 0, date(2000, 12, 1), "5/36, todos los días (mediodía y noche). Datos hasta ago 2025.")

# Pick 3 y Pick 4: dígitos por posición
for g, n, nombre in (("p3", 3, "Pick 3"), ("p4", 4, "Pick 4")):
    ds = [x for x in parse_fl(g, n) if x[0] >= DESDE]
    pos = [Counter(x[1][i] for x in ds) for i in range(n)]
    rnd = random.Random(20261212 + n)
    cs = []
    while len(cs) < 5:
        c = [rnd.choices(range(10), weights=[pos[i][dd] + 1 for dd in range(10)])[0] for i in range(n)]
        if len(set(c)) == n and c not in cs:
            cs.append(c)
    R[nombre] = {"sorteos_25_anos": len(ds), "desde": str(min(x[0] for x in ds)), "hasta": str(max(x[0] for x in ds)),
                 "digito_mas_salido_por_posicion": [p.most_common(1)[0] for p in pos],
                 "probabilidad_exacta": f"1 en {10**n:,}", "nota": "Mediodía y noche, todos los días. Datos hasta ago 2025.",
                 "combinaciones": [{"numeros": c} for c in cs]}
print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
