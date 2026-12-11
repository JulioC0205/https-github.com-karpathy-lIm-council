"""Se ejecuta cada vez que Julio manda un mensaje, ANTES de que Claude responda.
Le recuerda a Claude las reglas de verificación y las lecciones aprendidas."""
import json, os

base = os.path.join(os.path.dirname(__file__), "..", "..")
try:
    lecciones = open(os.path.join(base, "LECCIONES.md"), encoding="utf-8").read()
except OSError:
    lecciones = ""

texto = """REGLA DE JULIO (obligatoria antes de responder):
1. Todo dato, precio, paso o afirmación sobre lo que puedes o no puedes hacer: compruébalo
   PRIMERO con una herramienta (CJ, búsqueda, archivos, fotos) en este turno.
2. Lo que no comprobaste, márcalo como "no verificado" o no lo digas.
3. No des pasos de pantallas que no has visto. No prometas lo que no tiene herramienta.
4. Respuesta corta, en español sencillo, un paso por mensaje.
""" + lecciones

print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                         "additionalContext": texto}}, ensure_ascii=False))
