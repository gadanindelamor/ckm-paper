"""Compara dos árboles de archivos por sha256, ruta por ruta.

Qué compara: el sha256 del contenido de cada archivo de A contra el de la misma
ruta relativa en B. Dice IGUAL, DISTINTO, SOLO_EN_A y SOLO_EN_B. No copia, no
mueve y no borra nada.

Para qué sirve acá: la comparación del histórico (textos 27–29), el freeze de
`process/` contra lo vivo, y la prueba en frío de la Fase D (un clon limpio
contra lo que se va a publicar).

Qué NO compara (M.M.): permisos, mtime, el contenido de un archivo contra lo
que un .md afirma de él, y nada de lo que no esté en los dos árboles con la
misma ruta relativa: un archivo movido sale como SOLO_EN_A más SOLO_EN_B, y
que sea el mismo archivo lo dice el sha, no este script.

Reutilizable: sí.
Uso:
    python3 tools/verify/comparar_arbol_sha256.py A B [--patron '*.py'] [--todo]
Sale con 1 si hay alguna diferencia; con 0 si los dos árboles coinciden.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

OMITIR = {"__pycache__", ".git", ".pytest_cache"}


def sha256_de(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for bloque in iter(lambda: f.read(1 << 16), b""):
            h.update(bloque)
    return h.hexdigest()


def relativos(raiz: Path, patron: str) -> dict[str, Path]:
    fuera: dict[str, Path] = {}
    for p in raiz.rglob(patron):
        if not p.is_file() or any(parte in OMITIR for parte in p.parts):
            continue
        fuera[str(p.relative_to(raiz))] = p
    return fuera


def comparar(a: Path, b: Path, patron: str, todo: bool) -> int:
    ra, rb = relativos(a, patron), relativos(b, patron)
    iguales = distintos = 0
    for rel in sorted(set(ra) | set(rb)):
        if rel in ra and rel in rb:
            if sha256_de(ra[rel]) == sha256_de(rb[rel]):
                iguales += 1
                if todo:
                    print(f"IGUAL      {rel}")
            else:
                distintos += 1
                print(f"DISTINTO   {rel}")
                print(f"           A {sha256_de(ra[rel])[:16]}  "
                      f"B {sha256_de(rb[rel])[:16]}")
        elif rel in ra:
            distintos += 1
            print(f"SOLO_EN_A  {rel}")
        else:
            distintos += 1
            print(f"SOLO_EN_B  {rel}")
    print(f"\nA = {a}\nB = {b}\npatrón = {patron}")
    print(f"{iguales} iguales · {distintos} diferencias")
    if distintos == 0:
        print("Lo que no compara, en el docstring (M.M.).")
    return 1 if distintos else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("a", type=Path)
    ap.add_argument("b", type=Path)
    ap.add_argument("--patron", default="*", help="glob, por ejemplo '*.py'")
    ap.add_argument("--todo", action="store_true", help="listar también los iguales")
    args = ap.parse_args()
    for d in (args.a, args.b):
        if not d.is_dir():
            print(f"no es un directorio: {d}")
            return 2
    return comparar(args.a, args.b, args.patron, args.todo)


if __name__ == "__main__":
    sys.exit(main())
