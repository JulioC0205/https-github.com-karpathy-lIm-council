# Skills: Instagram Agent + Day Trader

Dos skills de Claude que funcionan por separado o juntas.

| Skill | Carpeta | Para qué |
|---|---|---|
| `instagram-agent` | `.claude/skills/instagram-agent/` | Captions, hashtags, carruseles, guiones de Reels, calendario de contenido, respuestas a comentarios y análisis de métricas. |
| `day-trader` | `.claude/skills/day-trader/` | Plan pre-mercado, tamaño de posición, reglas de riesgo, revisión de setups y diario de trading. No ejecuta órdenes ni da señales. |

## Integración

Si quieres publicar sobre tu trading, `day-trader` pasa a `instagram-agent` con reglas de contenido seguro: solo contenido educativo, nada de ganancias prometidas ni señales, y siempre con aviso de riesgo.

## Calculadora de posición

```bash
python3 .claude/skills/day-trader/scripts/position_size.py --cuenta 10000 --riesgo 1 --entrada 50.20 --stop 49.80 --objetivo 51.00
```

## Instalación

- **Claude Code (este proyecto):** ya están integradas en `.claude/skills/`. Al abrir el repo con Claude Code se cargan solas; úsalas con `/day-trader` o `/instagram-agent`, o simplemente pide lo que necesites.
- **Claude Code (todos tus proyectos):** copia cada carpeta de `.claude/skills/` en `~/.claude/skills/`.
- **Claude.ai:** comprime cada carpeta en un `.zip` y súbela en Ajustes → Capacidades → Skills.

> Contenido educativo. No es asesoría financiera. Operar conlleva riesgo de pérdida.
