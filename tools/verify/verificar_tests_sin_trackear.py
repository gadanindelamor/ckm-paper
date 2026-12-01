"""Marca los tests que **leen** un archivo que no está trackeado.

Es la **comparación 9** de `docs/tasks/MECANISMO_texto34.md` §5, y el **paso 3**
de `docs/tasks/TASK_mecanismo_v1.md`. Escrita el 14 nov 2026 por Code.

Qué compara: cada **literal con forma de ruta** que aparece en los `.py` de
`tests/`, contra `git ls-files` y contra el filesystem. Clases:

  - TRACKEADO    : la ruta está en el índice de git. Es lo esperado. Una
                   **carpeta** cuenta como trackeada si tiene adentro algo
                   trackeado: `git ls-files` lista archivos y nunca carpetas, y
                   sin esa distinción `docs/opus` salía como hallazgo (los 6 de
                   la primera corrida eran eso);
  - SIN_TRACKEAR : el archivo **existe en esta máquina y no está en git**.
                   **Es el hallazgo**, y el único que hace salir con 1: el test
                   pasa acá y no puede pasar en un clon limpio;
  - AUSENTE      : el literal no existe en ninguna parte. Se lista y **no se
                   cuenta**: casi siempre es un nombre que el test arma en
                   tiempo de corrida (`tmp_path / "x.json"`), o un archivo que
                   el test crea él mismo, o una ruta que el test afirma que
                   **no** existe. El script no puede distinguirlos;
  - ESCRITURA    : el literal está dentro de una llamada que escribe
                   (`write_text`, `json.dump`, `mkdir`, `open(..., "w")`). No
                   es "leer algo que no está", y la suite ya tiene su guarda en
                   `tests/conftest.py`. Se lista aparte.

De qué texto salió: `P23` del otro lado. El 9 nov 2026 cuatro archivos de
`process/experiments/` se pisaron porque un driver **escribía** con ruta fija
—eso lo mide `detectar_escritura_al_importar.py`—. Esta comparación es la otra
mitad: **no el que escribe, el que depende.** Seis tests de
`test_seleccionar_contra_la_relajacion.py` quedaron en "NO MEDIDO" porque el
corpus del que dependían ya no era el que habían medido.

**Lo esperado hoy es cero** (MECANISMO §11, paso 3). Desde el camino A de
delamor (11 nov) *"archivo que se genera se trackea"*, y al cerrar el 13 nov no
quedaba nada sin trackear. Un cero acá **es** el resultado medido, no la
ausencia de medición: lo que lo sostiene es el control plantado.

Qué NO compara (M.M.):
  - lo que el test arma en tiempo de corrida: `Path(os.environ[...])`, un
    `tmp_path / nombre`, un `glob`. Nada de eso es un literal, y por eso no se
    ve. **Es la grieta de este script**;
  - si el archivo trackeado **es el mismo** que el test midió: eso es `P23`
    mismo, y lo dice el sha, no el índice de git;
  - si el test **usa** de verdad lo que nombra: un literal en un comentario de
    cadena o en un mensaje de error cuenta igual;
  - si el `.gitignore` deja afuera ese archivo **a propósito** (`.env`, los
    caches): sale SIN_TRACKEAR y la razón está en `CLAUDE.md`. Ese
    discernimiento es del lector;
  - lo que pasa fuera de `tests/`: a pytest no se le pasa nada más
    (`CLAUDE.md`), y los drivers son otra comparación.

Reutilizable: sí. Antes de cada push y antes de un tag (§7).
Uso:
    python3 tools/verify/verificar_tests_sin_trackear.py
    python3 tools/verify/verificar_tests_sin_trackear.py tests/test_coco.py
    python3 tools/verify/verificar_tests_sin_trackear.py --ausentes   # listarlas
Sale con 1 si encontró al menos un SIN_TRACKEAR; con 0 si no.
"""

from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

# Un literal con forma de ruta: o trae carpeta, o trae una extensión conocida.
EXT = r"(?:py|md|json|jsonl|csv|txt|log|toml|ini|cfg|yaml|yml|png|pkl|npy|sh|example)"
CON_CARPETA = re.compile(rf"^[\w.][\w./_\-]*/[\w._\-]+(?:\.{EXT})?$")
SOLO_NOMBRE = re.compile(rf"^[\w._\-]+\.{EXT}$")

# Llamadas que escriben: el literal que cae adentro no es "leer algo que falta".
ESCRIBEN = {"write_text", "write_bytes", "dump", "mkdir", "makedirs", "touch",
            "savefig", "to_csv", "save", "savez", "unlink", "rmtree", "remove",
            "copy", "copy2", "copytree", "rename", "replace", "set_state_dir"}


def trackeados() -> set[str]:
    salida = subprocess.run(["git", "ls-files", "-z"], cwd=RAIZ,
                            capture_output=True, text=True, check=True)
    return {p for p in salida.stdout.split("\0") if p}


def literales(path: Path) -> list[tuple[int, str, str]]:
    """Los literales con forma de ruta: `(línea, literal, cómo se usa)`.

    `cómo se usa` es el nombre de la llamada que lo contiene, cuando se puede
    saber; `-` cuando el literal está suelto.
    """
    try:
        arbol = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (OSError, SyntaxError) as e:
        print(f"NO PUDE LEER  {path}: {e}")
        return []

    uso: dict[int, str] = {}        # id(nodo constante) -> nombre de la llamada
    for nodo in ast.walk(arbol):
        if not isinstance(nodo, ast.Call):
            continue
        func = nodo.func
        nombre = (func.attr if isinstance(func, ast.Attribute)
                  else func.id if isinstance(func, ast.Name) else "-")
        modo_w = any(isinstance(a, ast.Constant) and isinstance(a.value, str)
                     and set(a.value) & {"w", "a", "x"}
                     for a in nodo.args[1:2])
        if nombre == "open" and modo_w:
            nombre = "open(w)"
        for hijo in ast.walk(nodo):
            if isinstance(hijo, ast.Constant) and isinstance(hijo.value, str):
                uso.setdefault(id(hijo), nombre)

    fuera: list[tuple[int, str, str]] = []
    for nodo in ast.walk(arbol):
        if not (isinstance(nodo, ast.Constant) and isinstance(nodo.value, str)):
            continue
        s = nodo.value.strip()
        if not s or len(s) > 200 or " " in s:
            continue
        if not (CON_CARPETA.match(s) or SOLO_NOMBRE.match(s)):
            continue
        fuera.append((nodo.lineno, s, uso.get(id(nodo), "-")))
    return fuera


def verificar(paths: list[Path], mostrar_ausentes: bool = False) -> int:
    indice = trackeados()
    sin_trackear: list[tuple[str, int, str, str]] = []
    ausentes: list[tuple[str, int, str, str]] = []
    escritura = 0
    trackeado = 0

    for path in paths:
        try:
            rel_test = str(path.relative_to(RAIZ))
        except ValueError:
            rel_test = str(path)
        for linea, literal, como in literales(path):
            if como in ESCRIBEN or como == "open(w)":
                escritura += 1
                continue
            destino = RAIZ / literal
            if literal in indice:
                trackeado += 1
            elif destino.is_dir():
                # `git ls-files` lista archivos, nunca carpetas: una carpeta
                # está "en git" si tiene adentro algo trackeado. Sin esta
                # rama, `docs/opus` salía SIN_TRACKEAR y era falso positivo
                # (6 de 6 en la primera corrida, 14 nov 2026).
                prefijo = literal.rstrip("/") + "/"
                if any(r.startswith(prefijo) for r in indice):
                    trackeado += 1
                else:
                    sin_trackear.append((rel_test, linea, literal, como))
            elif destino.exists():
                sin_trackear.append((rel_test, linea, literal, como))
            else:
                ausentes.append((rel_test, linea, literal, como))

    for test, linea, literal, como in sin_trackear:
        print(f"SIN_TRACKEAR  {test}:{linea}  `{literal}`  (uso: {como})")
        print("              existe en esta máquina y no está en git: "
              "en un clon limpio este test no puede pasar")

    if mostrar_ausentes:
        print(f"\nAUSENTES — {len(ausentes)} literales que no existen en ninguna "
              f"parte. No se cuentan: casi siempre son nombres que el test arma "
              f"en la corrida, o que el test crea él mismo (M.M.):")
        for test, linea, literal, como in ausentes:
            print(f"  {test}:{linea}  `{literal}`  (uso: {como})")

    print(f"\n{trackeado + len(sin_trackear) + len(ausentes)} literales con forma "
          f"de ruta en {len(paths)} archivo(s) · {len(sin_trackear)} SIN_TRACKEAR · "
          f"{trackeado} TRACKEADO · {len(ausentes)} AUSENTE (no se cuentan) · "
          f"{escritura} de escritura (no son de acá)")
    if not sin_trackear:
        print("Ningún SIN_TRACKEAR. Lo que no compara, en el docstring (M.M.).")
    return 1 if sin_trackear else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archivos", nargs="*",
                    help=".py a verificar (default: todo tests/)")
    ap.add_argument("--ausentes", action="store_true",
                    help="listar también los literales que no existen")
    args = ap.parse_args()
    if args.archivos:
        paths = [Path(a) if Path(a).is_absolute() else RAIZ / a
                 for a in args.archivos]
    else:
        paths = sorted((RAIZ / "tests").rglob("test_*.py"))
        paths += [p for p in [RAIZ / "tests" / "conftest.py"] if p.exists()]
    return verificar(paths, mostrar_ausentes=args.ausentes)


if __name__ == "__main__":
    sys.exit(main())
