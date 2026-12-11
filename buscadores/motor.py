"""Motor de pruebas de la fábrica de estrategias. Solo simulación, sin dinero real.

Las IAs NO escriben código: proponen estrategias en un formato fijo (JSON) con
piezas conocidas. Así nadie puede colar código ni mirar el futuro.

Método (el mismo del preregistro del consejo):
- Datos diarios FRED: Nasdaq-100, letra del Tesoro a 3 meses (efectivo), VIX.
- Señal con el cierre del día t; la posición empieza en t+1.
- Coste 0,10 % por cada cambio de posición (comisión + deslizamiento).
- DISEÑO 1990-2018: aquí se eligen las estrategias.
- PRUEBA 2019-hoy: solo las preregistradas, una sola vez.
- "Pasa" = en la PRUEBA, Sharpe mayor y caída máxima menor que comprar y mantener.

Piezas permitidas en "filtros" (se cumplen todas = invertido):
  {"tipo":"media","n":200}                  precio sobre su media de n días
  {"tipo":"cruce","rapida":50,"lenta":200}  media rápida sobre la lenta
  {"tipo":"momentum","n":252}               rentabilidad de n días positiva
  {"tipo":"ruptura","entrada":55,"salida":20}  máximo de n días / mínimo de m días
  {"tipo":"vix_bajo","nivel":30}            VIX por debajo del nivel
  {"tipo":"rsi_rebote","n":2,"compra":10,"venta":70}  compra con RSI bajo, vende al subir
Pieza opcional "escala": {"tipo":"vol_objetivo","objetivo":0.15,"n":20}
  reduce la exposición cuando la volatilidad reciente supera el objetivo (máx. 100 %).
"""
import numpy as np
import pandas as pd
from pathlib import Path

DATOS = Path(__file__).parent / "datos"
COSTE = 0.001
LIM = {"n": (2, 400), "rapida": (5, 200), "lenta": (20, 400), "entrada": (5, 300),
       "salida": (5, 300), "nivel": (10, 60), "compra": (1, 50), "venta": (50, 99),
       "objetivo": (0.05, 0.40)}


def _serie(nombre):
    return pd.read_csv(DATOS / f"{nombre}.csv", index_col=0, parse_dates=True,
                       na_values=".").iloc[:, 0]


def descargar(nombres=("NASDAQ100", "DTB3", "VIXCLS"), forzar=False):
    """Baja de FRED las series que falten (o todas con forzar=True, para tener el último cierre)."""
    import urllib.request
    from equipo import contexto_ssl
    DATOS.mkdir(exist_ok=True)
    for n in nombres:
        f = DATOS / f"{n}.csv"
        if forzar or not f.exists():
            url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={n}"
            with urllib.request.urlopen(url, timeout=90, context=contexto_ssl()) as r:
                f.write_bytes(r.read())


def cargar():
    descargar()
    px = _serie("NASDAQ100").dropna()
    px = px[px.index >= "1986-01-01"]
    rf = _serie("DTB3").reindex(px.index).ffill() / 100 / 252
    vix = _serie("VIXCLS").reindex(px.index).ffill()
    return px, rf, vix


def _rsi(px, n):
    d = px.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n).mean()
    return 100 - 100 / (1 + up / dn)


def _estado(entra, sale, idx):
    s = pd.Series(np.nan, index=idx)
    s[sale] = 0.0
    s[entra] = 1.0
    return s.ffill().fillna(0)


def validar(spec):
    """Devuelve una lista de errores; vacía si el formato es correcto."""
    err = []
    if not isinstance(spec, dict) or not spec.get("nombre"):
        return ["falta nombre"]
    fil = spec.get("filtros") or []
    if not 1 <= len(fil) <= 3:
        err.append("entre 1 y 3 filtros")
    piezas = list(fil) + ([spec["escala"]] if spec.get("escala") else [])
    for f in piezas:
        tipo = f.get("tipo") if isinstance(f, dict) else None
        if tipo not in ("media", "cruce", "momentum", "ruptura", "vix_bajo", "rsi_rebote", "vol_objetivo"):
            err.append(f"pieza desconocida: {tipo}")
            continue
        for k, v in f.items():
            if k == "tipo":
                continue
            if k not in LIM or not isinstance(v, (int, float)) or not LIM[k][0] <= v <= LIM[k][1]:
                err.append(f"{tipo}.{k}={v} fuera de rango")
    return err


def exposicion(spec, px, vix):
    expo = pd.Series(1.0, index=px.index)
    for f in spec["filtros"]:
        t = f["tipo"]
        if t == "media":
            s = (px > px.rolling(int(f["n"])).mean()).astype(float)
        elif t == "cruce":
            s = (px.rolling(int(f["rapida"])).mean() > px.rolling(int(f["lenta"])).mean()).astype(float)
        elif t == "momentum":
            s = (px.pct_change(int(f["n"])) > 0).astype(float)
        elif t == "ruptura":
            hi = px.rolling(int(f["entrada"])).max().shift(1)
            lo = px.rolling(int(f["salida"])).min().shift(1)
            s = _estado(px > hi, px < lo, px.index)
        elif t == "vix_bajo":
            s = (vix < f["nivel"]).astype(float)
        elif t == "rsi_rebote":
            r = _rsi(px, int(f["n"]))
            s = _estado(r < f["compra"], r > f["venta"], px.index)
        expo = expo * s
    esc = spec.get("escala")
    if esc:
        vol = px.pct_change().rolling(int(esc.get("n", 20))).std() * np.sqrt(252)
        expo = expo * (esc["objetivo"] / vol).clip(upper=1.0).fillna(0)
    return expo.fillna(0)


def evaluar(expo, px, rf, desde, hasta):
    r = px.pct_change().fillna(0)
    pos = expo.shift(1).fillna(0)  # señal en t, posición en t+1
    ret = pos * r + (1 - pos) * rf.fillna(0) - pos.diff().abs().fillna(0) * COSTE
    m = (ret.index >= desde) & (ret.index <= hasta)
    ret, rfm = ret[m], rf.fillna(0)[m]
    eq = (1 + ret).cumprod()
    anos = len(ret) / 252
    ex = ret - rfm
    return {
        "anual": round(float(eq.iloc[-1] ** (1 / anos) - 1), 4),
        "caida": round(float((eq / eq.cummax() - 1).min()), 4),
        "sharpe": round(float(ex.mean() / ex.std() * np.sqrt(252)), 3) if ex.std() > 0 else 0.0,
        "cambios": int((pos.diff().abs() > 0.05)[m].sum()),
        "tiempo_invertido": round(float(pos[m].mean()), 3),
        "mil_se_vuelven": round(float(1000 * eq.iloc[-1])),
    }


DISENO = ("1990-01-01", "2018-12-31")
PRUEBA = ("2019-01-01", "2099-12-31")
COMPRAR_Y_MANTENER = {"nombre": "Comprar y mantener", "filtros": [{"tipo": "momentum", "n": 2}]}  # solo para validar formato


def base(px, rf, periodo):
    return evaluar(pd.Series(1.0, index=px.index), px, rf, *periodo)
