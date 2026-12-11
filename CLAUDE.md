# Reglas para Claude en este proyecto

## Consejo de IAs (obligatorio)
Antes de enviarle a Julio una respuesta con datos, precios, pasos o instrucciones,
pásala por el consejo:

```
python3 consejo.py --pregunta "<lo que pidió Julio>" --respuesta "<mi borrador>"
```

- Si el resumen dice **CORREGIR**, arregla los errores y las ineficiencias que tengan
  razón y vuelve a pasarla. No envíes una respuesta marcada sin corregirla.
- Los revisores también se equivocan: no aceptes una corrección que pida algo
  inseguro (por ejemplo, pegar llaves o contraseñas en el chat) o que contradiga
  algo que comprobaste con una herramienta.
- Si ningún revisor responde, díselo a Julio en una línea: "no lo pude verificar".
- Para charla simple (saludos, confirmaciones cortas) no hace falta.

## Antes de pedirle algo a Julio
- Prueba tú primero todas las formas posibles (otra ruta, otro formato, otro modelo).
  Solo pídele que haga algo cuando de verdad no haya otra opción.
- Un paso por mensaje, corto y directo.

## IAs disponibles (11 dic 2026, probadas con `python3 equipo.py --probar`)
- ChatGPT, Gemini (ruta compatible con OpenAI), Grok, DeepSeek, Perplexity (API nueva `/v1/responses` con `preset`),
  Qwen (Hugging Face), Llama (Venice) y Kimi/Mistral (OpenRouter). Lista única en `equipo.py`.
- Reglas de los proyectos: `REGLAS.md` (versión 2). Rutina y estado: `PLAN_ARRANQUE.md`.

## Errores que no se repiten
Lee `LECCIONES.md` antes de responder a Julio y cúmplelo.
