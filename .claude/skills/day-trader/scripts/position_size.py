#!/usr/bin/env python3
"""Calcula el tamaño de posición según el riesgo por operación.

Ejemplo:
    python3 position_size.py --cuenta 10000 --riesgo 1 --entrada 50.20 --stop 49.80 --objetivo 51.00
    python3 position_size.py --cuenta 2000 --entrada 50.20 --stop 49.80 --comision 0.01 --deslizamiento 0.02 --lote 0.001

Revisado por el consejo de IAs (OpenAI, Gemini) con síntesis de Claude.
"""
import argparse
import math
import sys

RIESGO_ALTO = 5.0  # % por operación a partir del cual se exige confirmación


def _finito_positivo(nombre, valor, permitir_cero=False):
    if not math.isfinite(valor):
        raise ValueError(f"{nombre} debe ser un número válido (no NaN ni infinito)")
    if valor < 0 or (valor == 0 and not permitir_cero):
        raise ValueError(f"{nombre} debe ser mayor que 0")


def calcular(cuenta, riesgo_pct, entrada, stop, objetivo=None, multiplicador=1.0,
             comision=0.0, deslizamiento=0.0, lote=1.0, acepto_riesgo_alto=False):
    """comision: coste ida y vuelta por unidad. deslizamiento: precio en contra por lado.
    lote: tamaño mínimo negociable (1 = acciones enteras; 0.001 = fracciones)."""
    for nombre, v in (("cuenta", cuenta), ("riesgo", riesgo_pct), ("entrada", entrada),
                      ("stop", stop), ("multiplicador", multiplicador), ("lote", lote)):
        _finito_positivo(nombre, v)
    for nombre, v in (("comision", comision), ("deslizamiento", deslizamiento)):
        _finito_positivo(nombre, v, permitir_cero=True)
    if objetivo is not None:
        _finito_positivo("objetivo", objetivo)
    if riesgo_pct > 100:
        raise ValueError("el riesgo no puede superar el 100 % de la cuenta")
    if riesgo_pct > RIESGO_ALTO and not acepto_riesgo_alto:
        raise ValueError(f"arriesgar más del {RIESGO_ALTO:g} % por operación es muy peligroso; "
                         "si de verdad quieres hacerlo, añade --acepto-riesgo-alto")
    if entrada == stop:
        raise ValueError("la entrada y el stop no pueden ser iguales")

    direccion = "LARGO" if stop < entrada else "CORTO"
    riesgo_dinero = cuenta * riesgo_pct / 100
    # Pérdida real por unidad si salta el stop: distancia + deslizamiento en entrada y salida + comisión.
    riesgo_por_unidad = (abs(entrada - stop) + 2 * deslizamiento) * multiplicador + comision
    lotes = math.floor(round(riesgo_dinero / riesgo_por_unidad / lote, 9))
    unidades = round(lotes * lote, 9)
    if unidades == int(unidades):
        unidades = int(unidades)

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
        beneficio_por_unidad = (abs(objetivo - entrada) - 2 * deslizamiento) * multiplicador - comision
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
    p.add_argument("--comision", type=float, default=0.0, help="Comisión ida y vuelta por unidad")
    p.add_argument("--deslizamiento", type=float, default=0.0, help="Deslizamiento estimado por lado (en precio)")
    p.add_argument("--lote", type=float, default=1.0, help="Tamaño mínimo (1 = acciones enteras)")
    p.add_argument("--acepto-riesgo-alto", action="store_true", help=argparse.SUPPRESS)
    a = p.parse_args()

    try:
        r = calcular(a.cuenta, a.riesgo, a.entrada, a.stop, a.objetivo, a.multiplicador,
                     a.comision, a.deslizamiento, a.lote, a.acepto_riesgo_alto)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"Dirección:          {r['direccion']}")
    print(f"Riesgo máximo:      ${r['riesgo_maximo']:,.2f} ({a.riesgo:g}%)")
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
        print("AVISO: con este riesgo no alcanza ni para 1 lote; el stop está demasiado lejos o la cuenta es pequeña")
    if a.riesgo > 1:
        print("AVISO: arriesgas más del 1% por operación")
    if r["capital_expuesto"] > a.cuenta:
        print("AVISO: el capital expuesto supera la cuenta (requiere margen/apalancamiento)")
    if a.comision == 0 and a.deslizamiento == 0:
        print("NOTA: no incluiste comisiones ni deslizamiento; la pérdida real puede ser algo mayor")
    print("NOTA: un hueco (gap) de precio puede saltar el stop. Herramienta educativa, no asesoría financiera.")


if __name__ == "__main__":
    main()
