# Proyectos de Julio (resumen verificado por Claude, 11 dic 2026)
Julio vive en Florida (West Palm Beach), no es técnico, poco tiempo. Objetivo declarado: "sobrevivir ganando": ganancias constantes aunque sean pequeñas, sin pérdidas grandes.

## Trady (repo trading-simulacion) — bolsa, solo simulación
- Simulador PaperEngine en Python: acciones USD, cantidades enteras, sin órdenes externas. 240 pruebas aprobadas.
- Plan de 10 pasos; aceptados 1 y 2; paso 3 (datos reales íntegros: Alpaca SIP vs IEX) atascado por verificación de datos.
- Límites: capital ficticio $250, reserva mínima $150, exposición máx $100, compra máx $10, pérdida diaria $5.
- Además, "trading_simple": backtest con datos FRED del Nasdaq-100.
- Resultados (diseño 1990-2018, prueba 2019-2026 una sola vez, coste 0,10% por cambio, señal en t, posición en t+1):
  PRUEBA 2019-2026: Comprar y mantener 20.1%/año, caída máx -35.6%, Sharpe 0.76 ($1000->$4249).
  Media 200 sesiones (aprobada) 16.6%/año, caída -22.0%, Sharpe 0.80 ($3360).
  Gestión por volatilidad (Moreira-Muir) 17.7%/año, caída -27.4%, Sharpe 0.82 ($3621).
  Tortugas 55/20: 12.1%/año, caída -12.0%, Sharpe 0.78 ($2463).
  Paridad acciones+bono 4.8%, caída -21.8% (rechazada). Paridad+filtro 200: 4.2% (rechazada).
- Cuenta de práctica: 12 carteras de $10.000 desde 7 dic 2026 (estrategias propuestas por ChatGPT, Gemini, Claude, Perplexity, Grok + referencias). Hoy Nasdaq-100 26.691 bajo su media de 200 (28.179) => regla de media 200 en efectivo.
- Descartado antes por el consejo: predicciones a corto plazo, patrones gráficos, copiar carteras 13F, conectar brókers.

## Calci (repo kalshi-simulacion) — Kalshi (mercados de predicción), solo simulación
- Agente con captura por WebSocket oficial, walk-forward, revisión de riesgo, vigilante, cuarentena de datos; paso 3 también abierto.
- Datos: 6.543 resultados reales de mercados "Bitcoin sube o baja en 15 minutos" (KXBTC15M), 2 oct - 9 dic 2026. Salió SÍ 48,3%.
- Prueba con 874 apuestas a precios reales, resultado por $1 apostado incluida comisión:
  SÍ al min 1: -3,98¢; SÍ min 5: -4,73¢; SÍ min 10: -3,10¢; NO min 1: -1,00¢; NO min 5: +0,14¢; NO min 10: -0,66¢.
  Conclusión: ninguna regla sencilla gana; NO al min 5 está en cero estadístico.

## Reglas actuales
- Riesgo por operación: escalera 1% -> 5% (sube un escalón por cada +5% de ganancia; vuelve a 1% si la cuenta cae 3%).
- Parada total si la cuenta pierde 10%; se revisa desde cero.
- Antes de operar se calcula la pérdida posible. Ningún programa compra ni apuesta con dinero real; Julio decide y opera.
- Preregistro: reglas escritas antes de probar; prueba fuera de muestra una sola vez; criterio de "pasa": Sharpe mayor y caída menor que comprar y mantener.
- Consejo de IAs: toda respuesta con datos pasa por revisión de las IAs antes de enviarse a Julio.
- Tienda: publicidad máx $1/día y solo con aprobación de Julio.

## Paneles existentes
- Panel JC: panel web oscuro (azul noche, bordes dorados) con mascota JC (moneda que habla con voz). Pestañas: Inicio (cuenta, riesgo, señal Nasdaq vs media 200, gráfico), Bolsa (12 carteras, histórico, escalera de riesgo), Kalshi (resultados por regla), Etsy (3 productos imprimibles: etiquetas especias $3,99, etiquetas mudanza+inventario $5,49, inventario nevera $3,49; sin publicar), Reglas, Equipo de IAs.
- Panel Kubbi Home: panel de la tienda de hogar (dropshipping con CJ / Etsy), más una muestra de la tienda.

## Agentes externos (skills)
- day-trader: plan pre-mercado, tamaño de posición, stop/take profit, diario; no ejecuta órdenes.
- agente "Trading Multiplataforma" (de ChatGPT): ideas de Tortugas, paridad de riesgo, multi-mercado.
- agente-finanzas (deudas, Chase, crédito), agente-correo (Gmail), agente-empleo, instagram-agent.
