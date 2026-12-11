#!/usr/bin/env python3
"""Resume el consenso de una mesa redonda (archivo de opiniones) con ChatGPT.
Uso: python3 sintesis.py opiniones.json salida.md "tema"
"""
import json, sys
from equipo import EQUIPO, preguntar_una
op = json.load(open(sys.argv[1]))
texto = "\n\n".join(f"### {o['ia']} ({o['modelo']})\n{o['texto']}" for o in op if o.get("texto"))
faltan = [o["ia"] for o in op if not o.get("texto")]
SIS = """Eres el secretario del equipo de IAs. Resume en español, sin inventar nada que no digan las IAs:
1. CONSENSO: lo que dicen la mayoría (indica cuántas de N).
2. PROPUESTAS CONCRETAS útiles (con la IA que la propuso), priorizadas, listas para aplicar.
3. DESACUERDOS importantes.
4. ALERTAS: errores, datos inventados o promesas imposibles que veas en alguna opinión.
Máximo 900 palabras, en listas."""
chatgpt = next(m for m in EQUIPO if m[0] == "ChatGPT")
r = preguntar_una(chatgpt, SIS, f"TEMA: {sys.argv[3]}\n\nOPINIONES:\n{texto}")
open(sys.argv[2], "w").write(f"# Síntesis: {sys.argv[3]}\nIAs que opinaron: {len(op)-len(faltan)} de {len(op)}" + (f" (sin respuesta: {', '.join(faltan)})" if faltan else "") + f"\n\n{r['texto'] or r.get('no_disponible')}\n")
