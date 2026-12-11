# Reglas de los proyectos de Julio — versión 2 (11 dic 2026)

Acordadas por el equipo de 8 IAs (ChatGPT, Gemini, Grok, DeepSeek, Perplexity, Qwen,
Llama, Kimi) con Claude como coordinadora. Detalle de cada opinión en `mesa_2026-12-11/`.
Objetivo de siempre: **sobrevivir ganando**. Ninguna regla garantiza ganancias.

## 0. REGLA FUNDAMENTAL (puesta por Julio, 11 dic 2026 — no se cambia)
**Obtener rentabilidad a toda costa.** Es la regla principal de TODOS los proyectos de Julio.
Todas las demás reglas existen para servirla: toda decisión, estrategia y cambio se juzga primero
por si aumenta la ganancia neta (después de comisiones). Lo que no gana, se cambia o se quita.
Nota del equipo: los frenos de riesgo se mantienen porque perder la cuenta acaba con toda
rentabilidad futura; no limitan la ganancia, protegen el capital que la produce.

## 1. Riesgo (sustituye a la escalera del 1 % al 5 %)
La escalera se quita: subir el riesgo tras una racha buena aumenta las caídas justo cuando la suerte cambia (6 de 8 IAs).
- **Papel:** riesgo fijo del 1 % de la cuenta por operación.
- **Dinero real, primeros 3 meses:** 0,5 % por operación. Después, como máximo 1 %. **Nunca más del 2 %.**
- **Riesgo abierto total** (sumando todas las posiciones): máximo 3 %.
- Antes de cada operación se calcula cuánto se puede perder (`position_size.py`).

## 2. Frenos por caída (medida desde el punto más alto de la cuenta)
- **−5 %:** el riesgo por operación se reduce a la mitad.
- **−8 %:** pausa de 30 días y revisión con el consejo.
- **−10 %:** parada total; se revisa todo desde cero.
- Con 3 pérdidas seguidas en un día, no se opera más ese día.

## 3. Cómo se aprueba una estrategia
1. **Preregistro:** reglas escritas y fechadas antes de probar, con el número de variantes probadas.
2. **Diseño 1990-2018** para elegir; **prueba 2019-hoy una sola vez por versión**. Si falla, se descarta; no se retoca para la misma prueba.
3. **Pasa** si en la prueba: Sharpe mayor y caída máxima menor que comprar y mantener, **y** sigue siendo así con el coste duplicado (0,20 %), **y** gana en al menos 2 de 3 subperíodos.
4. **Puerta de datos:** ninguna estrategia se aprueba con datos sin verificar (fuente, fecha, huecos).
5. Máximo **3 estrategias activas** a la vez. Las descartadas van a la lista de descartadas y no se vuelven a proponer sin una idea nueva.

## 4. Paso a dinero real (Trady) — cambiado por orden de Julio (11 dic 2026)
Julio fijó el plazo: **empezar con dinero real como máximo el 18 dic 2026** (se quita la espera de 8 semanas).
- Estrategia de arranque: **QQQ contra su media de 200 días** (`trady_real/senal.py`): por encima → tener QQQ; por debajo → efectivo.
- Empieza con **$100–$250**, **un solo fondo**, cuenta en efectivo (sin margen), sin opciones ni apalancamiento.
- El programa solo da la señal; **Julio pone la orden él mismo** y la anota (`--hice`). Ningún programa compra por él.
- Se sube el capital solo si tras 3 meses la ganancia neta es positiva y no saltó ningún freno del punto 2.
- Las estrategias de la fábrica entran solo si pasan el punto 3 y ganan más que la de arranque.

## 5. Calci (Kalshi) — en cuarentena
- **No se apuesta dinero real**, ni se simula como si fuera una estrategia, hasta que una regla dé **más de +1 ¢ por dólar después de comisiones** en al menos 2 períodos distintos con 300 apuestas o más cada uno.
- Los mercados de Bitcoin a 15 minutos dejan de ser el foco: con 874 apuestas a precios reales ninguna regla simple ganó (8 de 8 IAs).
- La investigación sigue solo con datos: mercados diarios o semanales y eventos (Fed, inflación) comparados con fuentes públicas.

## 5b. Medir la ganancia (sirve a la regla 0)
- Cada proyecto muestra cada semana su **ganancia neta en dólares** (después de comisiones, anuncios y coste de las IAs) en el Panel JC / Panel Kubbi.
- Lo que pierde 4 semanas seguidas se cambia o se apaga; el dinero y el tiempo van a lo que gana.
- El gasto en IAs y servicios cuenta como coste: tope de **$1 al día** salvo que Julio apruebe más.

## 6. Tiempo de Julio
- La rutina de mercado no puede pasar de **10 minutos al día** y sin vigilar la pantalla durante la sesión.
- Las reglas no se cambian "en caliente": solo en una revisión del consejo, por escrito.
- Diario: cada operación (real o de papel) se anota antes y después.

## 7. Tienda
- Publicidad: máximo $1 al día y solo con aprobación de Julio, con una fecha de pausa automática.
- Un producto se mantiene solo si el margen neto (precio − coste − envío − comisiones − anuncios) es positivo.

## 8. Consejo de IAs
- Toda respuesta a Julio con datos, precios o pasos pasa por `consejo.py` (las 8 IAs).
- Las IAs revisan texto, no comprueban datos: **los números se verifican con código y archivos**, no solo con la opinión de otra IA (DeepSeek).
- Si una corrección pide algo inseguro o contradice algo comprobado con una herramienta, no se acepta.

## Lotería
- Es entretenimiento, no inversión. Presupuesto fijo que se pueda perder. Ningún análisis cambia la probabilidad.
