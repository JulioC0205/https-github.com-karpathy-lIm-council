# Síntesis: Reglas de los proyectos
IAs que opinaron: 7 de 8 (sin respuesta: Perplexity)

1. **CONSENSO**
- **Endurecer el control de riesgo y simplificar**: la mayoría pide reglas más conservadoras y fáciles de ejecutar para Julio, no más optimización. **6 de 8** (ChatGPT, Gemini, Grok, DeepSeek, Qwen, parcialmente Llama).
- **Quitar o cambiar la escalera de riesgo 1%→5%**: la mayoría la ve peligrosa o inadecuada. **6 de 8** (ChatGPT, Gemini, Grok, DeepSeek, Qwen, Kimi la mantiene pero ajusta; Llama la suaviza).
- **Mantener/fortalecer el preregistro y evitar retocar la prueba fuera de muestra**: acuerdo amplio. **6 de 8** (ChatGPT, Grok, DeepSeek, Qwen, Kimi, implícito Gemini).
- **No usar dinero real / bloquear Kalshi hasta demostrar ventaja robusta**: acuerdo claro. **5 de 8** (ChatGPT, Gemini, Grok, DeepSeek, Kimi; Qwen y Llama no lo desarrollan, Kimi lo condiciona).
- **Añadir verificación de datos antes de aprobar estrategias**: acuerdo relevante. **4 de 8** (ChatGPT, DeepSeek, Qwen, implícito Grok por preregistro; los demás no lo enfatizan).
- **Reducir complejidad operativa por falta de tiempo de Julio**: acuerdo amplio. **5 de 8** (ChatGPT, Gemini, Grok, Qwen, DeepSeek).

2. **PROPUESTAS CONCRETAS útiles, priorizadas**
- **P1. Eliminar la escalera automática de riesgo 1%→5%**  
  - **ChatGPT**: bajar a **0,25% máx., nunca >0,50%**.  
  - **Grok / DeepSeek**: **1% fijo**, sin subir por rachas; DeepSeek añade **riesgo abierto total máx. 3%**.  
  - **Prioridad alta**: es la propuesta más repetida y accionable.
- **P2. Añadir frenos de caída / parada**  
  - **ChatGPT**: frenos en **-3%, -5%, -8%**.  
  - **Grok**: parar estrategia al **-8%** durante 30 días.  
  - **DeepSeek**: medir caída desde máximo; revisión al nivel de caída histórica y parada total a **1,5x** esa caída.  
  - **Prioridad alta**.
- **P3. Blindar el preregistro y la prueba fuera de muestra**  
  - **ChatGPT**: prueba OOS final **una sola vez por versión**, sin reutilizar el mismo tramo.  
  - **Grok**: reglas escritas y fechadas antes de probar; prohibido cambiarlas en OOS.  
  - **DeepSeek**: además registrar **costes, criterio y contador de variantes**.  
  - **Prioridad alta**.
- **P4. Endurecer el criterio de aprobación de estrategias**  
  - **ChatGPT**: exigir simultáneamente **rentabilidad neta positiva tras costes, menor caída que referencia, consistencia por subperiodos y simplicidad**.  
  - **DeepSeek**: añadir **costes duplicados, 2 de 3 subperiodos positivos, mínimo de operaciones o años**.  
  - **Prioridad alta**.
- **P5. Bloqueo por datos no verificados**  
  - **ChatGPT**: Trady solo simulación hasta verificar integridad y proceso de datos.  
  - **Qwen**: validar con **dos fuentes independientes**.  
  - **DeepSeek**: “puerta de datos” antes de proponer estrategias nuevas.  
  - **Prioridad alta**.
- **P6. Filtro de simplicidad operativa para Julio**  
  - **ChatGPT**: no más de **10 min/día**, sin vigilancia intradía continua.  
  - **Qwen**: menos de **5 min/día**.  
  - **Gemini**: reglas automáticas, sin decisiones manuales diarias.  
  - **Prioridad media-alta**.
- **P7. Bloquear Kalshi / mercados intradía cortos**  
  - **ChatGPT**: prohibido dinero real sin ventaja robusta neta.  
  - **Gemini**: suprimir foco en **15 minutos**; si sigue, solo diarios/semanales.  
  - **DeepSeek**: puerta específica para Kalshi con evidencia nueva suficiente.  
  - **Prioridad media-alta**.
- **P8. Congelación de reglas y diario obligatorio**  
  - **ChatGPT**: no cambiar reglas “en caliente” y registrar señales/decisiones.  
  - **DeepSeek**: diario antes y después de cada operación real.  
  - **Prioridad media**.
- **P9. Limitar número de estrategias activas**  
  - **Grok**: **máximo 3 estrategias simultáneas**.  
  - **Gemini**: simplificar Trady a **una sola estrategia principal**.  
  - **Prioridad media**.
- **P10. Prioridad visual de riesgo / semáforo**  
  - **ChatGPT**: panel con riesgo arriba y estado **VERDE/AMARILLO/ROJO**.  
  - **Prioridad baja-media**, útil para ejecución.

3. **DESACUERDOS importantes**
- **Nivel correcto de riesgo por operación**:
  - **Muy conservador**: ChatGPT (**0,25%-0,50%**).
  - **Moderado**: Grok / DeepSeek (**1% fijo**).
  - **Más agresivo o manteniendo escalera**: Qwen (1% con posible 2%), Llama y Kimi mantienen escalera, Kimi incluso relaja caída.
- **Parada por pérdidas**:
  - **Más estricta**: ChatGPT (-3/-5/-8), Grok (-8).
  - **Más flexible**: Gemini (-10), Kimi (-15), Qwen la quitaría en simulación.
  - **DeepSeek** critica cortar a -10% si la propia estrategia ya mostró caídas históricas mayores.
- **Prueba fuera de muestra**:
  - **Una sola vez por versión**: ChatGPT, Grok, DeepSeek.
  - **Múltiples periodos OOS**: Qwen.
  - **Kimi propone reintentar con 2020-2026 si falla**, lo que va contra el espíritu de no reutilizar pruebas.
- **Kalshi**:
  - **Bloqueo casi total**: ChatGPT, Gemini, Grok, DeepSeek.
  - **No tan claro**: Qwen, Llama, Kimi dejan más abierta la puerta.
- **Consejo de IAs como revisor**:
  - **ChatGPT/Qwen/Kimi** lo refuerzan.
  - **DeepSeek** discrepa claramente: dice que revisar texto entre LLMs **no verifica datos**; hay que revisar **código y ficheros**.

4. **ALERTAS**
- **DeepSeek introduce muchos datos concretos no presentes en las demás opiniones del hilo** (ej. “media 200 tuvo -22,0%”, “16,6%/año”, “buy & hold -35,6%”, “48,3% de SÍ en 6.543 resultados”, “KXBTC15M”, “2 oct–9 dic”, reglas PDT/T+1, etc.). Pueden ser ciertos, pero **aquí no están verificables** y conviene tratarlos como datos no confirmados en este resumen.
- **Qwen también usa cifras concretas no verificables aquí** (“Sharpe 0.76”, “caída -35.6%”, periodos 2020-2025, umbrales 0.8 y -20%). **No inventar esas cifras en reglas finales sin comprobarlas**.
- **Gemini mete contexto personal no necesario** (“vive en Florida”), que no aporta a las reglas y puede ser irrelevante.
- **Llama y Kimi proponen relajar riesgo o mantener la escalera**, lo que choca con la mayoría y con el objetivo de “sobrevivir ganando”.
- **Kimi propone “si no cumple, se prueba con datos de 2020-2026”**: eso **favorece retocar hasta que salga**, justo lo que varios quieren evitar.
- **Promesa implícita a vigilar en varias opiniones**: ninguna regla garantiza “ganancias constantes” o evitar pérdidas grandes por completo; DeepSeek lo dice explícitamente y es una advertencia válida.
