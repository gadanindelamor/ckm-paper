"""Los `.py` que **escriben con ruta fija**, contra los que un vivo va a correr.

Es la **comparación 10** de `docs/tasks/MECANISMO_texto34.md` §5, y la mitad
medidora del **paso 9** de `docs/tasks/TASK_mecanismo_v1.md` (la otra mitad es
el gate, `iap_chatroom/gate_vivos.py`). Escrita el 14 nov 2026 por Code.

Qué compara: por cada `.py`, **cada llamada que escribe** y a dónde escribe.
Marca sólo la conjunción —**escribe** Y **a una ruta fija**—, que es el patrón
de `P23`:

  - `RUTA_FIJA` : la escritura va a un literal con carpeta
    (`"process/experiments/x_resultado.json"`), o a un nombre que en ese archivo
    quedó atado a un literal así. **Es el hallazgo**: dos corridas escriben
    encima la misma ruta y la segunda se lleva a la primera sin dejar registro;
  - `POR_RUN_PATH` : la escritura resuelve por `run_path()`, `state_dir`,
    `tmp_path`, `destino`, `salida` o un argumento. **No es un hallazgo**: la
    ruta la elige la corrida.

**Por qué la conjunción y no cada marca por su lado.** `detectar_escritura_al_importar.py`
(comparación 3) informa `ESCRIBE` y `RUTA_FIJA` como marcas **separadas**, y así
`services/node_extractor.py` sale con `RUTA_FIJA: docs/defs/DECLARACION_extraccion_W_v2.md`
— que es un archivo que **lee**, no uno que escribe. Para frenar un vivo eso no
alcanza: hay que ver que **esa** ruta sea el destino de **esa** escritura. Medido
el 14 nov 2026, al construir el gate.

De dónde sale: `P23`. El 9 nov 2026 cuatro archivos de `process/experiments/` se
pisaron porque dos drivers escribían con ruta fija y nadie los frenó. `MECANISMO
§6` lo dice así: *"la que falta: el gate. Antes de un vivo, la comparación 10: si
un driver que va a correr escribe con ruta fija y no pasa por `run_path()`, **el
vivo no arranca**. Eso es lo que hubiera evitado P23"*.

Qué NO compara (M.M.):
  - **si el archivo se va a correr**: eso lo sabe quien lanza el vivo, y por eso
    el gate recibe la lista. Acá se mide lo que se le pasa;
  - **la escritura indirecta**: si el driver llama a una función de otro módulo
    que escribe con ruta fija, no se ve. Sólo se mira el archivo que se pasa;
  - **si la ruta fija es inofensiva**: un `.md` de documentación escrito una vez
    no pisa ninguna corrida. El script lo marca igual y **se detiene**: el
    discernimiento es del lector, y para eso el gate se puede atravesar con una
    orden explícita;
  - **`subprocess`** y la escritura por biblioteca (`matplotlib` a un default).

Reutilizable: sí. **Antes de un vivo** (§7), y entera antes de un tag.
Uso:
    python3 tools/verify/verificar_gate_vivos.py                      # los drivers
    python3 tools/verify/verificar_gate_vivos.py iap_chatroom services
    python3 tools/verify/verificar_gate_vivos.py --por-run-path       # listar las OK
Sale con 1 si encontró alguna escritura con ruta fija; con 0 si no.
"""

from __future__ import annotations

import argparse
import ast
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

# Sin argumentos se miran los drivers: los que un vivo corre. `iap_chatroom/` y
# `services/` son biblioteca y se pasan aparte.
POR_DEFECTO = ("experiments", "iap_chatroom/tests")

# Una ruta fija: trae carpeta y extensión. Un basename suelto no afirma dónde
# escribe (la lección de `nombre_suelto`, 13 nov).
RUTA_FIJA = re.compile(r"^[\w.][\w./_\-]*/[\w._\-]+\.[A-Za-z0-9]{1,6}$")

# Lo que dice "la ruta la elige la corrida".
DE_LA_CORRIDA = {"run_path", "state_dir", "tmp_path", "destino", "salida",
                 "out_dir", "run_dir", "ruta", "path", "archivo", "storage_path"}

ESCRIBEN_SU_PRIMER_ARGUMENTO = {"savefig", "to_csv", "save", "savez",
                                "savez_compressed", "dump"}
ESCRIBEN_SOBRE_SI = {"write_text", "write_bytes", "writelines", "touch"}


def _de_la_corrida(nodo: ast.AST) -> bool:
    """`True` si lo que hay ahí es algo que **elige la corrida**.

    Un `run_path(...)`, un `state_dir`, un `tmp_path`, un argumento llamado
    `destino` o `salida`. La lista es de nombres, no de tipos: el AST no sabe
    de dónde viene un valor, y los nombres son la declaración que el código ya
    hace.
    """
    if isinstance(nodo, ast.Name):
        return nodo.id in DE_LA_CORRIDA
    if isinstance(nodo, ast.Attribute):
        return nodo.attr in DE_LA_CORRIDA
    if isinstance(nodo, ast.Call):
        f = nodo.func
        nombre = (f.attr if isinstance(f, ast.Attribute)
                  else f.id if isinstance(f, ast.Name) else "")
        return nombre in DE_LA_CORRIDA
    if isinstance(nodo, ast.BinOp):
        return _de_la_corrida(nodo.left)
    return False


def _literal(nodo: ast.AST, atados: dict[str, str]) -> str | None:
    """La ruta fija a la que apunta este nodo, o `None`.

    Resuelve tres formas: el literal pelado, `Path("literal")` y un nombre que
    en este archivo quedó atado a un literal. No resuelve `a + b` ni f-strings:
    una ruta armada no es fija, y si lo fuera el script no lo puede saber.
    """
    if isinstance(nodo, ast.Constant) and isinstance(nodo.value, str):
        return nodo.value if RUTA_FIJA.match(nodo.value) else None
    if isinstance(nodo, ast.Name):
        if nodo.id in DE_LA_CORRIDA:
            return None
        return atados.get(nodo.id)
    if isinstance(nodo, ast.Call):
        f = nodo.func
        nombre = (f.attr if isinstance(f, ast.Attribute)
                  else f.id if isinstance(f, ast.Name) else "")
        if nombre in DE_LA_CORRIDA:
            return None
        if nombre == "Path" and nodo.args:
            return _literal(nodo.args[0], atados)
    if isinstance(nodo, ast.Attribute):
        # `self.storage_path`, `algo.destino`: lo elige quien construye.
        if nodo.attr in DE_LA_CORRIDA:
            return None
    if isinstance(nodo, ast.BinOp):
        # `base / "process/experiments/x.json"`. Lo que decide es **el lado
        # izquierdo**: si la base la elige la corrida (`run_path`, `state_dir`,
        # `tmp_path`, `destino`…), la ruta no es fija. Si no, y la derecha es un
        # literal, **es fija**, aunque la base sea una variable: ésa es la forma
        # exacta de `P23` —`_REPO_ROOT / "process/experiments/x.json"`— y la
        # primera versión de este script no la veía. Un **falso negativo** acá
        # es P23 otra vez, así que el gate prefiere marcar de más: lo de más se
        # atraviesa con una orden explícita, y lo de menos se pisa en silencio.
        if _de_la_corrida(nodo.left):
            return None
        if (isinstance(nodo.right, ast.Constant)
                and isinstance(nodo.right.value, str)):
            izq = _literal(nodo.left, atados)
            base = izq or ast.unparse(nodo.left)
            return f"{base} / {nodo.right.value}"
        return _literal(nodo.left, atados)
    return None


def atados_de(arbol: ast.Module) -> dict[str, str]:
    """Los nombres que en este archivo quedan atados a una ruta fija."""
    fuera: dict[str, str] = {}
    for n in ast.walk(arbol):
        if isinstance(n, ast.Assign) and len(n.targets) == 1:
            blanco = n.targets[0]
            if isinstance(blanco, ast.Name):
                valor = _literal(n.value, {})
                if valor:
                    fuera[blanco.id] = valor
    return fuera


def escrituras(path: Path) -> tuple[list[tuple[int, str, str]], int]:
    """`(línea, llamada, ruta)` de cada escritura a ruta fija, y las que no."""
    try:
        arbol = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (OSError, SyntaxError) as e:
        print(f"NO PUDE LEER  {path}: {e}")
        return [], 0

    atados = atados_de(arbol)
    fijas: list[tuple[int, str, str]] = []
    de_la_corrida = 0

    for n in ast.walk(arbol):
        if not isinstance(n, ast.Call):
            continue
        f = n.func
        nombre = (f.attr if isinstance(f, ast.Attribute)
                  else f.id if isinstance(f, ast.Name) else "")
        objetivo: ast.AST | None = None

        if nombre == "open":
            modo = next((a.value for a in n.args[1:2]
                         if isinstance(a, ast.Constant)
                         and isinstance(a.value, str)), "r")
            if not set(modo) & {"w", "a", "x"}:
                continue
            objetivo = n.args[0] if n.args else None
            nombre = f"open(…, {modo!r})"
        elif nombre in ESCRIBEN_SOBRE_SI:
            objetivo = f.value if isinstance(f, ast.Attribute) else None
        elif nombre in ESCRIBEN_SU_PRIMER_ARGUMENTO:
            # `json.dump(datos, f)` escribe en el segundo; `savefig(ruta)` en el
            # primero. Se miran los dos y gana el que resuelva a una ruta.
            objetivo = None
            for arg in n.args[:2]:
                if _literal(arg, atados):
                    objetivo = arg
                    break
            if objetivo is None and n.args:
                objetivo = n.args[-1]
        else:
            continue

        if objetivo is None:
            continue
        ruta = _literal(objetivo, atados)
        if ruta:
            fijas.append((n.lineno, nombre, ruta))
        else:
            de_la_corrida += 1
    return fijas, de_la_corrida


def revisar(paths: list[Path]) -> tuple[list[tuple[str, int, str, str]], int]:
    hallazgos: list[tuple[str, int, str, str]] = []
    por_run_path = 0
    for path in paths:
        fijas, otras = escrituras(path)
        por_run_path += otras
        try:
            rel = str(path.relative_to(RAIZ))
        except ValueError:
            rel = str(path)
        for linea, llamada, ruta in fijas:
            hallazgos.append((rel, linea, llamada, ruta))
    return hallazgos, por_run_path


def verificar(paths: list[Path], mostrar_ok: bool = False) -> int:
    hallazgos, por_run_path = revisar(paths)
    for rel, linea, llamada, ruta in hallazgos:
        print(f"RUTA_FIJA  {rel}:{linea}  {llamada} -> `{ruta}`")
    print(f"\n{len(paths)} .py mirados · {len(hallazgos)} escrituras con ruta "
          f"fija · {por_run_path} que resuelven por la corrida "
          f"(run_path/state_dir/argumento)")
    if mostrar_ok:
        print("Las que resuelven por la corrida no se listan: su ruta la elige "
              "quien corre, que es lo que el oneshot pide.")
    if not hallazgos:
        print("Ninguna escritura con ruta fija. Lo que no compara, en el "
              "docstring (M.M.).")
    return 1 if hallazgos else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("objetivos", nargs="*", help="archivos o directorios")
    ap.add_argument("--por-run-path", action="store_true")
    args = ap.parse_args()
    objetivos = args.objetivos or list(POR_DEFECTO)
    paths: list[Path] = []
    for o in objetivos:
        p = Path(o) if Path(o).is_absolute() else RAIZ / o
        if p.is_dir():
            paths += [q for q in sorted(p.rglob("*.py"))
                      if "__pycache__" not in str(q)]
        elif p.exists():
            paths.append(p)
        else:
            print(f"NO EXISTE  {o}")
    return verificar(paths, mostrar_ok=args.por_run_path)


if __name__ == "__main__":
    sys.exit(main())
