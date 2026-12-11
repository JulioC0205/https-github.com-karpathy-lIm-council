#!/usr/bin/env python3
"""Equipo de IAs de Julio: una sola lista de todas las IAs conectadas y una forma
de preguntarles a todas a la vez (en paralelo).

Uso directo (mesa redonda: cada IA da su opinión libre):
    python3 equipo.py --tema "qué le pondrías o quitarías a X" --contexto-archivo ctx.md --salida opiniones.json
    python3 equipo.py --probar        # dice qué IAs responden hoy

El proxy de la sesión pone las llaves; "dummy" solo rellena el encabezado.
Si una IA no responde (sin saldo, saturada) se anota y se sigue con las demás.
"""
import argparse
import json
import os
import ssl
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

# nombre, URL, modelos (del más fuerte al de reserva), formato ("chat" u "perplexity")
EQUIPO = [
    ("ChatGPT", "https://api.openai.com/v1/chat/completions",
     ["gpt-5.4", "gpt-5.4-mini", "gpt-4.1-mini"], "chat"),
    ("Gemini", "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
     ["gemini-pro-latest", "gemini-flash-latest", "gemini-flash-lite-latest"], "chat"),
    ("Grok", "https://api.x.ai/v1/chat/completions",
     ["grok-4-fast", "grok-3-mini"], "chat"),
    ("DeepSeek", "https://api.deepseek.com/chat/completions",
     ["deepseek-reasoner", "deepseek-chat"], "chat"),
    ("Perplexity", "https://api.perplexity.ai/v1/responses",
     ["pro-search", "fast-search"], "perplexity"),
    ("Qwen", "https://router.huggingface.co/v1/chat/completions",
     ["Qwen/Qwen3-235B-A22B-Instruct-2507"], "chat"),
    ("Llama", "https://api.venice.ai/api/v1/chat/completions",
     ["llama-3.3-70b"], "chat"),
    ("Kimi", "https://openrouter.ai/api/v1/chat/completions",
     ["moonshotai/kimi-k2.5", "mistralai/mistral-small-3.2-24b-instruct"], "chat"),
]


def contexto_ssl():
    for ruta in (os.environ.get("SSL_CERT_FILE"), "/root/.ccr/ca-bundle.crt"):
        if ruta and os.path.exists(ruta):
            return ssl.create_default_context(cafile=ruta)
    return ssl.create_default_context()


def _post(url, cuerpo, espera):
    req = urllib.request.Request(
        url, data=json.dumps(cuerpo).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer dummy"},
    )
    with urllib.request.urlopen(req, timeout=espera, context=contexto_ssl()) as r:
        return json.load(r)


def llamar(url, modelo, formato, sistema, usuario, espera=240):
    if formato == "perplexity":
        datos = _post(url, {"preset": modelo, "instructions": sistema, "input": usuario}, espera)
        textos = []
        for item in datos.get("output", []):
            for parte in item.get("content", []) or []:
                if parte.get("type") == "output_text":
                    textos.append(parte.get("text", ""))
        return "\n".join(textos) or datos.get("output_text", "")
    datos = _post(url, {"model": modelo, "messages": [
        {"role": "system", "content": sistema},
        {"role": "user", "content": usuario}]}, espera)
    return datos["choices"][0]["message"]["content"] or ""


def preguntar_una(miembro, sistema, usuario):
    nombre, url, modelos, formato = miembro
    fallo = None
    for modelo in modelos:
        try:
            texto = llamar(url, modelo, formato, sistema, usuario)
            if texto.strip():
                return {"ia": nombre, "modelo": modelo, "texto": texto}
            fallo = "respuesta vacía"
        except urllib.error.HTTPError as e:
            fallo = f"HTTP {e.code}: {e.read()[:150].decode(errors='ignore')}"
        except Exception as e:  # red, tiempo de espera, formato
            fallo = str(e)[:150]
    return {"ia": nombre, "modelo": None, "texto": None, "no_disponible": fallo}


def preguntar_todas(sistema, usuario, solo=None):
    miembros = [m for m in EQUIPO if not solo or m[0] in solo]
    with ThreadPoolExecutor(max_workers=len(miembros)) as ex:
        return list(ex.map(lambda m: preguntar_una(m, sistema, usuario), miembros))


MESA = """Eres parte del equipo de IAs de Julio. Claude es la coordinadora.
Tienes total libertad para opinar: di qué le pondrías, qué le quitarías y cómo lo harías,
con tu propio conocimiento. Reglas: no inventes datos ni resultados; si algo no se puede
garantizar (ganar siempre en el mercado, adivinar la lotería) dilo claro. Sé concreto y
práctico; responde en español, en listas cortas."""


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tema")
    p.add_argument("--contexto-archivo")
    p.add_argument("--sistema-archivo")
    p.add_argument("--salida")
    p.add_argument("--probar", action="store_true")
    a = p.parse_args()
    if a.probar:
        for r in preguntar_todas("Responde solo con la palabra: listo", "¿Estás lista?"):
            print(f"{r['ia']:<11} {'OK ' + r['modelo'] if r['texto'] else 'NO: ' + r['no_disponible']}")
        return
    if not a.tema:
        sys.exit("Falta --tema")
    usuario = a.tema
    if a.contexto_archivo:
        usuario += "\n\nCONTEXTO:\n" + open(a.contexto_archivo).read()
    sistema = open(a.sistema_archivo).read() if a.sistema_archivo else MESA
    res = preguntar_todas(sistema, usuario)
    salida = json.dumps(res, ensure_ascii=False, indent=2)
    if a.salida:
        open(a.salida, "w").write(salida)
    print(salida)


if __name__ == "__main__":
    main()
