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

## IAs disponibles (diciembre de 2026)
- ChatGPT (api.openai.com): funciona.
- Gemini: funciona por `generativelanguage.googleapis.com/v1beta/openai/` con
  `Authorization: Bearer` (la ruta nativa rechaza la llave).
- Perplexity y Grok: sin saldo. Se usan solos en cuanto Julio recargue.
