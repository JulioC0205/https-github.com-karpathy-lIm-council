#!/usr/bin/env python3
"""Consejo de IAs general: cualquier problema, idea o programa.

Etapas (inspiradas en el llm-council de Karpathy):
  1. Propuestas: cada IA responde por su cuenta.
  2. Revisión cruzada: cada IA lee las propuestas anónimas de las demás y entrega una versión mejorada.
  3. Votación: cada IA ordena, de forma anónima, las versiones mejoradas.
La síntesis final la hace el agente que dirige el consejo (Claude, como presidente).

Uso:
  python3 council/consejo.py --problema "¿Cómo...?"
  python3 council/consejo.py --problema-archivo reto.md --archivos src/app.py src/utils.py
  python3 council/consejo.py --problema "..." --ias OpenAI Gemini --salida informe.md
"""
import argparse
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proveedores import DIAGNOSTICO, PROVEEDORES, Fallo, llamar  # noqa: E402

SISTEMA = ("Eres miembro de un consejo de expertos. Responde en español, con precisión y responsabilidad. "
           "No inventes datos; si algo es incierto, dilo. Si hay código, entrega código completo y funcional.")

P_PROPUESTA = "PROBLEMA:\n{problema}\n{contexto}\nEntrega tu mejor solución: razonamiento breve, propuesta concreta y riesgos."

P_REVISION = """PROBLEMA:
{problema}
{contexto}
Estas son las propuestas de los demás miembros (anónimas) y la tuya:

{propuestas}

Tu propuesta original es la {mia}. Critica cada propuesta (errores, riesgos, ideas valiosas)
y entrega una VERSIÓN MEJORADA que combine lo mejor de todas. Si hay código, entrégalo completo."""

P_VOTO = """PROBLEMA:
{problema}

Versiones mejoradas (anónimas):

{versiones}

Evalúa cada una por corrección, responsabilidad, eficiencia y claridad. Señala errores concretos.
Termina con una línea exacta: RANKING: Versión X > Versión Y > ..."""

MAX_CONTEXTO = 60000  # caracteres de archivos adjuntos


def leer_contexto(archivos):
    partes, total = [], 0
    for ruta in archivos or []:
        texto = open(ruta, encoding="utf-8", errors="replace").read()
        if total + len(texto) > MAX_CONTEXTO:
            texto = texto[: max(0, MAX_CONTEXTO - total)] + "\n[... recortado ...]"
        partes.append(f"\n--- ARCHIVO: {ruta} ---\n{texto}")
        total += len(texto)
        if total >= MAX_CONTEXTO:
            break
    return "\nCONTEXTO:" + "".join(partes) + "\n" if partes else ""


def ronda(ias, construir):
    """Ejecuta una ronda en paralelo. construir(nombre) -> prompt. Devuelve {nombre: (texto, modelo)} y fallos."""
    ok, fallos = {}, {}

    def uno(n):
        try:
            return n, llamar(n, [{"role": "system", "content": SISTEMA},
                                  {"role": "user", "content": construir(n)}]), None
        except Fallo as f:
            return n, None, f

    with ThreadPoolExecutor() as ex:
        for n, res, err in ex.map(uno, ias):
            if err:
                fallos[n] = f"[{err.codigo}] {DIAGNOSTICO.get(err.codigo, 'error de red')}"
            else:
                ok[n] = res
    return ok, fallos


def etiquetar(nombres):
    return {n: chr(65 + i) for i, n in enumerate(nombres)}


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--problema")
    g.add_argument("--problema-archivo")
    ap.add_argument("--archivos", nargs="*", help="Archivos de contexto (código, documentos)")
    ap.add_argument("--ias", nargs="*", default=list(PROVEEDORES), help="IAs a convocar")
    ap.add_argument("--salida", default="informe-consejo.md")
    a = ap.parse_args()

    problema = a.problema or open(a.problema_archivo, encoding="utf-8").read()
    contexto = leer_contexto(a.archivos)
    ias = [n for n in a.ias if n in PROVEEDORES]
    fallos_total = {}

    # Etapa 1
    props, fallos = ronda(ias, lambda n: P_PROPUESTA.format(problema=problema, contexto=contexto))
    fallos_total.update(fallos)
    if not props:
        print("Ninguna IA respondió:", json.dumps(fallos_total, ensure_ascii=False, indent=2))
        sys.exit(1)
    et = etiquetar(props)
    bloque = "\n\n".join(f"=== Propuesta {et[n]} ===\n{t}" for n, (t, _) in props.items())

    # Etapa 2
    if len(props) >= 2:
        mejoras, fallos = ronda(list(props), lambda n: P_REVISION.format(
            problema=problema, contexto=contexto, propuestas=bloque, mia=et[n]))
        fallos_total.update({k: v for k, v in fallos.items() if k not in fallos_total})
    else:
        mejoras = {}

    # Etapa 3
    votos = {}
    if len(mejoras) >= 2:
        ev = etiquetar(mejoras)
        versiones = "\n\n".join(f"=== Versión {ev[n]} ===\n{t}" for n, (t, _) in mejoras.items())
        votos, _ = ronda(list(mejoras), lambda n: P_VOTO.format(problema=problema, versiones=versiones))
    else:
        ev = {}

    # Informe
    L = ["# Informe del consejo de IAs", "", "## Problema", problema.strip(), ""]
    L += ["## Participantes"]
    for n in ias:
        if n in props:
            L.append(f"- ✅ {n} ({props[n][1]}) — Propuesta {et[n]}" + (f", Versión {ev[n]}" if n in ev else ""))
        else:
            L.append(f"- ❌ {n}: {fallos_total.get(n, 'no respondió')}")
    L += ["", "## Etapa 1 — Propuestas"]
    for n, (t, m) in props.items():
        L += [f"### Propuesta {et[n]} — {n}", t, ""]
    if mejoras:
        L += ["## Etapa 2 — Versiones mejoradas tras la revisión cruzada"]
        for n, (t, m) in mejoras.items():
            L += [f"### Versión {ev[n]} — {n}", t, ""]
    if votos:
        L += ["## Etapa 3 — Votación anónima"]
        for n, (t, m) in votos.items():
            L += [f"### Voto de {n}", t, ""]
    L += ["## Síntesis del presidente", "_Pendiente: la redacta el agente que dirige el consejo._"]

    open(a.salida, "w", encoding="utf-8").write("\n".join(L))
    print(f"Informe guardado en {a.salida}")
    print("Participaron:", ", ".join(f"{n} ({m})" for n, (_, m) in props.items()))
    if fallos_total:
        print("No participaron:", "; ".join(f"{n}: {v}" for n, v in fallos_total.items()))


if __name__ == "__main__":
    main()
