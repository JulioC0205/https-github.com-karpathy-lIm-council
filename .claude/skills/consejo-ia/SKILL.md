---
name: consejo-ia
description: Convoca al consejo de IAs (OpenAI, Gemini, Grok, Perplexity, Meta, Hugging Face) para resolver un problema, revisar o mejorar un programa, evaluar una idea o revisar contenido antes de publicarlo. Úsala cuando el usuario pida "el consejo", "que todas las IAs opinen", "que lo revisen las IAs" o un producto revisado por varias IAs. Claude actúa como presidente: dirige, sintetiza y entrega el producto final.
---

# Consejo de IAs

Claude preside el consejo. Las demás IAs proponen, se critican entre sí de forma anónima y votan; Claude decide y entrega el resultado.

## 1. Comprobar quién está disponible

```bash
python3 council/doctor.py
```

- Si una IA falla, el doctor dice por qué (sin crédito, clave inválida, cuota, modelo no disponible).
- Sincronización automática: el consejo convoca siempre a todas las IAs registradas; las que no tienen saldo (402) quedan en espera y entran solas cuando lo tengan. No hay que activarlas a mano.
- **No le pidas al usuario que recargue saldo ni que pague nada.** Trabaja con las que funcionan; solo menciona las que están en espera si te pregunta.
- No te detengas por las que fallen: el consejo funciona con 2 o más IAs. Si solo responde 1, avisa al usuario y continúa con tu propio análisis como segunda opinión.
- Para bloqueos de conexión, delega en el agente `doctor-conexiones`.

## 2. Convocar

```bash
# Pregunta o problema
python3 council/consejo.py --problema "..." --salida informe.md

# Revisar o mejorar código o documentos
python3 council/consejo.py --problema "Revisa y mejora este programa: ..." --archivos ruta/a/archivo.py --salida informe.md
```

- Redacta el problema con todo el contexto que tengas (objetivo, público, restricciones). Una IA no ve la conversación.
- No envíes secretos, contraseñas, claves ni datos personales sensibles del usuario en el problema ni en los archivos.
- Tarda varios minutos: ejecútalo en segundo plano y lee el informe al terminar.

## 3. Sintetizar (tu trabajo como presidente)

Lee el informe completo y entrega al usuario:

1. **Veredicto**: la solución final, ya integrada. Si es código, aplícalo en el repositorio y pruébalo antes de darlo por bueno.
2. **En qué coincidieron** las IAs.
3. **En qué discreparon** y qué decidiste tú, con el motivo.
4. **Qué descartaste**: afirmaciones sin fuente, exageraciones, riesgos legales o de seguridad. Las IAs se equivocan; verifica datos y cálculos.
5. **Quién participó** y quién no (y por qué), en una línea.

Reglas:
- No copies la versión mejor votada sin más: los votos orientan, la decisión es tuya.
- Si una IA propone algo dañino, engañoso o que incumple las reglas de las skills (`instagram-agent`, `day-trader`), descártalo y dilo.
- Para contenido de trading: nada de cifras sin fuente ni promesas de ganancias.

## 4. Añadir una IA nueva

Añade una entrada en `council/proveedores.py` (`PROVEEDORES`) con su URL compatible con OpenAI y su lista de modelos. La clave se guarda con un formulario de credenciales del entorno, nunca en el código. Después ejecuta el doctor.
