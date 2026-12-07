#!/usr/bin/env python3
"""Consejo de IAs para revisar contenido de Instagram.

Etapa 1: cada modelo critica el post (imagen + texto).
Etapa 2: cada modelo evalúa, de forma anónima, las críticas de los demás.
La síntesis final la hace el agente que lo ejecuta (presidente del consejo).

Uso:
    python3 council/council.py --imagen contenido/checklist/checklist.png --texto caption.txt --salida informe.json

Las claves no se leen de variables de entorno: el proxy del entorno las inyecta.
"""
import argparse
import base64
import json
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

MIEMBROS = {
    "OpenAI": ("https://api.openai.com/v1/chat/completions", "gpt-5.5"),
    "Gemini": ("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", "gemini-3.5-flash"),
}

PROMPT_CRITICA = """Eres experto en crecimiento de cuentas de Instagram de educación financiera en español.
Revisa este post (imagen adjunta + texto). Público: principiantes hispanohablantes de day trading.
Objetivo: guardados y comentarios. Debe ser educativo, sin promesas de ganancias.

Responde en español con:
1. Puntuación del 1 al 10 y una frase de por qué.
2. Tres fortalezas.
3. Tres problemas concretos (diseño, texto, gancho, cumplimiento).
4. Cambios concretos: reescribe el gancho del texto y propone hasta 2 cambios en la imagen.
Sé breve y específico.

TEXTO DEL POST:
{texto}"""

PROMPT_RANKING = """Dos revisores anónimos criticaron el mismo post de Instagram.
Evalúa sus críticas: ¿cuál es más útil y por qué? ¿Qué acierta cada una y qué se le escapa?
Termina con una línea: RANKING: Revisión X > Revisión Y

{revisiones}"""


def llamar(url, modelo, contenido):
    body = json.dumps({"model": modelo, "messages": [{"role": "user", "content": contenido}]}).encode()
    req = urllib.request.Request(url, data=body, headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer proxy-injected",
    })
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.load(r)["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        return f"[ERROR {e.code}] {e.read().decode()[:300]}"
    except Exception as e:  # red, timeout
        return f"[ERROR] {e}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--imagen", required=True)
    ap.add_argument("--texto", required=True, help="Archivo con el texto (caption) del post")
    ap.add_argument("--salida", default="informe-consejo.json")
    a = ap.parse_args()

    texto = open(a.texto, encoding="utf-8").read()
    mime = "image/png" if a.imagen.lower().endswith(".png") else "image/jpeg"
    b64 = base64.b64encode(open(a.imagen, "rb").read()).decode()
    contenido = [
        {"type": "text", "text": PROMPT_CRITICA.format(texto=texto)},
        {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
    ]

    with ThreadPoolExecutor() as ex:
        futuros = {n: ex.submit(llamar, u, m, contenido) for n, (u, m) in MIEMBROS.items()}
        criticas = {n: f.result() for n, f in futuros.items()}

    validas = {n: c for n, c in criticas.items() if not c.startswith("[ERROR")}
    etiquetas = {n: f"Revisión {chr(65 + i)}" for i, n in enumerate(validas)}
    rankings = {}
    if len(validas) >= 2:
        bloque = "\n\n".join(f"=== {etiquetas[n]} ===\n{c}" for n, c in validas.items())
        with ThreadPoolExecutor() as ex:
            futuros = {n: ex.submit(llamar, u, m, PROMPT_RANKING.format(revisiones=bloque))
                       for n, (u, m) in MIEMBROS.items() if n in validas}
            rankings = {n: f.result() for n, f in futuros.items()}

    informe = {"criticas": criticas, "etiquetas": etiquetas, "rankings": rankings}
    json.dump(informe, open(a.salida, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    for n, c in criticas.items():
        print(f"\n##### CRÍTICA — {n} ({etiquetas.get(n, 'sin etiqueta')})\n{c}")
    for n, r in rankings.items():
        print(f"\n##### RANKING hecho por {n}\n{r}")
    if not validas:
        sys.exit(1)


if __name__ == "__main__":
    main()
