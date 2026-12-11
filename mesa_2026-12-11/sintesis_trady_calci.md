# Síntesis: Revisión de Trady y Calci
IAs que opinaron: 7 de 8 (sin respuesta: Perplexity)

1. **CONSENSO**
- **Trady: aprobado solo con condiciones / para papel, no listo para real todavía** (**7 de 8**: ChatGPT, Gemini, Grok, DeepSeek, Qwen, Kimi, Llama).  
  - Motivos repetidos: falta cerrar/validar datos reales; una sola prueba OOS no basta; prioridad = reducir drawdown, no “ganancias constantes”.
- **Calci: no aprobado para operar ahora** (**8 de 8**).  
  - Motivos repetidos: no hay ventaja robusta; el mejor resultado (+0,14¢ en NO min 5) está cerca de cero/ruido; comisiones y spread se comen cualquier señal.
- **KXBTC15M / mercados de 15 min de Bitcoin: mala idea como foco actual** (**6 de 8**: ChatGPT, Gemini, Grok, DeepSeek, Qwen, Kimi).
- **Hace falta más validación fuera de muestra / walk-forward** (**6 de 8**: ChatGPT, Gemini, Grok, DeepSeek, Qwen, Kimi).
- **La escalera de riesgo 1%-5% es demasiado agresiva o compleja para empezar** (**4 de 8**: ChatGPT, Gemini, DeepSeek, Qwen).
- **No prometer “ganancias constantes”** (**4 de 8**: Grok, DeepSeek, Llama, Kimi; ChatGPT también lo sugiere al priorizar drawdown y estabilidad).

2. **PROPUESTAS CONCRETAS útiles, priorizadas**
- **(Prioridad 1) Cerrar validación de datos reales antes de avanzar**  
  - **ChatGPT**: checklist de datos (fuente, ajustes por splits/dividendos, calendario, no look-ahead, costos/slippage).  
  - **DeepSeek**: comparar SIP vs IEX en 20 sesiones y documentar criterio de aceptación.  
  - **Gemini**: no atascarse; para diario/swing usar cierres diarios consolidados.
- **(Prioridad 2) Trady: probar primero pocas estrategias defensivas y simples**
  - **ChatGPT**:
    - MA200 + filtro de volatilidad corta.
    - Breakout 63/21 + filtro MA200.
    - Nasdaq / bonos / cash con filtro MA200.
  - **DeepSeek**:
    - MA200 con banda de histéresis (1,01 / 0,99).
    - Momentum 12-1 mensual.
    - Volatilidad objetivo con tope y corte si vol > 30%.
  - **Grok**: quedarse con MA200 y Tortugas 55/20, ya probadas OOS.
- **(Prioridad 3) Cambiar el criterio de aprobación**
  - **ChatGPT**: primero drawdown objetivo, luego retorno, luego estabilidad; apto para papel si DD OOS <= 15%-20%, Sharpe >= 0,7, mayoría de subperiodos positivos.  
  - **DeepSeek**: Sharpe mayor **y** caída menor **y** funcionar en al menos 2 de 3 subperiodos **y** mejora de Sharpe > 0,10.
- **(Prioridad 4) Paper trading corto con protocolo simple**
  - **ChatGPT**: 4-8 semanas de diario sin errores antes de real.  
  - **Gemini**: 30 días en papel con bitácora.  
  - **Qwen**: 3 meses mínimo con reglas fijas.  
  - **Grok**: primer mes solo papel.
- **(Prioridad 5) Empezar real con muy poco y una sola estrategia/instrumento**
  - **ChatGPT**: real pequeño con riesgo 0,25%-0,5%.  
  - **Gemini**: $100-$250 reales.  
  - **Grok**: segundo mes máximo $100 real si el papel mantiene caída <8%.  
  - **DeepSeek**: un solo ETF mientras el capital sea pequeño.
- **(Prioridad 6) Regla explícita de “no operar” en Calci**
  - **ChatGPT**: si EV neto <= 0 o depende de una sola semana, no operar.  
  - **DeepSeek**: si no hay modelo de probabilidad propio, no hay operación.  
  - **Qwen**: no operar ni en papel hasta ver >+1¢ por dólar en múltiples períodos.
- **(Prioridad 7) Si se sigue investigando Calci, salir de BTC 15 min**
  - **Gemini**: probar eventos macro (FOMC/CPI) comparando Kalshi vs FedWatch.  
  - **ChatGPT**: probar solo hipótesis básicas con edge mínimo (desvío >= 4 pp, celdas con >=300 observaciones, buckets de precio, etc.).  
  - **DeepSeek**: abandonar KXBTC15M como objetivo.
- **(Prioridad 8) Simplificar operación para Julio**
  - **Gemini**: alerta diaria de “1 clic” (“comprar” / “no hacer nada”).  
  - **ChatGPT / Grok**: hoja de 1 página con horario, señal, contingencias y registro.

3. **DESACUERDOS importantes**
- **Si Trady ya merece “sí” o solo “sí parcial”**  
  - Más favorables: **Gemini, Qwen, Kimi**.  
  - Más cautos: **ChatGPT, Grok, DeepSeek**.
- **Qué estrategias mantener como foco**
  - **Grok**: solo MA200 y Tortugas 55/20.  
  - **ChatGPT / DeepSeek**: añadir nuevas variantes defensivas simples.  
  - **Qwen**: incluso defiende gestión de volatilidad como aprobada.
- **Nivel de riesgo inicial**
  - **Gemini**: 1%-2% máx por trade.  
  - **ChatGPT**: 0,5%-1% en papel; 0,25%-0,5% real.  
  - **Qwen** menciona mantener escalera 1%-5% en una estrategia de Calci, chocando con otros.
- **Duración de la fase papel**
  - Va de **30 días** (Gemini) a **3 meses o 100 operaciones** (DeepSeek/Qwen).

4. **ALERTAS**
- **Qwen** dice “revisión conjunta… coordinado por Claude” y “Última revisión: 11 dic 2026” sin que eso conste en las opiniones base del usuario: **parece añadido/inventado**.
- **Grok** propone “walk-forward adicional 2027 en adelante”: **imposible/inconsistente** con el marco temporal dado si esos datos no existen aún.
- **Qwen** afirma que “gestión de volatilidad” supera buy & hold; eso **choca** con otras opiniones (ChatGPT/Grok) que dicen que mejora Sharpe pero no drawdown suficiente o que fue peor/igual.
- **Kimi** propone estrategia de valor por **P/E histórico**; no queda claro en el material que esos datos existan en el stack actual, así que **no está tan “lista para aplicar”** como otras.
- **Llama** es demasiado genérica: no aporta revisión específica de Trady/Calci ni reglas aplicables.
