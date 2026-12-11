"""Margen esperado por pedido de Kubbi Home (antes de gastos fijos e impuestos).
Uso: python3 ganancia.py --costo 14.32 --precio 29.99 --comision 0.08 --marketing 0.10
Modelo: en un pedido devuelto/reembolsado se pierde el ingreso y el costo del producto
(CJ no lo devuelve), y TikTok se queda el 20% de su comisión (máx. $5).
"""
import argparse

p = argparse.ArgumentParser()
p.add_argument("--costo", type=float, required=True, help="costo del producto en CJ")
p.add_argument("--envio", type=float, default=0.0, help="envío que cobra CJ")
p.add_argument("--precio", type=float, required=True, help="precio de venta en TikTok (sin impuesto)")
p.add_argument("--comision", type=float, required=True, help="comisión de TikTok (0.08 = 8%%)")
p.add_argument("--fijo", type=float, default=0.30, help="cargo fijo por pedido; 0.30 por seguridad (sin confirmar en 2026)")
p.add_argument("--marketing", type=float, default=0.10, help="afiliados/anuncios/cupones, fracción del precio")
p.add_argument("--devolucion", type=float, default=0.05, help="tasa de devoluciones/reembolsos (0.05 = 5%%)")
p.add_argument("--reclamos", type=float, default=0.01, help="contracargos y pedidos perdidos, fracción del precio")
p.add_argument("--meta", type=float, default=0.25, help="margen mínimo (política de Julio)")
a = p.parse_args()


def calcular(precio):
    r = a.devolucion
    ingreso = precio * (1 - r)
    comision = ingreso * a.comision + r * min(precio * a.comision * 0.2, 5) + a.fijo
    marketing = ingreso * a.marketing
    reclamos = precio * a.reclamos
    costo = a.costo + a.envio
    margen = ingreso - costo - comision - marketing - reclamos
    return ingreso, costo, comision, marketing, reclamos, margen


ingreso, costo, comision, marketing, reclamos, margen = calcular(a.precio)
pct = margen / a.precio
minimo = a.costo
while calcular(minimo)[5] / minimo < a.meta and minimo < 10000:
    minimo += 0.01
print(f"Precio de venta:        ${a.precio:.2f}")
print(f"Ingreso esperado:       ${ingreso:.2f}  (descontando {a.devolucion:.0%} de devoluciones)")
print(f"Costo CJ + envío:       ${costo:.2f}")
print(f"Comisiones TikTok:      ${comision:.2f}")
print(f"Marketing:              ${marketing:.2f}")
print(f"Reclamos/perdidos:      ${reclamos:.2f}")
print(f"Margen por pedido:      ${margen:.2f}  ({pct:.0%})  antes de gastos fijos e impuestos")
print(f"Precio mínimo para {a.meta:.0%}: ${minimo:.2f}")
print("Decisión:", "SUBIR" if pct >= a.meta else "NO SUBIR a ese precio")
