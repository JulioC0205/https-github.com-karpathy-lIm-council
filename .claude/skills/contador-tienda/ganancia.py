"""Calcula la ganancia de un producto de Kubbi Home. Uso:
python3 ganancia.py --costo 14.32 --envio 0 --precio 29.99 --comision 0.08 [--fijo 0.30]
"""
import argparse

p = argparse.ArgumentParser()
p.add_argument("--costo", type=float, required=True, help="costo del producto en CJ")
p.add_argument("--envio", type=float, default=0.0, help="envío que cobra CJ")
p.add_argument("--precio", type=float, required=True, help="precio de venta en TikTok")
p.add_argument("--comision", type=float, required=True, help="comisión de TikTok (0.08 = 8%%), verificada")
p.add_argument("--fijo", type=float, default=0.0, help="cargo fijo por pedido, si existe")
p.add_argument("--marketing", type=float, default=0.0, help="afiliados/anuncios/cupones como fracción del precio (0.10 = 10%%)")
p.add_argument("--devolucion", type=float, default=0.05, help="tasa de devoluciones esperada (0.05 = 5%%); se pierde el costo del producto")
p.add_argument("--meta", type=float, default=0.25, help="ganancia mínima deseada (0.25 = 25%%)")
a = p.parse_args()

comision = a.precio * a.comision + a.fijo
marketing = a.precio * a.marketing
reserva = a.devolucion * (a.costo + a.envio + min(a.precio * a.comision * 0.2, 5))
ganancia = a.precio - a.costo - a.envio - comision - marketing - reserva
margen = ganancia / a.precio
minimo = (a.costo + a.envio + a.fijo + reserva) / (1 - a.comision - a.marketing - a.meta)
print(f"Precio de venta:  ${a.precio:.2f}")
print(f"Costo + envío:    ${a.costo + a.envio:.2f}")
print(f"Comisión TikTok:  ${comision:.2f}")
print(f"Marketing:        ${marketing:.2f}")
print(f"Reserva devolución:${reserva:.2f}")
print(f"Margen por pedido:    ${ganancia:.2f}  ({margen:.0%})")
print("(Antes de gastos fijos e impuestos sobre la ganancia)")
print(f"Precio mínimo para {a.meta:.0%}: ${minimo:.2f}")
print("Decisión:", "SUBIR" if margen >= a.meta else "NO SUBIR a ese precio")
