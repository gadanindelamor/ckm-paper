"""Marca los .py que escriben o borran al importarse — el patrón de P23.

Qué compara: el AST de cada .py, a nivel de módulo (lo que corre con un
`import`, es decir todo lo que no está dentro de un `def`, un `class` ni un
`if __name__ == "__main__":`). Marca:
  - ESCRIBE  : `open(..., "w"/"a"/"x")`, `Path.write_text`, `write_bytes`,
               `json.dump`, `savefig`, `to_csv`, `np.save*`, `shutil.copy*`,
               `os.makedirs`, `mkdir`;
  - BORRA    : `os.remove`, `os.unlink`, `shutil.rmtree`, `Path.unlink`;
  - CORRE    : llamadas a nivel de módulo que no son de las anteriores (por
               ejemplo `main()`), que es lo que hace que importar ejecute;
  - RUTA_FIJA: una cadena literal con `/` y extensión que aparece a nivel de
               módulo, para ver cuáles escriben sin pasar por `state_dir`
               (P29).

Por qué existe: `CLAUDE.md` dice que a pytest no se le pasa `iap_chatroom/tests/`
ni los sueltos de `experiments/` porque son drivers con código a nivel de
módulo, y que importarlos los ejecuta —y algunos escriben y borran. Eso se
aprendió rompiendo cuatro archivos de `process/experiments/` el 9 nov 2026
(P23). Este script lo mide en vez de recordarlo.

*Corregido el 14 nov 2026 (paso 8 de `TASK_mecanismo_v1`): `copy`, `copy2`,
`copytree`, `rename`, `replace`, `save` y `remove` ya **no** cuentan sueltos,
sólo calificados por su módulo (`shutil.copy`, `os.remove`). `W.copy()` copia en
memoria y `lista.remove(x)` saca un elemento: ninguno toca el disco.
`experiments/exp_monitor_trajectory.py` salía `ESCRIBE: copy()` por un
`W_base.copy()`. **El hallazgo no cambia** —ese archivo borra con
`shutil.rmtree` y lo declara en su propio docstring—, cambia la razón. El conteo
sigue en 3 de 88.*

Qué NO compara (M.M.): lo que un driver escribe cuando se lo corre a propósito
(sólo mira el import); la escritura indirecta (una función importada de otro
módulo que escribe al llamarse a nivel de módulo se ve como CORRE, no como
ESCRIBE); `subprocess`; y si la ruta fija apunta a algo que ya existe.

Reutilizable: sí. Antes de ampliar `testpaths`, y para el glosario de scripts.
Uso:
    python3 tools/verify/detectar_escritura_al_importar.py [dir_o_archivo ...]
Sale con 1 si encontró al menos un ESCRIBE o un BORRA; con 0 si no.
"""

from __future__ import annotations

import argparse
import ast
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

ESCRITURA = {"write_text", "write_bytes", "dump", "savefig", "to_csv",
             "savez", "savez_compressed", "makedirs", "mkdir",
             "touch", "writelines", "write"}
# Los que escriben **sólo calificados por su módulo**: `W.copy()` copia una
# matriz en memoria, `shutil.copy(a, b)` escribe un archivo. Separado el 14 nov
# 2026, en el paso 8 de `TASK_mecanismo_v1`: `experiments/exp_monitor_trajectory.py`
# salía `ESCRIBE: copy()` por un `W_base.copy()`. **El hallazgo no cambia** —ese
# archivo borra de verdad, con `shutil.rmtree`, y lo declara en su propio
# docstring—, lo que cambia es la razón que se daba. El conteo de "escriben o
# borran al importarse" sigue en 3.
ESCRITURA_CALIFICADA = {"copy", "copy2", "copytree", "rename", "replace", "save"}
MODULOS_QUE_ESCRIBEN = {"shutil", "os", "np", "numpy", "path", "Path", "plt"}
BORRADO = {"unlink", "rmtree", "rmdir"}
# `remove` también necesita su módulo: `lista.remove(x)` saca un elemento.
BORRADO_CALIFICADO = {"remove"}
RUTA = re.compile(r"^[\w./_\-]+\.(py|json|jsonl|csv|txt|md|png|log)$")
# El preámbulo de `sys.path` y las llamadas puras no son "correr algo": sin
# esta lista, los 54 .py de experiments/ salían todos marcados CORRE por
# `Path().resolve()` y `sys.path.insert` (medido el 13 nov 2026).
BENIGNOS = {"Path", "str", "int", "float", "len", "print", "resolve", "insert",
            "append", "parent", "parents", "compile", "enumerate", "dict",
            "list", "set", "tuple", "sorted", "range", "getenv", "environ",
            "get", "dirname", "abspath", "join", "exists", "is_dir",
            "is_file", "format", "upper", "lower", "strip", "split",
            "defaultdict", "namedtuple", "dataclass", "field", "TypeVar",
            "Enum", "auto", "partial", "lru_cache", "getLogger",
            "basicConfig", "ArgumentParser", "exit", "count", "add_argument"}


def _nombre(nodo: ast.AST) -> str:
    if isinstance(nodo, ast.Attribute):
        return nodo.attr
    if isinstance(nodo, ast.Name):
        return nodo.id
    return ""


def _modo_de_open(llamada: ast.Call) -> str | None:
    if _nombre(llamada.func) != "open":
        return None
    modo = ""
    if len(llamada.args) > 1 and isinstance(llamada.args[1], ast.Constant):
        modo = str(llamada.args[1].value)
    for kw in llamada.keywords:
        if kw.arg == "mode" and isinstance(kw.value, ast.Constant):
            modo = str(kw.value.value)
    return modo or "r"


def _cuerpo_de_modulo(arbol: ast.Module) -> list[ast.stmt]:
    """Lo que corre con un import: sin def, sin class, sin bloque __main__."""
    fuera: list[ast.stmt] = []
    pila = list(arbol.body)
    while pila:
        nodo = pila.pop()
        if isinstance(nodo, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        if isinstance(nodo, ast.If) and ast.unparse(nodo.test).startswith("__name__"):
            continue
        fuera.append(nodo)
        for hijo in ast.iter_child_nodes(nodo):
            if isinstance(hijo, ast.stmt):
                pila.append(hijo)
    return fuera


def analizar(py: Path) -> dict[str, list[str]]:
    try:
        arbol = ast.parse(py.read_text(encoding="utf-8", errors="replace"))
    except SyntaxError as e:
        return {"NO_PARSEA": [str(e)]}
    marcas: dict[str, list[str]] = {}
    for nodo in _cuerpo_de_modulo(arbol):
        for sub in ast.walk(nodo):
            if isinstance(sub, ast.Call):
                nombre = _nombre(sub.func)
                modo = _modo_de_open(sub)
                if modo is not None:
                    if any(c in modo for c in "wax+"):
                        marcas.setdefault("ESCRIBE", []).append(f"open(…, {modo!r})")
                elif nombre in BORRADO:
                    marcas.setdefault("BORRA", []).append(f"{nombre}()")
                elif nombre in ESCRITURA:
                    marcas.setdefault("ESCRIBE", []).append(f"{nombre}()")
                elif nombre in (ESCRITURA_CALIFICADA | BORRADO_CALIFICADO):
                    cal = (sub.func.value.id
                           if isinstance(sub.func, ast.Attribute)
                           and isinstance(sub.func.value, ast.Name) else "")
                    if cal in MODULOS_QUE_ESCRIBEN:
                        clave = ("BORRA" if nombre in BORRADO_CALIFICADO
                                 else "ESCRIBE")
                        marcas.setdefault(clave, []).append(f"{cal}.{nombre}()")
                    else:
                        marcas.setdefault("CORRE", []).append(f"{nombre}()")
                elif nombre and nombre not in BENIGNOS:
                    marcas.setdefault("CORRE", []).append(f"{nombre}()")
            elif isinstance(sub, ast.Constant) and isinstance(sub.value, str):
                if "/" in sub.value and RUTA.match(sub.value):
                    marcas.setdefault("RUTA_FIJA", []).append(sub.value)
    return marcas


def recorrer(objetivos: list[Path]) -> int:
    pys: list[Path] = []
    for o in objetivos:
        if o.is_dir():
            pys += [p for p in sorted(o.rglob("*.py"))
                    if "__pycache__" not in p.parts]
        elif o.suffix == ".py":
            pys.append(o)
    peligrosos = 0
    for py in pys:
        marcas = analizar(py)
        if not marcas or set(marcas) <= {"RUTA_FIJA"}:
            continue
        rel = py.relative_to(RAIZ) if RAIZ in py.parents or py.is_relative_to(RAIZ) else py
        etiquetas = [k for k in ("ESCRIBE", "BORRA", "CORRE", "NO_PARSEA") if k in marcas]
        if {"ESCRIBE", "BORRA"} & set(etiquetas):
            peligrosos += 1
        print(f"{'+'.join(etiquetas):22} {rel}")
        for k in etiquetas:
            muestra = sorted(set(marcas[k]))[:6]
            print(f"    {k}: {', '.join(muestra)}"
                  f"{' …' if len(set(marcas[k])) > 6 else ''}")
        if "RUTA_FIJA" in marcas:
            print(f"    RUTA_FIJA: {', '.join(sorted(set(marcas['RUTA_FIJA']))[:4])}")
    print(f"\n{len(pys)} .py mirados · {peligrosos} escriben o borran al importarse")
    if peligrosos == 0:
        print("Lo que no compara, en el docstring (M.M.).")
    return 1 if peligrosos else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("objetivos", nargs="*", default=["experiments", "iap_chatroom/tests"])
    args = ap.parse_args()
    objetivos = [Path(o) if Path(o).is_absolute() else RAIZ / o for o in args.objetivos]
    return recorrer(objetivos)


if __name__ == "__main__":
    sys.exit(main())
