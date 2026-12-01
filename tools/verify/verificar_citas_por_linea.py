"""Verifica las citas `archivo:linea` de un .md contra el archivo de hoy.

Qué compara: cada cita con forma `ruta.py:N` (o `:N-M`) dentro de los .md que
se le pasan. Para cada una:
  - que el archivo exista y tenga al menos N líneas;
  - si el .md nombra un símbolo al lado de la cita (en el mismo paréntesis o en
    el mismo backtick: `corpus_service.py:410` (`build_first_W`)), que ese
    nombre **aparezca** en la línea citada, con una tolerancia de ±TOL líneas.
    Si no aparece ahí pero sí en otras, dice en cuáles: la cita se recupera por
    el nombre, que es la mitigación que prescribe `readme/CONVENTIONS.md`.
    Se mira la aparición del nombre, no su definición: un parámetro, una
    variable local y una clave de diccionario también son lo que la cita
    señala, y pedir una `def` convertía a esos en falsos positivos (medido el
    13 nov 2026: 16 "vencidas" de las que 14 lo eran por esa causa).

De qué texto salió: la lección 1 del (5) del texto 29 (9 nov 2026). Las dos
citas por línea de la DEFS v20, escritas el 28 oct y miradas doce días después,
apuntaban a otra cosa: `services/corpus_service.py:410` decía `build_first_W`
y en esa línea había `_sha_declaracion`. Las dos traían el nombre al lado, y
por eso se recuperaron.

Qué NO compara (M.M.): si la cita es pertinente a lo que el .md afirma; las
citas sin símbolo al lado (sólo se verifica que el archivo tenga esa línea);
que el nombre que aparece en la línea sea el mismo objeto que el .md nombra
(sólo se compara el texto); y cualquier cita a un archivo que no sea `.py`.

Reutilizable: sí. Cada vez que se toca un .md con citas, y antes de un tag.
Uso:
    python3 tools/verify/verificar_citas_por_linea.py docs/defs/DEFS_*.md
    python3 tools/verify/verificar_citas_por_linea.py --vivos
Sale con 1 si encontró al menos una cita VENCIDA; con 0 si no.

`--vivos` se agregó el 14 nov 2026, en el paso 1 de `TASK_mecanismo_v1`: el
mecanismo (`tools/mecanismo/correr.py`) necesitaba correr esta comparación sin
elegir a mano los archivos, y la regla de cuál `.md` está vigente ya vivía en
`verificar_rutas_en_md.archivos_vivos()`. De ahí se importa, para que la regla
siga en un solo lugar. Sin argumentos equivale a `--vivos`; con archivos, se
comporta igual que antes.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
TOL = 3   # líneas de tolerancia: un cambio chico arriba no invalida la cita

CITA = re.compile(r"`(?P<ruta>[\w./_\-]+\.py):(?P<ini>\d+)(?:-(?P<fin>\d+))?`")
# El nombre al lado de la cita, y sólo si está pegado y entre paréntesis:
# `corpus_service.py:410` (`build_first_W`). Si el nombre viene más lejos o
# sin paréntesis, pertenece a otra oración y no se mira. Medido el 13 nov
# 2026: la forma ancha daba 8 vencidas y 2 eran de esta causa (un ejemplo en
# una tabla de CONVENTIONS, y `gatekeeper_c1` en otra cláusula de la DEFS).
COLA = re.compile(
    r"\A\s{0,2}(?:\(\s*`?(?P<a>[A-Za-z_][\w]*)`?\s*\)"      # `ruta:N` (`nombre`)
    r"|,\s*`?(?P<b>[A-Za-z_][\w]*)`?\s*\))"                  # (`ruta:N`, `nombre`)
)
# Y la forma en que el nombre va ANTES: `_calibrar_antes_de_instalar`
# (`iap_chatroom/ckm_monitor.py:628`). Es la otra mitad de la mitigacion de
# CONVENTIONS, y sin ella la segunda cita vencida de la DEFS no se veia.
CABEZA = re.compile(r"`([A-Za-z_][\w]*)`\s{0,2}\(\Z")
def apariciones(lineas: list[str], nombre: str) -> list[int]:
    """Las líneas (1-based) donde el nombre aparece como palabra."""
    patron = re.compile(rf"\b{re.escape(nombre)}\b")
    return [i for i, linea in enumerate(lineas, start=1) if patron.search(linea)]


def verificar(paths: list[Path]) -> int:
    vencidas = 0
    total = 0
    cache: dict[str, list[str]] = {}

    for md in paths:
        if not md.exists():
            print(f"NO EXISTE EL .md: {md}")
            continue
        texto = md.read_text(encoding="utf-8", errors="replace")
        nombre_md = md.name
        for m in CITA.finditer(texto):
            total += 1
            ruta, ini = m.group("ruta"), int(m.group("ini"))
            destino = RAIZ / ruta
            if not destino.exists():
                # Puede estar citado sin su carpeta: se busca por basename.
                candidatos = list(RAIZ.glob(f"**/{Path(ruta).name}"))
                candidatos = [c for c in candidatos if "process/" not in str(c)]
                if len(candidatos) != 1:
                    print(f"VENCIDA  {nombre_md}  `{ruta}:{ini}`  "
                          f"-> el archivo no existe o es ambiguo "
                          f"({len(candidatos)} candidatos)")
                    vencidas += 1
                    continue
                destino = candidatos[0]
            clave = str(destino)
            if clave not in cache:
                lineas = destino.read_text(encoding="utf-8",
                                           errors="replace").splitlines()
                cache[clave] = lineas
            lineas = cache[clave]
            if ini > len(lineas):
                print(f"VENCIDA  {nombre_md}  `{ruta}:{ini}`  -> el archivo "
                      f"tiene {len(lineas)} líneas")
                vencidas += 1
                continue
            cola = COLA.match(texto[m.end():m.end() + 60])
            cabeza = CABEZA.search(texto[max(0, m.start() - 60):m.start()])
            if cola:
                simbolo = cola.group("a") or cola.group("b")
            elif cabeza:
                simbolo = cabeza.group(1)
            else:
                continue
            fin = int(m.group("fin") or ini)
            donde = apariciones(lineas, simbolo)
            if not donde:
                print(f"VENCIDA  {nombre_md}  `{ruta}:{ini}` ({simbolo})  -> "
                      f"ese nombre no aparece en el archivo")
                vencidas += 1
            elif not any(ini - TOL <= d <= fin + TOL for d in donde):
                print(f"VENCIDA  {nombre_md}  `{ruta}:{ini}` ({simbolo})  -> "
                      f"hoy aparece en {donde[:6]}"
                      f"{' …' if len(donde) > 6 else ''}; "
                      f"se recupera por el nombre")
                vencidas += 1
    print(f"\n{total} citas por línea revisadas · {vencidas} VENCIDAS")
    if vencidas == 0:
        print("Lo que no compara, en el docstring (M.M.).")
    return 1 if vencidas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archivos", nargs="*", help=".md a verificar")
    ap.add_argument("--vivos", action="store_true",
                    help="los .md vigentes, por la misma regla que "
                         "verificar_rutas_en_md.py --vivos")
    args = ap.parse_args()
    if args.vivos or not args.archivos:
        # La regla de cuál es el .md vigente vive en un solo lugar.
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from verificar_rutas_en_md import archivos_vivos
        paths = archivos_vivos()
    else:
        paths = [Path(a) if Path(a).is_absolute() else RAIZ / a
                 for a in args.archivos]
    return verificar(paths)


if __name__ == "__main__":
    sys.exit(main())
