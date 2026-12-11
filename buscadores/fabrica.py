#!/usr/bin/env python3
"""Fábrica de estrategias: varios agentes de IA buscan estrategias rentables. Solo simulación.

Ronda:
 1. Cada agente (una IA con una especialidad) propone hasta 3 estrategias en el formato fijo de motor.py.
 2. El motor las prueba SOLO en el período de DISEÑO (1990-2018) y descarta las de formato malo.
 3. Pasan a preregistro las que en diseño superan a comprar y mantener en Sharpe y caída (máx. 6).
    El preregistro se guarda ANTES de mirar la prueba.
 4. Prueba única 2019-hoy de las preregistradas.
 5. El agente escéptico revisa el informe y busca trampas (sobreajuste, suerte, costes).
Las que pasan la prueba quedan como candidatas para la cuenta de práctica; ninguna opera dinero real.

Uso: python3 fabrica.py            (ronda completa; guarda todo en rondas/AAAA-MM-DD/)
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motor as M  # noqa: E402
from equipo import EQUIPO, preguntar_una  # noqa: E402

AGENTES = {
    "ChatGPT": "Cazador de tendencias: medias móviles, cruces y rupturas que siguen la dirección del mercado.",
    "Gemini": "Gestor de riesgo: reducir caídas con objetivo de volatilidad y filtros de VIX.",
    "DeepSeek": "Cuantitativo de momentum: rentabilidad pasada a 3-12 meses y combinaciones con tendencia.",
    "Qwen": "Reversión a la media: comprar caídas cortas (RSI bajo) solo dentro de una tendencia alcista.",
    "Kimi": "Combinador: mezcla piezas distintas buscando robustez, pocas operaciones.",
    "Llama": "Minimalista: estrategias de 1 sola pieza con parámetros redondos (menos sobreajuste).",
}
ESCEPTICO = "Grok"
INVESTIGADOR = "Perplexity"

FORMATO = M.__doc__


def pedir_json(nombre, sistema, usuario):
    miembro = next(m for m in EQUIPO if m[0] == nombre)
    r = preguntar_una(miembro, sistema, usuario)
    if not r["texto"]:
        return None, r.get("no_disponible")
    t = r["texto"]
    i, j = t.find("["), t.rfind("]")
    try:
        return json.loads(t[i:j + 1]), None
    except ValueError:
        return None, "no devolvió JSON válido"


def main():
    from datetime import datetime
    hoy = datetime.now().strftime("%Y-%m-%d_%H%M")
    carpeta = Path(__file__).parent / "rondas" / hoy
    hist_f = Path(__file__).parent / "rondas" / "historial.json"
    historial = json.loads(hist_f.read_text()) if hist_f.exists() else []
    probadas_antes = {json.dumps([h["filtros"], h.get("escala")], sort_keys=True) for h in historial}
    carpeta.mkdir(parents=True, exist_ok=True)
    M.descargar(forzar=True)
    px, rf, vix = M.cargar()
    b_dis = M.base(px, rf, M.DISENO)

    # 0. El investigador trae ideas publicadas (opcional)
    ideas = ""
    inv = next(m for m in EQUIPO if m[0] == INVESTIGADOR)
    r = preguntar_una(inv, "Responde en español, breve.",
                      "Resume en 8 puntos las estrategias sistemáticas para índices de acciones (Nasdaq-100/S&P 500) "
                      "con evidencia publicada fuera de muestra: tendencia, momentum, volatilidad, reversión. "
                      "Cita la fuente de cada una. No prometas ganancias.")
    if r["texto"]:
        ideas = r["texto"][:4000]
        (carpeta / "ideas_investigador.md").write_text(ideas)

    # 1. Propuestas de los agentes
    propuestas, fallos = [], {}
    for nombre, rol in AGENTES.items():
        sistema = (f"Eres un agente buscador de estrategias. Tu especialidad: {rol}\n"
                   "Propón 3 estrategias para el Nasdaq-100 con datos diarios. Usa SOLO este formato:\n"
                   f"{FORMATO}\nResponde SOLO con una lista JSON: "
                   '[{"nombre":"...","idea":"una frase","filtros":[...],"escala":{...} o null}]')
        usuario = ("Busca rentabilidad constante con caídas pequeñas. Referencia en DISEÑO 1990-2018: "
                   f"comprar y mantener rinde {b_dis['anual']:.1%} anual con caída máx. {b_dis['caida']:.0%} "
                   f"y Sharpe {b_dis['sharpe']}.\nIdeas publicadas que trajo el investigador:\n{ideas}\n"
                   "NO repitas estas, ya probadas en rondas anteriores: "
                   + json.dumps([[h["filtros"], h.get("escala")] for h in historial[-60:]]))
        lista, fallo = pedir_json(nombre, sistema, usuario)
        if fallo:
            fallos[nombre] = fallo
            continue
        for s in lista[:3]:
            if isinstance(s, dict):
                s["autor"] = nombre
                if not s.get("escala"):
                    s.pop("escala", None)
                propuestas.append(s)

    # 2. Diseño
    filas = []
    for s in propuestas:
        err = M.validar(s)
        if err:
            filas.append({**s, "errores": err})
            continue
        filas.append({**s, "diseno": M.evaluar(M.exposicion(s, px, vix), px, rf, *M.DISENO)})
    vistas, validas = set(), []
    for f in filas:  # quitar repetidas (mismas piezas, distinto autor)
        if "diseno" not in f:
            continue
        clave = json.dumps([f["filtros"], f.get("escala")], sort_keys=True)
        if clave in vistas or clave in probadas_antes:
            f["repetida"] = True
            continue
        vistas.add(clave)
        validas.append(f)
    buenas = [f for f in validas if f["diseno"]["sharpe"] > b_dis["sharpe"] and f["diseno"]["caida"] > b_dis["caida"]]
    buenas.sort(key=lambda f: f["diseno"]["sharpe"], reverse=True)
    prereg = buenas[:6]
    (carpeta / "1_propuestas_y_diseno.json").write_text(json.dumps(
        {"fallos": fallos, "base_diseno": b_dis, "estrategias": filas}, ensure_ascii=False, indent=1))
    (carpeta / "2_PREREGISTRO.json").write_text(json.dumps(
        {"fecha": hoy, "regla_pasa": "REGLAS.md punto 3: Sharpe mayor y caída menor que comprar y mantener en 2019-hoy, también con coste doble, y mejor Sharpe en 2 de 3 subperíodos",
         "probadas_en_diseno": len(validas), "preregistradas": prereg}, ensure_ascii=False, indent=1))

    # Historial de todo lo probado (cuenta las variantes para vigilar el sobreajuste)
    for f in validas:
        historial.append({"ronda": hoy, "nombre": f["nombre"], "autor": f["autor"],
                          "filtros": f["filtros"], "escala": f.get("escala"),
                          "sharpe_diseno": f["diseno"]["sharpe"]})
    hist_f.write_text(json.dumps(historial, ensure_ascii=False, indent=1))

    # 3. Prueba única
    b_pru = M.base(px, rf, M.PRUEBA)
    sub = [("2019-01-01", "2021-12-31"), ("2022-01-01", "2023-12-31"), ("2024-01-01", "2099-12-31")]
    for f in prereg:
        e = M.exposicion(f, px, vix)
        f["prueba"] = M.evaluar(e, px, rf, *M.PRUEBA)
        M.COSTE = 0.002
        f["prueba_coste_doble"] = M.evaluar(e, px, rf, *M.PRUEBA)
        M.COSTE = 0.001
        f["subperiodos_ganados"] = sum(
            M.evaluar(e, px, rf, a, b)["sharpe"] > M.base(px, rf, (a, b))["sharpe"] for a, b in sub)
        f["pasa"] = (f["prueba"]["sharpe"] > b_pru["sharpe"] and f["prueba"]["caida"] > b_pru["caida"]
                     and f["prueba_coste_doble"]["sharpe"] > b_pru["sharpe"] and f["subperiodos_ganados"] >= 2)

    # 4. Escéptico
    informe = {"base_prueba": b_pru, "resultados": prereg, "probadas_en_diseno": len(validas)}
    esc = next(m for m in EQUIPO if m[0] == ESCEPTICO)
    r = preguntar_una(esc, "Eres el agente escéptico. En español, máximo 250 palabras.",
                      "Revisa este informe de estrategias. Busca sobreajuste (cuántas se probaron), suerte, "
                      "costes, periodos favorables. Di cuáles merecen ir a la cuenta de práctica y cuáles no.\n"
                      + json.dumps(informe, ensure_ascii=False))
    informe["escéptico"] = r["texto"] or r.get("no_disponible")
    (carpeta / "3_PRUEBA_Y_REVISION.json").write_text(json.dumps(informe, ensure_ascii=False, indent=1))

    # Resumen legible
    lin = [f"# Ronda {hoy} de la fábrica de estrategias (solo simulación)",
           f"Agentes que propusieron: {len(AGENTES) - len(fallos)} de {len(AGENTES)}. "
           f"Estrategias nuevas probadas en diseño: {len(validas)} (total acumulado: {len(historial)}). Preregistradas: {len(prereg)}.",
           f"\nComprar y mantener 2019-hoy: {b_pru['anual']:.1%} anual, caída {b_pru['caida']:.1%}, Sharpe {b_pru['sharpe']}.\n",
           "| Estrategia | Agente | Diseño Sharpe | Prueba anual | Prueba caída | Prueba Sharpe | Pasa |", "|---|---|---|---|---|---|---|"]
    for f in prereg:
        p = f["prueba"]
        lin.append(f"| {f['nombre']} | {f['autor']} | {f['diseno']['sharpe']} | {p['anual']:.1%} | {p['caida']:.1%} | {p['sharpe']} | {'✅' if f['pasa'] else '❌'} |")
    lin.append(f"\n## Agente escéptico ({ESCEPTICO})\n{informe['escéptico']}")
    (carpeta / "RESUMEN.md").write_text("\n".join(lin) + "\n")
    print("\n".join(lin))


if __name__ == "__main__":
    main()
