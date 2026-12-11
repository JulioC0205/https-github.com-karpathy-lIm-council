#!/usr/bin/env python3
"""Hook Stop: pasa la última respuesta de Claude por el consejo de IAs antes de darla por terminada.

Si algún revisor disponible dice CORREGIR, bloquea el final del turno y le devuelve a Claude
los errores para que corrija (solo una vez por turno, para no entrar en bucle).
Respuestas cortas (charla simple) no se revisan.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
MIN_CARACTERES = 300


def textos(contenido):
    if isinstance(contenido, str):
        return contenido
    return "\n".join(b.get("text", "") for b in contenido or [] if isinstance(b, dict) and b.get("type") == "text")


def ultima_pregunta_y_respuesta(ruta):
    pregunta, respuesta = "", []
    for linea in open(ruta, encoding="utf-8"):
        try:
            d = json.loads(linea)
        except ValueError:
            continue
        msg = d.get("message") or {}
        c = msg.get("content")
        if d.get("type") == "user":
            es_resultado = isinstance(c, list) and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c)
            t = textos(c).strip()
            imagen = isinstance(c, list) and any(isinstance(b, dict) and b.get("type") == "image" for b in c)
            if not es_resultado and (t or imagen) and not t.startswith("<") and not t.startswith("Stop hook feedback"):
                pregunta = (t + "\n[Julio mandó una captura de pantalla que Claude sí ve]").strip() if imagen else t
                respuesta = []
        elif d.get("type") == "assistant":
            t = textos(c).strip()
            if t:
                respuesta.append(t)
    return pregunta, "\n\n".join(respuesta)


def main():
    try:
        datos = json.load(sys.stdin)
    except ValueError:
        return
    if datos.get("stop_hook_active"):
        return  # ya se corrigió una vez en este turno
    ruta = datos.get("transcript_path")
    if not ruta or not os.path.exists(ruta):
        return
    pregunta, respuesta = ultima_pregunta_y_respuesta(ruta)
    if len(respuesta) < MIN_CARACTERES:
        return
    from consejo import revisar
    resultados = revisar(pregunta, respuesta)
    activos = [r for r in resultados if r.get("veredicto") != "NO DISPONIBLE"]
    if not activos:
        print(json.dumps({"decision": "block", "reason":
              "Consejo de IAs: ningún revisor respondió. Añade a tu respuesta una línea: 'no lo pude verificar'."},
              ensure_ascii=False))
        return
    malos = [r for r in activos if r.get("veredicto") != "APROBADA"]
    if not malos:
        return
    partes = []
    for r in malos:
        partes.append(f"{r.get('revisor')}: errores={r.get('errores')} ineficiencias={r.get('ineficiencias')}")
    razon = ("Consejo de IAs dice CORREGIR. Revisa estos puntos; corrige los que tengan razón y descarta los que "
             "contradigan algo que comprobaste con una herramienta o pidan algo inseguro. Luego da la respuesta final.\n"
             + "\n".join(partes))
    print(json.dumps({"decision": "block", "reason": razon[:4000]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
