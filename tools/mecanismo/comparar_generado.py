"""Compara un listado generado contra el escrito a mano, y mide la pérdida.

Qué compara: cada `.md` de un directorio de generación contra el de
`docs/indice/` con el mismo nombre. Clasifica **cada línea** del archivo a mano:

  - `fila`      : una fila de tabla, o su encabezado. Es lo que la fuente lleva.
  - `titulo`    : un `#`. La fuente lleva el título de cada sección.
  - `prosa`     : todo lo demás (el encabezado con la fecha, las reglas de
                  lectura, "lo que este borrador no sabe"). **La fuente no lo
                  lleva.**

Y después mide, sobre las líneas `fila` y `titulo`: cuántas vuelven **idénticas**
del viaje `.md` -> TOML -> `.md`, y cuáles no.

Para qué se escribió (delamor, 13 nov 2026): *"la fuente única símil la Config
se adoptará luego de que el mecanismo esté probado. Sugiero hacer pruebas de
generación de textos comparados con los actuales"*. Esta es esa prueba. Lo que
no vuelve igual, y la proporción de prosa, es **lo que la fuente no puede
llevar**: el dato con el que se decide si se adopta.

Qué NO compara (M.M.): si el texto generado se lee bien; si una fila dice la
verdad; el orden de las secciones (lo respeta la fuente, no se verifica acá); y
nada de la prosa, más que contarla.

Uso:
    python3 tools/mecanismo/comparar_generado.py process/generacion_listados_<ts>
Sale con 1 si alguna línea de tabla o de título no volvió idéntica; con 0 si
todas volvieron.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
A_MANO = RAIZ / "docs" / "indice"
SEPARADOR = re.compile(r"^\|[\s:\-|]+\|$")


def clasificar(linea: str) -> str:
    if linea.startswith("#"):
        return "titulo"
    if linea.startswith("|"):
        return "separador" if SEPARADOR.match(linea) else "fila"
    if not linea.strip():
        return "vacia"
    return "prosa"


def comparar(generado: Path) -> int:
    faltantes = 0
    print(f"{'archivo':38} {'filas':>6} {'titulos':>8} {'prosa':>6} "
          f"{'vueltas':>8} {'PERDIDAS':>9}")
    detalle: list[tuple[str, str, str]] = []
    for gen in sorted(generado.glob("*.md")):
        mano = A_MANO / gen.name
        if not mano.exists():
            print(f"{gen.name:38}  no hay a mano con ese nombre")
            continue
        lineas_mano = mano.read_text(encoding="utf-8").splitlines()
        lineas_gen = set(gen.read_text(encoding="utf-8").splitlines())
        cuenta = {"fila": 0, "titulo": 0, "prosa": 0, "vueltas": 0,
                  "perdidas": 0}
        for linea in lineas_mano:
            clase = clasificar(linea)
            if clase in ("vacia", "separador"):
                continue
            cuenta[clase] += 1
            if clase == "prosa":
                continue
            if linea in lineas_gen:
                cuenta["vueltas"] += 1
            else:
                cuenta["perdidas"] += 1
                faltantes += 1
                detalle.append((gen.name, clase, linea))
        print(f"{gen.name:38} {cuenta['fila']:6} {cuenta['titulo']:8} "
              f"{cuenta['prosa']:6} {cuenta['vueltas']:8} {cuenta['perdidas']:9}")
    if detalle:
        print("\nLO QUE NO VOLVIÓ IGUAL (muestra y se detiene):")
        for nombre, clase, linea in detalle:
            corte = linea if len(linea) <= 120 else linea[:117] + "…"
            print(f"  {nombre} [{clase}] {corte}")
    else:
        print("\nTodas las filas y los títulos volvieron idénticos. "
              "Lo que no compara, en el docstring (M.M.).")
    return 1 if faltantes else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("generado", type=Path)
    args = ap.parse_args()
    d = args.generado if args.generado.is_absolute() else RAIZ / args.generado
    if not d.is_dir():
        print(f"no es un directorio: {d}")
        return 2
    return comparar(d)


if __name__ == "__main__":
    sys.exit(main())
