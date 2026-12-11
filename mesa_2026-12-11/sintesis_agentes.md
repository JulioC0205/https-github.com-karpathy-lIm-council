# Síntesis: Mejora de los agentes externos
IAs que opinaron: 7 de 8 (sin respuesta: Perplexity)

1. **CONSENSO (mayoría)**
- **Convertir los agentes de mercado en filtros/revisores de riesgo y evidencia, no generadores de señales**: lo apoyan **5 de 9** (ChatGPT, DeepSeek, Qwen, Gemini, en parte Grok al endurecer filtros).
- **Endurecer `day-trader` con más restricciones y menos discrecionalidad**: **7 de 9** (ChatGPT, Gemini, Grok, DeepSeek, Qwen, Kimi, parcialmente Llama).
- **Si faltan datos, no evaluar / no inventar**: **4 de 9** lo dicen explícitamente (ChatGPT, DeepSeek, Kimi, Qwen).
- **Kalshi / predicción BTC 15 min: parar o poner en cuarentena porque no hay ventaja demostrada**: **4 de 9** (ChatGPT, Gemini, DeepSeek, Qwen).
- **Priorizar protección de capital, comisiones/costes y drawdown sobre “buscar la jugada”**: **5 de 9** (ChatGPT, Gemini, Grok, DeepSeek, Qwen).
- **`agente-correo`: triage agresivo de banco/deuda/empleo/vivienda y protección anti-phishing**: **6 de 9** (ChatGPT, Gemini, Grok, DeepSeek, Qwen, Llama).
- **`agente-empleo`: filtrar estafas y priorizar encaje real con Julio**: **7 de 9** (ChatGPT, Gemini, Grok, DeepSeek, Qwen, Llama, Kimi).
- **`agente-finanzas`: priorizar sobregiros/intereses/cargos antes que consejos generales**: **6 de 9** (ChatGPT, Gemini, Grok, DeepSeek, Qwen, Llama).
- **`instagram-agent`: evitar humo/resultados sin contexto y simplificar contenido**: **6 de 9** (ChatGPT, Gemini, Grok, DeepSeek, Qwen, Kimi).

2. **PROPUESTAS CONCRETAS útiles, priorizadas**
- **[Alta] Añadir un bloque común a todos los agentes** *(ChatGPT, DeepSeek)*:
  - prioridad: proteger capital / evitar errores / simplificar;
  - no inventar datos;
  - formato fijo de salida;
  - máximo 1–3 acciones concretas.
- **[Alta] Reescribir `day-trader` como revisor de riesgo/simulación** *(ChatGPT, DeepSeek, Gemini)*:
  - no evaluar setups si faltan datos críticos;
  - “sin precio, sin análisis”;
  - salida tipo: `No operar / Operar solo en simulación / Setup incompleto / Setup cumple / Setup rompe`.
- **[Alta] Resolver incoherencias de riesgo en `day-trader`** *(DeepSeek, Grok)*:
  - alinear límites diarios y por operación;
  - usar una sola fuente de verdad para riesgo;
  - Grok añade verificar límite diario de **$5** de Trady antes de calcular tamaño.
- **[Alta] Poner en cuarentena Kalshi/BTC 15m** *(Gemini, DeepSeek, ChatGPT)*:
  - estado por defecto: sin ventaja demostrada / no operar;
  - exigir EV explícito, precio, comisión y benchmark “no hacer nada”.
- **[Alta] Añadir preregistro y prueba fuera de muestra** *(DeepSeek, ChatGPT, Grok)*:
  - hipótesis escrita antes de probar;
  - costes incluidos;
  - fuera de muestra una sola vez.
- **[Media] Crear lista de “descartadas” para no reproponer ideas rechazadas sin hipótesis nueva** *(DeepSeek)*.
- **[Media] `Trading Multiplataforma`: exigir comparación contra benchmark real y penalizar complejidad** *(ChatGPT, Grok, DeepSeek)*:
  - buy&hold / media 200 / efectivo;
  - no proponer mercados nuevos sin ventaja demostrada.
- **[Media] `agente-finanzas`: ordenar salidas por urgencia económica** *(ChatGPT, DeepSeek, Gemini, Grok)*:
  - primero sobregiros/cargos/intereses altos;
  - máximo 3 acciones;
  - no mostrar datos sensibles.
- **[Media] `agente-correo`: no archivar/mover sin revisar el hilo completo** *(ChatGPT)* y
  **pedir confirmación antes de borrar en masa** *(Grok)*.
- **[Media] `agente-correo`: anti-phishing duro y verificación de dominio real** *(DeepSeek, Qwen)*.
- **[Media] `agente-empleo`: pipeline/tabla de seguimiento + filtro antiestafa** *(ChatGPT, DeepSeek, Gemini, Qwen)*.
- **[Media] `instagram-agent`: prohibir capturas triunfalistas o resultados sin contexto** *(ChatGPT, Gemini, Grok, DeepSeek)*.
- **[Baja] `agente-correo`: resumen diario único a hora fija** *(Gemini: 6 PM)*.
- **[Baja] `agente-finanzas`: detector de suscripciones pequeñas/recurrentes** *(Gemini, Qwen)*.

3. **DESACUERDOS importantes**
- **Eliminar el intradía vs restringirlo**:
  - **Eliminar/reconvertir casi por completo**: Gemini, DeepSeek, ChatGPT.
  - **Mantenerlo con filtros técnicos**: Grok, Qwen, Kimi, Llama.
- **Uso de volumen / VWAP / indicadores intradía**:
  - **Quitar por defecto si no hay dato**: ChatGPT.
  - **Exigir confirmación de volumen**: Qwen.
- **Relación riesgo/beneficio mínima 1:2**:
  - **Mantener como veto o referencia fuerte**: ChatGPT.
  - **Quitar como regla fija**: DeepSeek, Qwen, Kimi.
- **Promediar a la baja**:
  - **ChatGPT lo veta implícitamente al endurecer riesgo/disciplina**.
  - **Qwen propone permitirlo con reglas claras**, lo que choca con el tono general de máxima contención.
- **Instagram de trading**:
  - **Prohibir contenido de trading personal**: Gemini.
  - **Permitirlo solo con etiqueta SIMULACIÓN / disclaimer / contexto**: Grok, DeepSeek, Qwen.
- **Expandir búsqueda de empleo**:
  - **Más foco y filtrado**: ChatGPT, Gemini, Grok.
  - **Ampliar fuentes de búsqueda**: Llama.

4. **ALERTAS**
- **Gemini**: afirma “**el 90%+ de los minoristas intradía pierde dinero**” y da cifras concretas de Nasdaq (**26.691 vs 28.179**) y de Kalshi (**874 pruebas**, **+0,14¢**). Pueden ser correctas, pero **en estas opiniones no aporta fuente**; hay que tratarlas como datos no verificados aquí.
- **Grok**: menciona reglas fijas como “**Julio ya tiene reglas fijas de 1 %**”, “capital ≤ **$100** por posición”, “coste mínimo **0,10 %**”, sin justificar aquí su origen.
- **Qwen**:
  - propone una regla concreta para Kalshi (“apostar al lado menos popular si la brecha es >7 puntos”): **es una estrategia nueva, no respaldada por evidencia en las opiniones**.
  - propone permitir **promediar a la baja** con condiciones: **riesgo alto** y contrario al enfoque de contención de la mayoría.
  - menciona usar **Google Maps API** “si se permite”: depende de infraestructura no confirmada.
- **Llama**: sugiere “integración con calendario”, “monitoreo de crédito” e “integración con otros agentes” sin detallar limitaciones; **puede implicar capacidades no disponibles**.
- **Kimi**: añade reglas intradía (no primeros 15 min / no últimos 30) y campos de sesgo/volatilidad **sin justificar por evidencia previa**.
