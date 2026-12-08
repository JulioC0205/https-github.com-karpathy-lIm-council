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
import ssl
import sys
import urllib.error
import urllib.request

# Revisores: nombre, URL (formato compatible con OpenAI), modelos a probar en orden.
# El proxy de la sesión inyecta las llaves; "dummy" solo rellena el encabezado.
REVISORES = [
    ("ChatGPT", "https://api.openai.com/v1/chat/completions",
     ["gpt-5.4-mini", "gpt-4.1-mini"]),
    ("Gemini", "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
     ["gemini-flash-lite-latest", "gemini-flash-latest"]),
    ("Perplexity", "https://api.perplexity.ai/chat/completions", ["sonar"]),
    ("Grok", "https://api.x.ai/v1/chat/completions", ["grok-4-fast", "grok-3-mini"]),
]

INSTRUCCIONES = """Eres un revisor estricto. Otra IA (Claude) escribió una respuesta para un usuario
llamado Julio, que no es técnico y tiene poco tiempo. Revísala con estos criterios:
1. Hechos: ¿hay datos inventados, no comprobados o falsos (precios, menús, pasos, nombres)?
2. Honestidad: ¿promete algo que no puede hacer o afirma haber hecho algo sin pruebas?
3. Eficiencia: ¿le pide a Julio hacer algo que la IA podría hacer sola o probar primero?
   ¿Da vueltas innecesarias o pasos de más?
4. Claridad: ¿es corta, directa y fácil de seguir?
Responde SOLO en JSON con esta forma:
{"veredicto": "APROBADA" o "CORREGIR",
 "errores": ["..."], "ineficiencias": ["..."],
 "respuesta_corregida": "versión mejorada, o vacío si está bien"}"""


def contexto_ssl():
    for ruta in (os.environ.get("SSL_CERT_FILE"), "/root/.ccr/ca-bundle.crt"):
        if ruta and os.path.exists(ruta):
            return ssl.create_default_context(cafile=ruta)
    return ssl.create_default_context()


def preguntar(url, modelo, pregunta, respuesta):
    cuerpo = {
        "model": modelo,
        "messages": [
            {"role": "system", "content": INSTRUCCIONES},
            {"role": "user", "content": f"PREGUNTA DE JULIO:\n{pregunta}\n\nRESPUESTA DE CLAUDE:\n{respuesta}"},
        ],
    }
    req = urllib.request.Request(
        url, data=json.dumps(cuerpo).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer dummy"},
    )
    with urllib.request.urlopen(req, timeout=90, context=contexto_ssl()) as r:
        datos = json.load(r)
    return datos["choices"][0]["message"]["content"]


def limpiar_json(texto):
    texto = texto.strip()
    if texto.startswith("```"):
        texto = texto.strip("`")
        texto = texto[texto.find("{"):]
    inicio, fin = texto.find("{"), texto.rfind("}")
    return json.loads(texto[inicio:fin + 1])


def revisar(pregunta, respuesta):
    resultados = []
    for nombre, url, modelos in REVISORES:
        fallo = None
        for modelo in modelos:
            try:
                texto = preguntar(url, modelo, pregunta, respuesta)
                try:
                    res = limpiar_json(texto)
                except ValueError:
                    res = {"veredicto": "?", "texto": texto}
                res.update(revisor=nombre, modelo=modelo)
                resultados.append(res)
                fallo = None
                break
            except urllib.error.HTTPError as e:
                fallo = f"HTTP {e.code}: {e.read()[:150].decode(errors='ignore')}"
            except Exception as e:  # red, tiempo de espera, formato
                fallo = str(e)[:150]
        if fallo:
            resultados.append({"revisor": nombre, "veredicto": "NO DISPONIBLE", "motivo": fallo})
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
