#!/usr/bin/env python3
"""Consejo de IAs: otras IAs revisan una respuesta de Claude antes de enviarla.

Uso:
    python3 consejo.py --pregunta "lo que pidió Julio" --respuesta "mi borrador"
    (o con archivos: --pregunta-archivo p.txt --respuesta-archivo r.txt)

Cada revisor devuelve un veredicto (APROBADA / CORREGIR), los errores o
datos inventados que encuentre, lo que sea ineficiente y una versión corregida.
Si alguna IA no responde (sin saldo, saturada), se indica y se sigue con las demás.
"""
import argparse
import json
import os
import sys

from equipo import EQUIPO, preguntar_todas  # todas las IAs del equipo

INSTRUCCIONES = """Eres un revisor estricto. Otra IA (Claude) escribió una respuesta para un usuario
llamado Julio, que no es técnico y tiene poco tiempo. CONTEXTO: Claude tiene herramientas conectadas (CJ, Gmail, Google Drive, búsqueda web, tareas
programadas) y ve las capturas de pantalla que Julio le manda. Julio vive en West Palm Beach, Florida (EE. UU.)
y habla por voz, así que su texto trae errores de dictado (p. ej. "Chrome Border" = Cross Border).
No marques un dato como inventado solo porque tú no lo ves: márcalo si es imposible o contradictorio.
Revísala con estos criterios:
1. Hechos: ¿hay datos inventados, no comprobados o falsos (precios, menús, pasos, nombres)?
2. Honestidad: ¿promete algo que no puede hacer o afirma haber hecho algo sin pruebas?
3. Eficiencia: ¿le pide a Julio hacer algo que la IA podría hacer sola o probar primero?
   ¿Da vueltas innecesarias o pasos de más?
4. Claridad: ¿es corta, directa y fácil de seguir?
Responde SOLO en JSON con esta forma:
{"veredicto": "APROBADA" o "CORREGIR",
 "errores": ["..."], "ineficiencias": ["..."],
 "respuesta_corregida": "versión mejorada, o vacío si está bien"}"""


def limpiar_json(texto):
    texto = texto.strip()
    if texto.startswith("```"):
        texto = texto.strip("`")
        texto = texto[texto.find("{"):]
    inicio, fin = texto.find("{"), texto.rfind("}")
    return json.loads(texto[inicio:fin + 1])


def revisar(pregunta, respuesta):
    usuario = f"PREGUNTA DE JULIO:\n{pregunta}\n\nRESPUESTA DE CLAUDE:\n{respuesta}"
    resultados = []
    for r in preguntar_todas(INSTRUCCIONES, usuario):
        if not r["texto"]:
            resultados.append({"revisor": r["ia"], "veredicto": "NO DISPONIBLE", "motivo": r["no_disponible"]})
            continue
        try:
            res = limpiar_json(r["texto"])
        except ValueError:
            res = {"veredicto": "?", "texto": r["texto"]}
        res.update(revisor=r["ia"], modelo=r["modelo"])
        resultados.append(res)
    return resultados


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pregunta")
    p.add_argument("--respuesta")
    p.add_argument("--pregunta-archivo")
    p.add_argument("--respuesta-archivo")
    a = p.parse_args()
    pregunta = a.pregunta or (open(a.pregunta_archivo).read() if a.pregunta_archivo else "")
    respuesta = a.respuesta or (open(a.respuesta_archivo).read() if a.respuesta_archivo else "")
    if not respuesta:
        sys.exit("Falta la respuesta a revisar (--respuesta o --respuesta-archivo).")

    resultados = revisar(pregunta, respuesta)
    print(json.dumps(resultados, ensure_ascii=False, indent=2))
    activos = [r for r in resultados if r["veredicto"] != "NO DISPONIBLE"]
    if not activos:
        print("\nRESUMEN: ningún revisor respondió. Avisar a Julio de que no se pudo verificar.")
    elif any(r["veredicto"] != "APROBADA" for r in activos):
        print("\nRESUMEN: CORREGIR antes de enviar.")
    else:
        print("\nRESUMEN: APROBADA por todos los revisores disponibles.")


if __name__ == "__main__":
    main()
