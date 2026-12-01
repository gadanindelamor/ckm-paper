"""Verifica las rutas que un .md cita, contra el repo.

Qué compara: cada token con forma de ruta dentro de los .md que se le pasan,
contra `git ls-files` y contra el filesystem. Muestra y se detiene: no corrige
nada, no escribe nada.

De qué texto salió: el (5) del texto 29 (9 nov 2026). Ahí la primera corrida
dio 20 rutas rotas y 11 eran falsos positivos del verificador, por contar como
ruta tres cosas que no lo son. Este script las separa en clases, que es la
corrección de ese día:

  - ruta            : tiene `/` o una extensión conocida. Es lo que se verifica.
  - cita_por_linea  : `archivo.py:410`. Se verifica el archivo, y aparte si el
                      archivo tiene esa cantidad de líneas. Que la línea diga
                      hoy lo que decía no lo puede saber este script:
                      eso lo mira `verificar_citas_por_linea.py`.
  - ref_a_funcion   : `services/landscape_engine.count_attractors`. Se verifica
                      el módulo, no el punto.
  - sin_extension   : un nombre suelto (`CONVENTIONS`). Se dice si existe con
                      alguna extensión, y queda como AMBIGUO, nunca como roto.
  - nombre_suelto   : un basename sin `/` (`channel_ticks.jsonl`). El texto no
                      afirma dónde vive, así que se busca por basename en todo
                      el índice. Si no está en ninguna parte, es AMBIGUO, no
                      roto: pudo ser el nombre de algo que el texto declara
                      ausente. Esta clase es la segunda corrección del
                      verificador, del texto 34 (13 nov 2026): sin ella,
                      `BANDEJA_code.md` citado sin su carpeta se contaba roto.

Qué NO compara (M.M.): si la ruta citada es la que corresponde al argumento del
texto; si una ruta que existe está nombrada en el lugar correcto; las rutas
fuera del repo (la PC de delamor, `antropic/`), que marca como EXTERNA sin
decidir; las URL; y **la ausencia declarada**: un texto que dice "hoy no existe
`.devcontainer/`" es verdadero y acá sale como ROTA. Ese discernimiento es del
lector, no del script. Por eso el script muestra y se detiene, y no corrige.

Reutilizable: sí, en cada pasada de la Fase C y antes de un tag (Fase D).
Uso:
    python3 tools/verify/verificar_rutas_en_md.py [archivo.md ...]
    python3 tools/verify/verificar_rutas_en_md.py --vivos
Sale con 1 si encontró al menos una ROTA; con 0 si no.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

# Lo que se cita y no vive en este repo. No se decide nada sobre ellas.
PREFIJOS_EXTERNOS = ("antropic/", "ckm___source/", "C:/", "~/")

EXTENSIONES = {
    ".py", ".md", ".MD", ".json", ".jsonl", ".sh", ".ps1", ".toml", ".cfg",
    ".ini", ".txt", ".yml", ".yaml", ".log", ".csv", ".png", ".pdf", ".html",
    ".docx", ".example", ".gitignore",
}

# Tokens en backticks: es ahí donde el proyecto escribe las rutas.
TOKEN = re.compile(r"`([^`\n]+)`")
# Una ruta no lleva espacios ni caracteres de markdown.
PLAUSIBLE = re.compile(r"^[\w./_\-:*\[\]]+$")


def md_trackeados() -> list[str]:
    salida = subprocess.run(
        ["git", "ls-files", "-z", "*.md", "*.MD"],
        cwd=RAIZ, capture_output=True, text=True, check=True,
    ).stdout.split("\0")   # -z: hay nombres con espacios
    return [p for p in salida if p]


FAMILIA = re.compile(r"^(?P<base>.*?)_?v(?P<num>\d+)(?:[._](?P<sub>\d+))?(?P<cola>.*)\.(md|MD)$")


def archivos_vivos() -> list[Path]:
    """Los .md vigentes, por regla y no por lista escrita a mano.

    La regla (CONVENTIONS: un inventario va como comando, no como lista):
      - se excluyen `process/` (freezes), `registers/` (Clase R: valen en su
        marco de escritura, no se verifican como vigentes) y `_historico`;
      - se excluyen los **reportes generados del mecanismo**
        (`docs/indice/REPORTE_mecanismo_*.md`). Un reporte no declara nada: es
        una medición fechada, y lleva adentro la salida de las comparaciones
        —con sus rutas y sus citas—. Sin esta línea, cada corrida encuentra
        hallazgos **en el reporte de la corrida anterior**, y el ruido crece
        con cada corrida. Lo encontré midiendo, en el paso 2 de
        `TASK_mecanismo_v1` (14 nov 2026);
      - de cada familia versionada (`NOMBRE_v<n>.md`) queda sólo la de número
        más alto. Las anteriores son traza.
    Lo que esta regla NO sabe: si un .md sin versión en el nombre quedó
    superado por otro con otro nombre. Eso lo ve el lector.
    """
    candidatos = [
        p for p in md_trackeados()
        if not p.startswith(("process/", "registers/"))
        and "_historico" not in p
        and not p.startswith("docs/indice/REPORTE_mecanismo_")
    ]
    mejor: dict[tuple[str, str], tuple[tuple[int, int], str]] = {}
    sueltos: list[str] = []
    for ruta in candidatos:
        carpeta, _, nombre = ruta.rpartition("/")
        m = FAMILIA.match(nombre)
        if not m:
            sueltos.append(ruta)
            continue
        clave = (carpeta, m.group("base") + m.group("cola"))
        orden = (int(m.group("num")), int(m.group("sub") or 0))
        if clave not in mejor or orden > mejor[clave][0]:
            mejor[clave] = (orden, ruta)
    vivos = sueltos + [v[1] for v in mejor.values()]
    return [RAIZ / p for p in sorted(vivos)]


def indice_del_repo() -> set[str]:
    salida = subprocess.run(
        ["git", "ls-files", "-z"], cwd=RAIZ, capture_output=True, text=True,
        check=True
    ).stdout.split("\0")
    return {p for p in salida if p}


def clasificar(token: str) -> str:
    if token.startswith("./"):
        token = token[2:]
    if token.startswith(PREFIJOS_EXTERNOS):
        return "externa"
    if re.search(r"\.\w+:\d+(-\d+)?$", token):
        return "cita_por_linea"
    base = token.rstrip("/")
    suf = Path(base).suffix
    if suf and suf not in EXTENSIONES and "/" in base:
        # services/landscape_engine.count_attractors
        return "ref_a_funcion"
    if "/" not in base:
        # Un basename o un nombre de carpeta sin su ruta: el texto no afirma
        # dónde vive.
        return "nombre_suelto" if (suf in EXTENSIONES or token.endswith("/")) \
            else "sin_extension"
    if suf in EXTENSIONES or token.endswith("/") or _primer_componente_existe(base):
        return "ruta"
    # `sí/no`, `1/mean_fi`, `alpha/beta/gamma_score`, `origin/main`: tienen
    # barra y no son rutas. Tercera corrección del verificador (texto 34).
    return "no_es_ruta"


def _primer_componente_existe(base: str) -> bool:
    return (RAIZ / base.split("/", 1)[0]).exists()


def existe(ruta: str, indice: set[str]) -> bool:
    ruta = ruta.rstrip("/")
    if ruta in indice:
        return True
    if any(p.startswith(ruta + "/") for p in indice):
        return True
    return (RAIZ / ruta).exists()


def existe_por_basename(nombre: str, indice: set[str]) -> bool:
    """Un nombre suelto: el texto no afirma dónde vive.

    Se busca como basename de un archivo y como componente de carpeta, porque
    `cases/` y `storage/` se citan así, sin su ruta.
    """
    nombre = nombre.rstrip("/")
    for ruta in indice:
        partes = ruta.split("/")
        if partes[-1] == nombre or nombre in partes[:-1]:
            return True
    return False


def nombre_de(md: Path) -> str:
    """Relativo al repo si está adentro; absoluto si no (el control plantado)."""
    try:
        return str(md.relative_to(RAIZ))
    except ValueError:
        return str(md)


def verificar(paths: list[Path]) -> int:
    indice = indice_del_repo()
    roto = 0
    por_archivo: dict[str, dict[str, int]] = {}
    hallazgos: list[tuple[str, str, str, str]] = []
    ambiguas: list[tuple[str, str]] = []

    for md in paths:
        if not md.exists():
            print(f"NO EXISTE EL .md: {md}")
            continue
        texto = md.read_text(encoding="utf-8", errors="replace")
        vistos: set[str] = set()
        cuenta = {"ruta": 0, "cita_por_linea": 0, "ref_a_funcion": 0,
                  "nombre_suelto": 0, "sin_extension": 0, "externa": 0,
                  "no_es_ruta": 0, "rotas": 0, "ambiguas": 0}
        for token in TOKEN.findall(texto):
            token = token.strip()
            if not token or not PLAUSIBLE.match(token) or token in vistos:
                continue
            if "*" in token or "[" in token:   # globs y comandos
                continue
            if "://" in token or token.startswith("...") or token.startswith(":"):
                continue   # URL, elipsis, y el `:7860/ui/` que deja un puerto
            clase = clasificar(token)
            if clase == "sin_extension" and "/" not in token:
                # Un identificador suelto no es una ruta: sólo se mira si
                # coincide con un archivo, y nunca se cuenta como roto.
                continue
            vistos.add(token)
            cuenta[clase] += 1
            if clase in ("externa", "no_es_ruta"):
                continue
            objetivo = token.split(":")[0] if clase == "cita_por_linea" else token
            if clase == "ref_a_funcion":
                # `services/landscape_engine.count_attractors` -> el modulo.
                # `services/coco.py._count_attractors` ya trae el .py.
                objetivo = objetivo.rsplit(".", 1)[0]
                if not objetivo.endswith(".py"):
                    objetivo += ".py"
            if clase == "cita_por_linea" and "/" not in objetivo:
                # `coco.py:94-96`: el archivo se cita sin su ruta.
                if not existe_por_basename(objetivo, indice):
                    cuenta["ambiguas"] += 1
                    ambiguas.append((nombre_de(md), token))
                continue
            if clase == "nombre_suelto":
                if not existe_por_basename(objetivo, indice):
                    cuenta["ambiguas"] += 1
                    ambiguas.append((nombre_de(md), token))
                continue
            if not existe(objetivo, indice):
                cuenta["rotas"] += 1
                roto += 1
                hallazgos.append((nombre_de(md), token, clase, objetivo))
        por_archivo[nombre_de(md)] = cuenta

    print(f"{'archivo':58} {'rutas':>6} {'citas':>6} {'func':>5} "
          f"{'sueltos':>8} {'ext':>4} {'ROTAS':>6} {'amb':>4}")
    tot = {"ruta": 0, "cita_por_linea": 0, "ref_a_funcion": 0,
           "nombre_suelto": 0, "externa": 0, "rotas": 0, "ambiguas": 0}
    for nombre, c in sorted(por_archivo.items()):
        if sum(c.values()) == 0:
            continue
        for k in tot:
            tot[k] += c[k]
        print(f"{nombre:58} {c['ruta']:6} {c['cita_por_linea']:6} "
              f"{c['ref_a_funcion']:5} {c['nombre_suelto']:8} {c['externa']:4} "
              f"{c['rotas']:6} {c['ambiguas']:4}")
    print(f"{'TOTAL':58} {tot['ruta']:6} {tot['cita_por_linea']:6} "
          f"{tot['ref_a_funcion']:5} {tot['nombre_suelto']:8} {tot['externa']:4} "
          f"{tot['rotas']:6} {tot['ambiguas']:4}")

    if hallazgos:
        print("\nROTAS (muestra y se detiene; no corrige):")
        for md, token, clase, objetivo in hallazgos:
            print(f"  {md}  ->  `{token}`  [{clase}]  objetivo: {objetivo}")
    else:
        print("\nNinguna ROTA. Lo que no compara, en el docstring (M.M.).")
    if ambiguas:
        print("\nAMBIGUAS (nombre suelto que no está en el índice; no son rotas):")
        for md, token in ambiguas:
            print(f"  {md}  ->  `{token}`")
    return 1 if roto else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archivos", nargs="*", help=".md a verificar")
    ap.add_argument("--vivos", action="store_true",
                    help="los .md vigentes por la regla de archivos_vivos()")
    ap.add_argument("--todos", action="store_true",
                    help="todos los .md trackeados, incluida la traza")
    args = ap.parse_args()
    if args.todos:
        paths = [RAIZ / p for p in sorted(md_trackeados())]
    elif args.vivos or not args.archivos:
        paths = archivos_vivos()
    else:
        paths = [Path(a) if Path(a).is_absolute() else RAIZ / a for a in args.archivos]
    return verificar(paths)


if __name__ == "__main__":
    sys.exit(main())
