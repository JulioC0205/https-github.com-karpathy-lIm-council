#!/usr/bin/env python3
"""Doctor de conexiones: prueba cada IA del consejo y explica qué falla.

Uso: python3 council/doctor.py [--json]
"""
import argparse
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proveedores import DIAGNOSTICO, PROVEEDORES, Fallo, llamar  # noqa: E402


def revisar(nombre):
    try:
        texto, modelo = llamar(nombre, [{"role": "user", "content": "Responde solo: OK"}], timeout=60)
        return {"ia": nombre, "estado": "ok", "modelo": modelo, "respuesta": texto.strip()[:40]}
    except Fallo as f:
        motivo = DIAGNOSTICO.get(f.codigo, "Error de red o respuesta inesperada.")
        return {"ia": nombre, "estado": "falla", "codigo": f.codigo, "motivo": motivo, "detalle": f.detalle[:200]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    with ThreadPoolExecutor() as ex:
        res = list(ex.map(revisar, PROVEEDORES))
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return
    for r in res:
        if r["estado"] == "ok":
            print(f"✅ {r['ia']:<12} funciona con {r['modelo']}")
        elif r["codigo"] == 402:
            print(f"⏸️  {r['ia']:<12} en espera: sin saldo (entra sola al consejo cuando tenga saldo)")
        else:
            print(f"❌ {r['ia']:<12} [{r['codigo']}] {r['motivo']}")
    print(f"\n{sum(r['estado'] == 'ok' for r in res)} de {len(res)} IAs disponibles.")


if __name__ == "__main__":
    main()
