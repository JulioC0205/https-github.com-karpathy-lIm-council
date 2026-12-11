# Ronda 2026-12-11 de la fábrica de estrategias (solo simulación)
Agentes que propusieron: 5 de 6. Estrategias válidas probadas en diseño: 15. Preregistradas: 6.

Comprar y mantener 2019-hoy: 19.5% anual, caída -35.6%, Sharpe 0.736.

| Estrategia | Agente | Diseño Sharpe | Prueba anual | Prueba caída | Prueba Sharpe | Pasa |
|---|---|---|---|---|---|---|
| Tendencia con reentrada en sobreventa | Qwen | 0.596 | 7.2% | -16.5% | 0.371 | ❌ |
| Tendencia con media móvil | Llama | 0.589 | 17.0% | -28.0% | 0.715 | ❌ |
| Momentum de serie temporal | Kimi | 0.576 | 12.3% | -33.1% | 0.527 | ❌ |
| Momentum de serie temporal | Llama | 0.576 | 12.3% | -33.1% | 0.527 | ❌ |
| Momentum con filtro de volatilidad baja | Qwen | 0.507 | 10.2% | -16.6% | 0.581 | ❌ |
| Momentum 12 meses con confirmación de cruce | DeepSeek | 0.486 | 11.0% | -18.4% | 0.58 | ❌ |

## Agente escéptico (Grok)
**Análisis escéptico:**

Se probaron 15 estrategias en diseño y solo 6 aparecen. Eso indica sobreajuste fuerte: se buscaron combinaciones hasta encontrar las que parecían buenas en la muestra de entrenamiento. Todas fallan en la prueba (out-of-sample), con rentabilidades y Sharpe claramente peores.

Varias estrategias generan 500-691 cambios (ej. “Tendencia con reentrada” y “Momentum con filtro de volatilidad”). En cuenta real, los costes de transacción las destrozarían. Además, dos estrategias son idénticas (momentum 252 días), lo que sugiere cherry-picking.

Ninguna muestra robustez. Los periodos favorables (probablemente alcistas largos) inflan los resultados de diseño. La base ya tiene una caída del -35 %, y las estrategias no mejoran consistentemente ese riesgo.

**Conclusión:** Ninguna merece pasar a cuenta de práctica. Todas parecen producto de optimización excesiva y suerte en el periodo de prueba.
