"""Genera el glosario de los .py del repo, desde el repo.

Qué hace: por cada `.py` trackeado, una fila con lo que se puede medir —
categoría, la primera frase de su docstring, si escribe y cómo (ruta fija o
por `state_dir`/`run_path`), si escribe **al importarse**, quién lo importa, y
si el paper lo cita en §6.9. La salida es markdown, a stdout.

Por qué es generado y no escrito: la condición de delamor del 12 nov — un
listado no repite su fuente, y si una fila se puede sacar de la fuente, sale de
ahí. Acá la fuente es el código. Lo único que este script no puede sacar del
código es **para qué sirve** un driver: eso es la frase del docstring, y la
escribe quien lo escribió.

Qué NO mide (M.M.): si el docstring dice la verdad (eso lo compara el barrido
de docstrings, a mano); si un driver corre hoy; si su salida es reproducible;
el estado "abandonado" de un módulo, que es una decisión y no un hecho del
código; y las importaciones dinámicas (`importlib`, `exec_module`), que no
quedan como `import`.

Reutilizable: sí, cada vez que se quiera el glosario al día.
Uso:
    python3 tools/verify/listar_scripts_py.py > docs/indice/GLOSARIO_scripts_py_v1.md
"""

from __future__ import annotations

import ast
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

# Los ocho drivers que el paper cita en §6.9 (leídos del paper, no a memoria).
PAPER_69 = {
    "cpe_0e042ac_vs_head.py", "driver_cpe_rango_neff.py",
    "epsilon_del_empate_16W.py", "margen_exacto_14W.py", "piso_del_colapso.py",
    "simetria_neff_dos.py", "simpson_en_las_curvas.py",
    "torsion_lo_que_queda_afuera.py",
}

ESCRITURA = {"write_text", "write_bytes", "dump", "savefig", "to_csv", "save",
             "savez", "savez_compressed", "writelines"}
RUTA_LITERAL = re.compile(r"^[\w./_\-]+\.(json|jsonl|csv|txt|md|png|log|pkl)$")


def trackeados() -> list[str]:
    salida = subprocess.run(["git", "ls-files", "-z", "*.py"], cwd=RAIZ,
                            capture_output=True, text=True, check=True)
    return sorted(p for p in salida.stdout.split("\0") if p)


def categoria(ruta: str) -> str:
    if ruta.startswith("process/"):
        return "traza (freeze)"
    if ruta.startswith("services/"):
        return "servicio"
    if ruta.startswith("tests/"):
        return "test (suite)"
    if ruta.startswith("iap_chatroom/tests/"):
        return "driver de caso"
    if ruta.startswith("iap_chatroom/"):
        return "instrumento IAP"
    if ruta.startswith("experiments/"):
        return "driver"
    if ruta.startswith("tools/"):
        return "herramienta"
    return "suelto"


def primera_frase(arbol: ast.Module) -> str:
    doc = ast.get_docstring(arbol) or ""
    doc = doc.strip().replace("\n", " ")
    doc = re.sub(r"\s+", " ", doc)
    if not doc:
        return "— sin docstring —"
    corte = re.split(r"(?<=[.;:])\s", doc, maxsplit=1)[0]
    return (corte[:150] + "…") if len(corte) > 150 else corte


def analizar(ruta: str) -> dict:
    texto = (RAIZ / ruta).read_text(encoding="utf-8", errors="replace")
    try:
        arbol = ast.parse(texto)
    except SyntaxError:
        return {"frase": "— no parsea —", "escribe": "?", "import": "?",
                "rutas": []}
    escribe = False
    rutas_fijas: set[str] = set()
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Call):
            f = nodo.func
            nombre = f.attr if isinstance(f, ast.Attribute) else (
                f.id if isinstance(f, ast.Name) else "")
            if nombre in ESCRITURA:
                escribe = True
            if nombre == "open":
                modo = ""
                if len(nodo.args) > 1 and isinstance(nodo.args[1], ast.Constant):
                    modo = str(nodo.args[1].value)
                for kw in nodo.keywords:
                    if kw.arg == "mode" and isinstance(kw.value, ast.Constant):
                        modo = str(kw.value.value)
                if any(c in modo for c in "wax+"):
                    escribe = True
        elif isinstance(nodo, ast.Constant) and isinstance(nodo.value, str):
            if RUTA_LITERAL.match(nodo.value) or (
                    "/" in nodo.value and RUTA_LITERAL.match(nodo.value.split("/")[-1])):
                rutas_fijas.add(nodo.value)
    usa_run_dir = "run_path(" in texto or "state_dir" in texto
    if not escribe:
        como = "no escribe"
    elif rutas_fijas and not usa_run_dir:
        como = "**ruta fija**"
    elif usa_run_dir:
        como = "por state_dir/run_path"
    else:
        como = "escribe"
    return {"frase": primera_frase(arbol), "escribe": como,
            "rutas": sorted(rutas_fijas)[:2]}


def importadores(modulos: dict[str, str]) -> dict[str, int]:
    """Cuántos .py importan cada módulo, por su nombre de módulo."""
    cuenta = {ruta: 0 for ruta in modulos}
    textos = {ruta: (RAIZ / ruta).read_text(encoding="utf-8", errors="replace")
              for ruta in modulos}
    patrones = {ruta: re.compile(rf"\b(?:import|from)\s+[\w.]*\b{re.escape(mod)}\b")
                for ruta, mod in modulos.items()}
    for ruta, patron in patrones.items():
        for otra, texto in textos.items():
            if otra != ruta and patron.search(texto):
                cuenta[ruta] += 1
    return cuenta


def main() -> int:
    rutas = trackeados()
    modulos = {r: Path(r).stem for r in rutas}
    cuenta = importadores(modulos)
    datos = {r: analizar(r) for r in rutas}

    hora = subprocess.run(["date", "-u", "+%Y-%m-%d %H:%M UTC"],
                          capture_output=True, text=True).stdout.strip()
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ,
                            capture_output=True, text=True).stdout.strip()
    print("# Glosario de los scripts de Python — GENERADO\n")
    print(f"*Generado por `tools/verify/listar_scripts_py.py` el {hora}, "
          f"en `{commit}`. **No se edita a mano:** se vuelve a generar. "
          f"Lo que el script no puede medir está en su docstring (M.M.).*\n")
    print(f"*{len(rutas)} `.py` trackeados.*\n")
    print("Leyenda: **ruta fija** = escribe en una ruta literal, sin pasar por "
          "`state_dir`/`run_path` (P29). `§6.9` = el paper lo cita. "
          "`importado por` = cuántos `.py` del repo lo nombran en un `import`.\n")

    for carpeta in sorted({r.split("/")[0] if "/" in r else "(raíz)" for r in rutas}):
        de_esta = [r for r in rutas
                   if (r.split("/")[0] if "/" in r else "(raíz)") == carpeta]
        print(f"\n## `{carpeta}/` — {len(de_esta)} archivos\n")
        print("| archivo | categoría | qué es (su docstring) | escribe | importado por | §6.9 |")
        print("|---|---|---|---|---|---|")
        for r in de_esta:
            d = datos[r]
            marca = "**sí**" if Path(r).name in PAPER_69 else ""
            nombre = r.split("/", 1)[1] if "/" in r else r
            print(f"| `{nombre}` | {categoria(r)} | {d['frase']} | "
                  f"{d['escribe']} | {cuenta[r]} | {marca} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
