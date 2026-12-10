#!/usr/bin/env python3
"""Genera el informe PDF de market-sages (en español) a partir de un JSON.

Uso:
  python3 informe_pdf.py datos.json salida.pdf

Formato del JSON:
{
  "ticker": "NVDA", "empresa": "Nvidia", "fecha": "2026-12-10",
  "datos": [{"dato": "Precio", "valor": "$140.20", "fuente": "Yahoo Finance", "url": "https://..."}],
  "sabios": [{"nombre": "Warren Buffett", "senal": "A FAVOR|ESPERA|EN CONTRA",
              "confianza": 70, "razon": "texto corto"}],
  "riesgos": "texto", "conclusion": "texto"
}
"""
import json
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

COLOR = {"A FAVOR": colors.HexColor("#1e8e3e"), "ESPERA": colors.HexColor("#b07d00"),
         "EN CONTRA": colors.HexColor("#c5221f")}


def p(texto, estilo):
    return Paragraph(escape(str(texto)).replace("\n", "<br/>"), estilo)


def main(entrada, salida):
    with open(entrada, encoding="utf-8") as f:
        d = json.load(f)
    st = getSampleStyleSheet()
    normal = ParagraphStyle("n", parent=st["Normal"], fontSize=9.5, leading=12.5)
    h1, h2 = st["Title"], st["Heading2"]
    out = []

    out.append(p(f"Análisis de {d.get('empresa', '')} ({d['ticker']})", h1))
    out.append(p(f"Fecha: {d.get('fecha', '')}  ·  Análisis educativo, no es asesoría financiera.", normal))
    out.append(Spacer(1, 10))

    sabios = d.get("sabios", [])
    cuenta = {k: sum(1 for s in sabios if s.get("senal") == k) for k in COLOR}
    out.append(p("Votos: " + "  ·  ".join(f"{k}: {v}" for k, v in cuenta.items()), h2))
    out.append(p(d.get("conclusion", ""), normal))
    out.append(Spacer(1, 10))

    out.append(p("Lo que dijo cada sabio", h2))
    filas = [[p("Sabio", normal), p("Voto", normal), p("Confianza", normal), p("Por qué", normal)]]
    estilos = [("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
               ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eeeeee")),
               ("VALIGN", (0, 0), (-1, -1), "TOP")]
    for i, s in enumerate(sabios, start=1):
        filas.append([p(s.get("nombre", ""), normal), p(s.get("senal", ""), normal),
                      p(f"{s.get('confianza', '')}%", normal), p(s.get("razon", ""), normal)])
        c = COLOR.get(s.get("senal"))
        if c:
            estilos.append(("TEXTCOLOR", (1, i), (1, i), c))
    t = Table(filas, colWidths=[1.3 * inch, 0.9 * inch, 0.8 * inch, 4.0 * inch], repeatRows=1)
    t.setStyle(TableStyle(estilos))
    out.append(t)
    out.append(Spacer(1, 10))

    if d.get("riesgos"):
        out.append(p("Riesgos", h2))
        out.append(p(d["riesgos"], normal))
        out.append(Spacer(1, 10))

    out.append(p("Cada número y su fuente", h2))
    filas = [[p("Dato", normal), p("Valor", normal), p("Fuente", normal)]]
    for x in d.get("datos", []):
        fuente = escape(str(x.get("fuente", "")))
        if x.get("url"):
            fuente += "<br/>" + escape(str(x["url"]))
        filas.append([p(x.get("dato", ""), normal), p(x.get("valor", ""), normal),
                      Paragraph(fuente, normal)])
    t = Table(filas, colWidths=[1.6 * inch, 1.4 * inch, 4.0 * inch], repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                           ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eeeeee")),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    out.append(t)
    out.append(Spacer(1, 12))
    out.append(p("No son los inversionistas reales: son sus métodos publicados aplicados por una IA. "
                 "Los datos pueden tener errores; revíselos en la fuente antes de decidir.", normal))

    SimpleDocTemplate(salida, pagesize=letter, leftMargin=0.6 * inch, rightMargin=0.6 * inch,
                      topMargin=0.6 * inch, bottomMargin=0.6 * inch,
                      title=f"Análisis {d['ticker']}").build(out)
    print(salida)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: python3 informe_pdf.py datos.json salida.pdf")
    main(sys.argv[1], sys.argv[2])
