#!/usr/bin/env python3
"""Calcula el tamaño de posición según el riesgo por operación.

Ejemplo:
    python3 position_size.py --cuenta 10000 --riesgo 1 --entrada 50.20 --stop 49.80 --objetivo 51.00
"""
import argparse
import math
import sys


def calcular(cuenta, riesgo_pct, entrada, stop, objetivo=None, multiplicador=1.0):
    if cuenta <= 0 or riesgo_pct <= 0 or multiplicador <= 0:
        raise ValueError("cuenta, riesgo y multiplicador deben ser mayores que 0")
    if entrada == stop:
        raise ValueError("la entrada y el stop no pueden ser iguales")

    direccion = "LARGO" if stop < entrada else "CORTO"
    riesgo_dinero = cuenta * riesgo_pct / 100
    riesgo_por_unidad = abs(entrada - stop) * multiplicador
    unidades = math.floor(round(riesgo_dinero / riesgo_por_unidad, 9))

    res = {
        "direccion": direccion,
        "riesgo_maximo": riesgo_dinero,
        "riesgo_por_unidad": riesgo_por_unidad,
        "unidades": unidades,
        "riesgo_real": unidades * riesgo_por_unidad,
        "capital_expuesto": unidades * entrada * multiplicador,
        "rb": None,
        "beneficio_objetivo": None,
    }

    if objetivo is not None:
        if (direccion == "LARGO" and objetivo <= entrada) or (direccion == "CORTO" and objetivo >= entrada):
            raise ValueError("el objetivo está del lado equivocado de la entrada")
        beneficio_por_unidad = abs(objetivo - entrada) * multiplicador
        res["rb"] = round(beneficio_por_unidad / riesgo_por_unidad, 9)
        res["beneficio_objetivo"] = unidades * beneficio_por_unidad

    return res


def main():
    p = argparse.ArgumentParser(description="Tamaño de posición para day trading")
    p.add_argument("--cuenta", type=float, required=True, help="Capital de la cuenta")
    p.add_argument("--riesgo", type=float, default=1.0, help="%% de la cuenta a arriesgar (por defecto 1)")
    p.add_argument("--entrada", type=float, required=True)
    p.add_argument("--stop", type=float, required=True)
    p.add_argument("--objetivo", type=float)
    p.add_argument("--multiplicador", type=float, default=1.0, help="Valor por punto (futuros); por defecto 1")
    a = p.parse_args()

    try:
        r = calcular(a.cuenta, a.riesgo, a.entrada, a.stop, a.objetivo, a.multiplicador)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"Dirección:          {r['direccion']}")
    print(f"Riesgo máximo:      ${r['riesgo_maximo']:,.2f} ({a.riesgo}%)")
    print(f"Riesgo por unidad:  ${r['riesgo_por_unidad']:,.4f}")
    print(f"Unidades:           {r['unidades']}")
    print(f"Riesgo real:        ${r['riesgo_real']:,.2f}")
    print(f"Capital expuesto:   ${r['capital_expuesto']:,.2f}")
    if r["rb"] is not None:
        print(f"Beneficio objetivo: ${r['beneficio_objetivo']:,.2f}")
        print(f"Relación R:B:       1:{r['rb']:.2f}")
        if r["rb"] < 2:
            print("AVISO: la relación R:B es menor que 1:2")
    if r["unidades"] == 0:
        print("AVISO: con este riesgo no alcanza ni para 1 unidad; el stop está demasiado lejos o la cuenta es pequeña")
    if a.riesgo > 1:
        print("AVISO: arriesgas más del 1% por operación")
    if r["capital_expuesto"] > a.cuenta:
        print("AVISO: el capital expuesto supera la cuenta (requiere margen/apalancamiento)")


if __name__ == "__main__":
    main()
