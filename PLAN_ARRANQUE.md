# Plan de arranque — todo listo para empezar (11 dic 2026)

## Lo que quedó hecho hoy
1. **Equipo de IAs sincronizado** (`equipo.py`): 8 IAs responden: ChatGPT, Gemini, Grok, DeepSeek, Perplexity, Qwen, Llama y Kimi. Claude coordina. `consejo.py` ya revisa con las 8. Prueba: `python3 equipo.py --probar`.
2. **Revisión de Trady y Calci** por las 8 IAs (`mesa_2026-12-11/`): Trady aprobado solo para papel; Calci en cuarentena.
3. **Reglas v2** (`REGLAS.md`): sin escalera, riesgo fijo del 1 %, frenos en −5/−8/−10 %, criterio de aprobación más duro.
4. **Fábrica de estrategias** (`buscadores/`): 6 agentes proponen, el motor prueba con datos reales, Grok hace de escéptico. Ronda 1: 15 probadas, 0 aprobadas.
5. **Agentes mejorados** (`.claude/skills/`): reglas comunes y criterios nuevos en las 5 skills.
6. **Paneles rediseñados**: Panel JC (estado de hoy, semáforo, fábrica, lotería, reglas v2) y Panel Kubbi Home (publicidad, canales).
7. **Lotería** (`loteria/`): análisis de los sorteos oficiales y 5 combinaciones por juego.
8. **Empleo** (`empleo/`): 4 opciones verificadas y el plan para postular.

## Rutina diaria (máximo 10 minutos)
1. Abrir el Panel JC → mirar la franja **Estado de hoy** (semáforo, permiso, decisión).
2. Si la decisión cambia (Invertir ↔ Efectivo), anotarla en la cuenta de papel.
3. Viernes: `python3 buscadores/fabrica.py` para una ronda nueva de los agentes (o pídeselo a Claude).

## Antes de usar dinero real (REGLAS.md, punto 4)
- ~~8 semanas en papel~~ → **Julio fijó: dinero real a más tardar el 18 dic 2026** (ver `REGLAS.md` punto 4).
- Caída en papel menor del 8 %, una estrategia que cumpla el punto 3 y tu sí.
- Hoy ninguna estrategia lo cumple del todo: la media de 200 días aguanta el coste doble, pero gana solo en 1 de 3 subperíodos.
