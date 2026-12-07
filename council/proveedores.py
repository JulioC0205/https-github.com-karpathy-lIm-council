"""Registro de IAs del consejo y llamada común con modelos de respaldo.

Las claves no están en el código: el proxy del entorno las inyecta por host.
Para añadir una IA nueva, añade una entrada a PROVEEDORES.
"""
import json
import urllib.error
import urllib.request

# nombre: (url de chat compatible con OpenAI, [modelos en orden de preferencia])
PROVEEDORES = {
    "OpenAI": ("https://api.openai.com/v1/chat/completions",
               ["gpt-5.5", "gpt-5.4", "gpt-5.4-mini"]),
    "Gemini": ("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
               ["gemini-3.5-flash", "gemini-3.5-flash-lite", "gemini-flash-lite-latest"]),
    "Grok": ("https://api.x.ai/v1/chat/completions",
             ["grok-4", "grok-3-mini"]),
    "Perplexity": ("https://api.perplexity.ai/chat/completions",
                   ["sonar-pro", "sonar"]),
    "Meta": ("https://api.llama.com/compat/v1/chat/completions",
             ["Llama-4-Maverick-17B-128E-Instruct-FP8", "Llama-3.3-70B-Instruct"]),
    "HuggingFace": ("https://router.huggingface.co/v1/chat/completions",
                    ["meta-llama/Llama-3.3-70B-Instruct", "Qwen/Qwen2.5-72B-Instruct"]),
}

# Errores en los que vale la pena probar el siguiente modelo del mismo proveedor.
REINTENTABLES = (404, 429)

# Explicación en español de cada tipo de fallo, para el informe del doctor.
DIAGNOSTICO = {
    401: "Clave inválida o mal configurada (revisa la clave o el encabezado en Network secrets).",
    402: "Sin crédito: recarga saldo en la cuenta del proveedor.",
    403: "Acceso denegado: la clave no tiene permiso para este modelo o el host está bloqueado.",
    404: "Modelo no disponible para esta cuenta.",
    429: "Cuota o límite de uso agotado: espera o activa facturación en el proveedor.",
}


class Fallo(Exception):
    def __init__(self, codigo, detalle):
        super().__init__(f"[{codigo}] {detalle}")
        self.codigo = codigo
        self.detalle = detalle


def _post(url, modelo, mensajes, timeout):
    body = json.dumps({"model": modelo, "messages": mensajes}).encode()
    req = urllib.request.Request(url, data=body, headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer proxy-injected",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.load(r)["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        texto = e.read().decode(errors="replace")[:400]
        # Algunos proveedores devuelven "sin crédito" como 400/401 con texto.
        codigo = e.code
        bajo = texto.lower()
        if any(p in bajo for p in ("credit", "quota", "billing", "spending limit", "pre-paid")):
            codigo = 402 if e.code != 429 else 429
        raise Fallo(codigo, texto)
    except Exception as e:  # red, timeout, respuesta rara
        raise Fallo(0, str(e)[:400])


def llamar(nombre, mensajes, timeout=180):
    """Llama al proveedor probando sus modelos en orden.

    Devuelve (texto, modelo_usado). Lanza Fallo con el último error si ninguno funciona.
    """
    url, modelos = PROVEEDORES[nombre]
    ultimo = Fallo(0, "sin modelos")
    for modelo in modelos:
        try:
            return _post(url, modelo, mensajes, timeout), modelo
        except Fallo as f:
            ultimo = f
            if f.codigo not in REINTENTABLES:
                break
    raise ultimo
