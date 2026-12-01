"""Migración de una sola vez: las tablas de los listados a mano -> `fuente/*.toml`.

Qué hace: lee los `.md` de `docs/indice/` escritos a mano, parsea **sus tablas**
(no su prosa) y escribe un `fuente/<nombre>.toml` con una entrada por fila, más
el encabezado de columnas de cada tabla y los títulos de sección. No toca los
`.md`.

Por qué existe y por qué es de una sola vez: si la fuente única se adopta, los
listados ya escritos tienen que entrar a ella sin transcribirlos a mano. Este
script es esa migración. Después de corrida, la fuente se edita y los `.md` se
generan; este script no vuelve a correr (y si vuelve a correr, pisa la fuente
con lo que diga el `.md`, que sería al revés).

**Lo que este script hace posible medir, y es para lo que se escribió** (delamor,
13 nov 2026: *"sugiero hacer pruebas de generación de textos comparados con los
actuales"*): el viaje `.md` -> TOML -> `.md`. Lo que no vuelve igual es lo que la
fuente **no puede llevar**. Esa pérdida es el dato de la prueba, no un defecto
a tapar.

Qué NO hace (M.M.): no parsea la prosa, ni los bloques `>`; no entiende una
tabla con celdas que lleven `|` escapado; no valida que una fila diga la verdad;
y no decide nada sobre adoptar la fuente — eso es de delamor, y queda después de
que el mecanismo esté probado (su decisión del 13 nov).

Uso:
    python3 tools/mecanismo/bootstrap_md_a_fuente.py
Sale con 0 si escribió los TOML; con 1 si algún `.md` no tenía tablas.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DESTINO = RAIZ / "fuente"

LISTADOS = {
    "codigos": "docs/indice/GLOSARIO_codigos_v1.md",
    "objetos": "docs/indice/GLOSARIO_terminos_objetos_v1.md",
    "frentes": "docs/indice/FRENTES_v1.md",
}

SEPARADOR = re.compile(r"^\|[\s:\-|]+\|$")


def celdas(linea: str) -> list[str]:
    """Las celdas de una fila, partiendo sólo por los `|` **sin escapar**.

    El `|` dentro de una celda va escapado (`\\|`), que es lo que el markdown
    pide y lo que la DEFS ya hace. Sin esta distinción, la fila de `ε`
    —`2·N·u·max_i Σ_j \\|W_ij\\|`— se partía en 7 columnas en vez de 6
    (medido el 13 nov 2026, en la prueba de generación).
    """
    cuerpo = linea.strip()
    cuerpo = cuerpo[1:] if cuerpo.startswith("|") else cuerpo
    cuerpo = cuerpo[:-1] if cuerpo.endswith("|") and not cuerpo.endswith("\\|") \
        else cuerpo
    return [c.strip().replace("\x00", "\\|")
            for c in cuerpo.replace("\\|", "\x00").split("|")]


def toml_str(s: str) -> str:
    """Una cadena TOML literal multilínea no admite `'''`; se usa la basica."""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def parsear(md: Path) -> list[dict]:
    """Las tablas del .md, en orden, cada una con su sección y su encabezado."""
    tablas: list[dict] = []
    seccion = ""
    actual: dict | None = None
    for linea in md.read_text(encoding="utf-8").splitlines():
        if linea.startswith("#"):
            seccion = linea.lstrip("#").strip()
            actual = None
            continue
        if linea.startswith("|") and not SEPARADOR.match(linea):
            if actual is None:
                actual = {"seccion": seccion, "columnas": celdas(linea),
                          "filas": []}
                tablas.append(actual)
            else:
                actual["filas"].append(celdas(linea))
        elif not linea.startswith("|"):
            actual = None
    return tablas


def escribir(nombre: str, md_rel: str, tablas: list[dict]) -> Path:
    salida = DESTINO / f"{nombre}.toml"
    partes = [
        f"# fuente/{nombre}.toml — migrado de {md_rel} por",
        "# tools/mecanismo/bootstrap_md_a_fuente.py. Una entrada por fila de tabla.",
        "# La prosa del .md NO está acá: queda a mano (ver el reporte de la prueba).",
        "",
        f'origen = "{md_rel}"',
        "",
    ]
    for t in tablas:
        partes.append("[[tabla]]")
        partes.append(f"seccion = {toml_str(t['seccion'])}")
        partes.append("columnas = [" + ", ".join(toml_str(c) for c in t["columnas"]) + "]")
        for fila in t["filas"]:
            partes.append("  [[tabla.fila]]")
            partes.append("  celdas = ["
                          + ", ".join(toml_str(c) for c in fila) + "]")
        partes.append("")
    salida.write_text("\n".join(partes) + "\n", encoding="utf-8")
    return salida


def main() -> int:
    DESTINO.mkdir(exist_ok=True)
    falto = 0
    for nombre, rel in LISTADOS.items():
        tablas = parsear(RAIZ / rel)
        if not tablas:
            print(f"SIN TABLAS  {rel}")
            falto = 1
            continue
        salida = escribir(nombre, rel, tablas)
        filas = sum(len(t["filas"]) for t in tablas)
        print(f"{salida.relative_to(RAIZ)}  <-  {rel}  "
              f"({len(tablas)} tablas, {filas} filas)")
    return falto


if __name__ == "__main__":
    sys.exit(main())
