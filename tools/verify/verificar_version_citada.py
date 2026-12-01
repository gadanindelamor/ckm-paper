"""Verifica la versión citada de un documento contra la más alta de su familia.

Es la **comparación 8** de `docs/tasks/MECANISMO_texto34.md` §5, y el **paso 2**
de `docs/tasks/TASK_mecanismo_v1.md`. Escrita el 14 nov 2026 por Code.

Qué compara: cada nombre de archivo `.md` **con versión** que un `.md` cita
(`PAPER_…_v41.4_print_opus.md`), contra el archivo de **número más alto de su
familia** en la misma carpeta. Una familia es lo que queda al sacarle el número
de versión al nombre, con la misma regla que ya usa
`verificar_rutas_en_md.archivos_vivos()`: de ahí se importan `FAMILIA` y
`md_trackeados()`, para que la regla de qué es una familia viva en un solo
lugar.

  - AL_DIA  : la citada **es** la más alta de su familia;
  - VENCIDA : hay una más alta, **y ya existía** la última vez que se tocó el
              archivo que cita. La cita estaba vencida cuando se escribió;
  - ERA_LA_MAS_ALTA : hay una más alta, pero **apareció después**. La cita era
              correcta cuando se escribió, y lo que la movió es el tiempo. **No
              se cuenta como hallazgo**, y es la regla NEWTON del proyecto: una
              corrección posterior **fecha** lo anterior y no lo invalida
              (`WORKFLOW_TRUST_v1.md` §1). Es también la regla de que la traza
              fechada no se reescribe (`CLAUDE.md`);
  - FAMILIA_PROPIA: el `.md` que cita pertenece a la misma familia que lo
                    citado (una versión que nombra a otra de su serie). No se
                    cuenta: es traza por construcción.

**Por qué esa separación y no una lista de "documentos vigentes".** Medido el
14 nov 2026 sobre los 295 `.md` vivos: **923 citas con versión, 102 más bajas
que la más alta**. Clasificarlas a mano pedía decidir qué documento es vigente
y qué documento es traza, y eso es una decisión, no un hecho del repo. La fecha
sí es un hecho: se lee de git, y separa *"citó mal"* de *"el mundo siguió"*.

De qué texto salió: el texto 34 (13 nov 2026). Ahí el `WORKFLOW_TRUST_v1.md`
§7 apuntaba al paper **v41.4** y la vigente era la **v41.5**; lo encontré
leyendo, no midiendo. Opus corrigió esa línea el 13 nov para que diga "la de
número más alto", así que **el caso que pedía este script ya no existe**: por
eso el control va plantado, y un cero acá es el dato, no la ausencia de dato.

Qué NO compara (M.M.):
  - las menciones de versión **sin nombre de archivo** ("la v41.5", "la DEFS
    v21"). Sin el nombre no hay familia que buscar, y adivinarla da falsos
    positivos. Es la grieta de este script, y queda escrita;
  - **la traza deliberada**: un `.md` que cita una versión anterior *porque la
    está fechando* ("el review de la v41.1") es verdadero y sale VENCIDA. Ese
    discernimiento es del lector, igual que la ausencia declarada de
    `verificar_rutas_en_md.py`. El script muestra y se detiene;
  - si la de número más alto es **la vigente**: una familia abandonada tiene su
    número más alto igual. Eso es una decisión, no un hecho del nombre;
  - **quién escribió la línea y con qué intención**. La fecha se mide en dos
    pasos: la del último commit del archivo entero y, sólo cuando esa fecha
    dejaría la cita como VENCIDA, la de **la línea** (`git log -L`, ~0,15 s
    cada una). El segundo paso existe porque la fecha del archivo miente en los
    `.md` que crecen por el final: `DECISIONES_opus.md` se toca todos los días
    y arrastraría la fecha de hoy sobre una línea de octubre. Lo que ni el
    segundo paso ve: una línea **movida** por un reformateo queda fechada el
    día del reformateo;
  - las familias que no son `.md` (`.py`, `.toml`, `.ps1`);
  - si la **sección** citada (§7) sigue diciendo lo que decía. Eso es la
    comparación 7, que necesita `fuente/afirmaciones.toml`;
  - si el archivo citado **existe**: eso lo mira `verificar_rutas_en_md.py`.
    Acá, una cita a algo que no está en el índice se ignora.

Reutilizable: sí. Antes de cada push y antes de un tag (§7).
Uso:
    python3 tools/verify/verificar_version_citada.py --vivos
    python3 tools/verify/verificar_version_citada.py docs/opus/WORKFLOW_TRUST_v1.md
    python3 tools/verify/verificar_version_citada.py --todos      # con la traza
    python3 tools/verify/verificar_version_citada.py --al-dia     # listar también las AL_DIA
Sale con 1 si encontró al menos una VENCIDA; con 0 si no.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from verificar_rutas_en_md import (  # noqa: E402  (la carpeta se agrega arriba)
    FAMILIA, archivos_vivos, md_trackeados,
)

# Un nombre de archivo .md citado en el texto. No exige backticks: una cita
# suelta en prosa también apunta a una versión.
CITA_MD = re.compile(r"[\w./_\-]*?(?P<nombre>[\w._\-]+\.(?:md|MD))\b")


def orden(m: re.Match[str]) -> tuple[int, int]:
    """El número de versión como tupla, para comparar: `v41.7` -> `(41, 7)`."""
    return (int(m.group("num")), int(m.group("sub") or 0))


def clave(carpeta: str, m: re.Match[str]) -> tuple[str, str]:
    """La familia: la carpeta más el nombre sin su número de versión."""
    return (carpeta, m.group("base") + m.group("cola"))


def indice_de_familias() -> dict[tuple[str, str], list[tuple[tuple[int, int], str]]]:
    """Por familia, sus versiones ordenadas de menor a mayor.

    El índice se arma sobre **todos** los `.md` trackeados, incluida la traza:
    para saber cuál es la más alta hay que ver también las anteriores.
    """
    fuera: dict[tuple[str, str], list[tuple[tuple[int, int], str]]] = {}
    for ruta in md_trackeados():
        carpeta, _, nombre = ruta.rpartition("/")
        m = FAMILIA.match(nombre)
        if not m:
            continue
        fuera.setdefault(clave(carpeta, m), []).append((orden(m), ruta))
    for v in fuera.values():
        v.sort()
    return fuera


def familia_de(ruta_rel: str) -> tuple[tuple[str, str], tuple[int, int]] | None:
    """La familia y la versión de una ruta relativa, o `None` si no tiene."""
    carpeta, _, nombre = ruta_rel.rpartition("/")
    m = FAMILIA.match(nombre)
    if not m:
        return None
    return clave(carpeta, m), orden(m)


@lru_cache(maxsize=None)
def ultimo_commit(ruta_rel: str) -> str:
    """La fecha ISO del **último** commit que tocó ese archivo, o ``""``."""
    r = subprocess.run(["git", "log", "-1", "--format=%cI", "--", ruta_rel],
                       cwd=RAIZ, capture_output=True, text=True)
    return r.stdout.strip()


@lru_cache(maxsize=None)
def primer_commit(ruta_rel: str) -> str:
    """La fecha ISO del commit que **agregó** ese archivo, o ``""``.

    `--diff-filter=A` y la última línea: si el archivo se agregó, se borró y se
    volvió a agregar, vale la primera vez que existió.
    """
    r = subprocess.run(
        ["git", "log", "--diff-filter=A", "--format=%cI", "--", ruta_rel],
        cwd=RAIZ, capture_output=True, text=True)
    lineas = [l for l in r.stdout.strip().splitlines() if l]
    return lineas[-1] if lineas else ""


@lru_cache(maxsize=None)
def commit_de_la_linea(ruta_rel: str, linea: int) -> str:
    """La fecha ISO del último commit que tocó **esa línea**, o ``""``.

    `git log -L` sigue la línea a través de la historia. Cuesta ~0,15 s por
    llamada (medido el 14 nov 2026), así que se usa **sólo** sobre las citas
    que de otro modo quedarían VENCIDAS: ahí es donde la fecha del archivo
    entero miente, porque un `.md` que se escribe al final todos los días
    —`DECISIONES_opus.md`, las BANDEJA— arrastra la fecha de hoy sobre líneas
    de hace un mes.
    """
    r = subprocess.run(
        ["git", "log", f"-L{linea},{linea}:{ruta_rel}", "-1", "--format=%cI",
         "-s"],
        cwd=RAIZ, capture_output=True, text=True)
    primera = r.stdout.strip().splitlines()
    return primera[0].strip() if primera else ""


def verificar(paths: list[Path], mostrar_al_dia: bool = False) -> int:
    familias = indice_de_familias()
    # De cada nombre de archivo a la(s) rutas donde vive, para resolver una cita
    # que no trae su carpeta.
    por_nombre: dict[str, list[str]] = {}
    for versiones in familias.values():
        for _, ruta in versiones:
            por_nombre.setdefault(ruta.rpartition("/")[2], []).append(ruta)

    vencidas: list[tuple[str, str, str, int]] = []
    era_la_mas_alta: list[tuple[str, str, str, str]] = []
    al_dia = 0
    propias = 0
    total = 0

    for path in paths:
        try:
            texto = path.read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            print(f"NO PUDE LEER  {path}: {e}")
            continue
        try:
            rel_citante = str(path.relative_to(RAIZ))
        except ValueError:
            # Un archivo de afuera del repo: el control plantado. No tiene
            # fecha de git, y por eso cae como VENCIDA, que es lo que el
            # control pide.
            rel_citante = str(path)
        # Para traducir la posición del match a número de línea.
        cortes = [0]
        for i, ch in enumerate(texto):
            if ch == "\n":
                cortes.append(i + 1)

        def linea_de(pos: int) -> int:
            lo, hi = 0, len(cortes) - 1
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if cortes[mid] <= pos:
                    lo = mid
                else:
                    hi = mid - 1
            return lo + 1

        fam_citante = familia_de(rel_citante)
        vistas: set[str] = set()
        for m in CITA_MD.finditer(texto):
            nombre = m.group("nombre")
            if nombre in vistas:
                continue
            vistas.add(nombre)
            candidatos = por_nombre.get(nombre)
            if not candidatos:
                continue          # no existe, o no tiene versión: no es de acá
            for ruta in candidatos:
                fam = familia_de(ruta)
                if fam is None:
                    continue
                k, v = fam
                total += 1
                if fam_citante is not None and fam_citante[0] == k:
                    propias += 1
                    continue
                versiones = familias[k]
                mayor_orden, mayor_ruta = versiones[-1]
                if v == mayor_orden:
                    al_dia += 1
                    if mostrar_al_dia:
                        print(f"AL_DIA   {Path(rel_citante).name}  `{nombre}`")
                else:
                    en_medio = sum(1 for o, _ in versiones if v < o)
                    # NEWTON: ¿la más alta ya existía la última vez que se tocó
                    # el archivo que cita?
                    nacio = primer_commit(mayor_ruta)
                    tocado = ultimo_commit(rel_citante)
                    if nacio and tocado and nacio <= tocado:
                        # El archivo entero se tocó después de que naciera la
                        # versión nueva. Esa fecha puede mentir (un `.md` que
                        # crece por el final), así que se mide **la línea**.
                        de_la_linea = commit_de_la_linea(
                            rel_citante, linea_de(m.start()))
                        if de_la_linea:
                            tocado = de_la_linea
                    if nacio and tocado and nacio > tocado:
                        era_la_mas_alta.append(
                            (rel_citante, nombre, mayor_ruta, nacio[:10]))
                    else:
                        vencidas.append(
                            (rel_citante, nombre, mayor_ruta, en_medio))

    for citante, nombre, mayor, en_medio in vencidas:
        print(f"VENCIDA  {Path(citante).name}  cita `{nombre}`  "
              f"-> la más alta es `{Path(mayor).name}` "
              f"({en_medio} versión(es) más arriba)")
        print(f"         en {citante}")

    if era_la_mas_alta:
        print(f"\nERA_LA_MAS_ALTA — {len(era_la_mas_alta)} citas que eran "
              f"correctas cuando se escribieron, y la versión nueva apareció "
              f"después (NEWTON: no son hallazgos):")
        for citante, nombre, mayor, nacio in era_la_mas_alta:
            print(f"  {citante}  cita `{nombre}`  -> `{Path(mayor).name}` "
                  f"nació el {nacio}")

    if vencidas:
        por_citante: dict[str, int] = {}
        for citante, _, _, _ in vencidas:
            por_citante[citante] = por_citante.get(citante, 0) + 1
        print("\nVENCIDAS por archivo que cita (la concentración es el dato: un "
              "archivo cuyo tema son las versiones las nombra todas):")
        for citante, n in sorted(por_citante.items(), key=lambda kv: -kv[1]):
            print(f"  {n:3d}  {citante}")

    print(f"\n{total} citas con versión revisadas en {len(paths)} archivo(s) · "
          f"{len(vencidas)} VENCIDAS · {len(era_la_mas_alta)} ERA_LA_MAS_ALTA · "
          f"{al_dia} AL_DIA · {propias} de la familia propia (no se cuentan)")
    if not vencidas:
        print("Ninguna VENCIDA. Lo que no compara, en el docstring (M.M.).")
    else:
        print("Una cita a una versión anterior puede ser traza deliberada "
              "incluso cuando la versión nueva ya existía: eso lo decide el "
              "lector (M.M.).")
    return 1 if vencidas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archivos", nargs="*", help=".md a verificar")
    ap.add_argument("--vivos", action="store_true",
                    help="los .md vigentes, por archivos_vivos()")
    ap.add_argument("--todos", action="store_true",
                    help="todos los .md trackeados, incluida la traza")
    ap.add_argument("--al-dia", action="store_true",
                    help="listar también las citas que están al día")
    args = ap.parse_args()
    if args.todos:
        paths = [RAIZ / p for p in sorted(md_trackeados())]
    elif args.vivos or not args.archivos:
        paths = archivos_vivos()
    else:
        paths = [Path(a) if Path(a).is_absolute() else RAIZ / a
                 for a in args.archivos]
    return verificar(paths, mostrar_al_dia=args.al_dia)


if __name__ == "__main__":
    sys.exit(main())
