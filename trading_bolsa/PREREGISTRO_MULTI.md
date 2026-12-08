# Preregistro — ideas del agente "Trading Multiplataforma" de ChatGPT (escrito ANTES de ejecutar, 8 dic. 2026)
Revisado por el consejo (ChatGPT y Gemini; Perplexity y Grok sin saldo). Mismo método que PREREGISTRO.md:
datos FRED, diseño 1990-2018, prueba 2019-2026 una sola vez, señal en t y posición desde t+1, coste 0,10 % por cambio.
Estrategias nuevas (fijas, sin optimizar):
 T  Tortugas (Turtle, sistema 2): entra si el cierre supera el máximo de 55 sesiones; sale si cae bajo el mínimo de 20.
 P  Paridad de riesgo simple (Dalio/AQR): NASDAQ100 + bono del Tesoro a 10 años (rentabilidad aproximada con DGS10,
    duración 8). Pesos inversos a la volatilidad de 63 sesiones, suman 100 %, sin apalancamiento.
 PF Paridad + filtro de 200 sesiones: como P, pero la parte de acciones pasa a efectivo si el índice está bajo su media 200.
Criterio de "pasa": igual que antes (Sharpe mayor que B y caída máxima menor que B en la prueba).
Lo descartado por el consejo: predicciones a corto plazo, patrones gráficos, copiar carteras 13F, conectar brókers.
