"""Prueba de las ideas del agente Trading Multiplataforma (ver PREREGISTRO_MULTI.md). Solo simulación."""
import numpy as np, pandas as pd
rd = lambda n: pd.read_csv(f"datos/{n}.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0]
px = rd("NASDAQ100").dropna(); px = px[px.index >= "1988-01-01"]
rf = rd("DTB3").reindex(px.index).ffill() / 100 / 252
y10 = rd("DGS10").reindex(px.index).ffill() / 100
r = px.pct_change().fillna(0)
rb = (y10.shift(1) / 252 - 8 * y10.diff()).fillna(0)            # bono 10 años aproximado (duración 8)
COST = 0.001
# T Tortugas 55/20
hi55 = px.rolling(55).max().shift(1); lo20 = px.rolling(20).min().shift(1)
t = pd.Series(np.nan, index=px.index); t[px > hi55] = 1.0; t[px < lo20] = 0.0; t = t.ffill().fillna(0)
# P paridad de riesgo
va = r.rolling(63).std(); vb = rb.rolling(63).std()
wa = ((1 / va) / (1 / va + 1 / vb)).fillna(0.5)
filtro = (px > px.rolling(200).mean()).astype(float)
carteras = {
 "B Comprar y mantener": (pd.Series(1.0, index=px.index), pd.Series(0.0, index=px.index)),
 "F Media 200 (ya aprobada)": (filtro, pd.Series(0.0, index=px.index)),
 "T Tortugas 55/20": (t, pd.Series(0.0, index=px.index)),
 "P Paridad acciones+bono": (wa, 1 - wa),
 "PF Paridad + filtro 200": (wa * filtro, 1 - wa),
}
def evalua(sa, sb, a, b):
    pa, pb = sa.shift(1).fillna(0), sb.shift(1).fillna(0)
    ret = pa * r + pb * rb + (1 - pa - pb) * rf - (pa.diff().abs() + pb.diff().abs()).fillna(0) * COST
    m = (ret.index >= a) & (ret.index <= b); ret = ret[m]
    eq = (1 + ret).cumprod(); yrs = len(ret) / 252; ex = ret - rf[m]
    return dict(anual=eq.iloc[-1] ** (1 / yrs) - 1, caida=(eq / eq.cummax() - 1).min(),
                sharpe=ex.mean() / ex.std() * np.sqrt(252), cambios=int((pa.diff().abs() > 0.05)[m].sum()),
                fin=1000 * eq.iloc[-1])
out = []
for per, a, b in [("DISEÑO 1990-2018", "1990-01-01", "2018-12-31"), ("PRUEBA 2019-2026", "2019-01-01", "2026-12-04")]:
    out.append(f"\n## {per}\n| Estrategia | Rent. anual | Caída máx. | Sharpe | Cambios | $1.000 se vuelven |\n|---|---|---|---|---|---|")
    base = None
    for k, (sa, sb) in carteras.items():
        m = evalua(sa, sb, a, b); base = base or m
        pasa = "" if k.startswith("B") or not per.startswith("PRUEBA") else (" ✅" if m["sharpe"] > base["sharpe"] and m["caida"] > base["caida"] else " ❌")
        out.append(f"| {k}{pasa} | {m['anual']:.1%} | {m['caida']:.1%} | {m['sharpe']:.2f} | {m['cambios']} | ${m['fin']:,.0f} |")
txt = "\n".join(out); print(txt)
open("RESULTADO_MULTI.md", "w").write("# Resultado de las ideas del agente Multiplataforma (ver PREREGISTRO_MULTI.md). Solo simulación.\n" + txt + "\n")
