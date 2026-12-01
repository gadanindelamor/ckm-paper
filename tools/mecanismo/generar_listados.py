"""Genera los listados desde `fuente/*.toml`, y mide la columna del código.

Qué hace: lee un `fuente/<nombre>.toml` y escribe el `.md` de ese listado: una
sección por tabla, con su encabezado de columnas y sus filas. Dos cosas no salen
de la fuente:

  - **la prosa** de los listados escritos a mano (el encabezado, las reglas de
    lectura, "lo que este borrador no sabe"). La fuente no la lleva, así que el
    generado la marca con un bloque `<!-- A MANO: … -->`. **Eso es el dato de la
    prueba:** lo que queda a mano es lo que dice qué es algo y por qué, que es
    justo lo que el diseño del mecanismo dijo que no se genera;
  - **la columna "en el código"** de `objetos`, cuando se pasa `--medir`: se
    **reemplaza** por lo que mide `grep` sobre `services/` e `iap_chatroom/`, en
    vez de copiarse de la fuente. Si lo medido no coincide con lo declarado,
    **muestra y no corrige** (I5).

### `--medir` reemplaza la columna, no la anota (14 nov 2026, paso 5)

Hasta el 13 nov `--medir` **avisaba** de las divergencias y seguía copiando la
celda declarada. El criterio de cierre del paso 5 de `TASK_mecanismo_v1` es que
*"la columna sale **medida**, no escrita"*, así que ahora la celda generada se
**arma** con la medición: por cada identificador entre backticks, en qué `.py`
aparece hoy, o `no aparece`; por cada ruta `.py`, si existe.

**Lo que esa columna perdía, y por qué ya no se pierde (`P35`).** En el listado a
mano esa misma columna llevaba, además de los símbolos, **la razón por la que
algo no está en el código** (*"no existe como identificador: es el camino que
arman los drivers"*). Eso es declaración, no medición, y `§4` del diseño la pone
en la clase que **no se genera nunca** (*"por qué algo está donde está"*). Lo
medí el 14 nov: **24 de 25 celdas** perdían prosa al medirse. Lo propuse como
`P35` y **Opus respondió que sí**: desde el 14 nov `fuente/objetos.toml` tiene
**dos** columnas, `en el código` y `nota`.

Así que el generador **mide `en el código`** —de la celda declarada toma sólo
*qué* medir— y **copia `nota`** tal cual. Donde la tabla tiene `nota`, la prosa
ya no se pierde y **no se cuenta como pérdida**: tiene su lugar. Donde no la
tiene, se sigue contando.

### Validación: lo que no compila (14 nov 2026, paso 6)

Antes de escribir nada se valida la fuente, y si algo no pasa **no se escribe
ningún archivo** y se sale con 2:

  - **una fila con menos o más celdas que columnas** de su tabla. Un
    desalineado no falla: corre las columnas y miente;
  - **una celda vacía en una columna obligatoria** (`OBLIGATORIAS`). Para
    `frentes` la obligatoria es la del dueño: **un frente sin dueño no compila**,
    que es el criterio de cierre del paso 6. Para `objetos` y `codigos`, la
    columna que nombra la cosa;
  - **`frentes` sin ninguna tabla con columna de dueño**: sin eso, sacar la
    columna haría pasar la validación en lugar de romperla.

**Qué NO valida (M.M.):** si una fila dice la verdad; si un dueño existe; si una
tabla **debería** tener columna de dueño (las de lo cerrado y los candidatos a
abandono no la tienen, y eso es correcto, pero este script no lo puede saber:
sólo mira las tablas que la tienen).

Oneshot: el directorio de salida **no puede existir**. Si existe, no escribe
nada y lo dice (`iap_chatroom/run_dir.py`, regla (a)).

Qué NO hace (M.M.): no edita ningún `.md` del repo; no valida que una fila diga
la verdad; no ordena ni reagrupa filas; y no sabe si una fila sobra.

Uso:
    python3 tools/mecanismo/generar_listados.py --salida process/generacion_<ts> [--medir]
    python3 tools/mecanismo/generar_listados.py --salida … --familia codigos
    python3 tools/mecanismo/generar_listados.py --salida … --fuente <dir>
Sale con 0 si generó todo; con 1 si el destino existe o falta un TOML; con **2
si la fuente no compila**.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
FUENTE = RAIZ / "fuente"

LISTADOS = {
    "codigos": ("GLOSARIO_codigos_v1.md", "Glosario de códigos — primer borrador"),
    "objetos": ("GLOSARIO_terminos_objetos_v1.md",
                "Glosario de términos y objetos — primer borrador"),
    "frentes": ("FRENTES_v1.md", "Frentes — primer borrador"),
}

SIMBOLO = re.compile(r"`([A-Za-z_][\w./]*(?:\.py)?)`")
# Un hash de commit entre backticks no es un identificador: `dabd1ed` salía
# como "declarado y no medido" en la primera corrida (13 nov 2026).
HASH = re.compile(r"^[0-9a-f]{7,40}$")


_PY_POR_BASENAME: dict[str, list[str]] | None = None


def py_por_basename(nombre: str) -> list[str]:
    """Dónde vive un `.py` nombrado **sin su carpeta**, según `git ls-files`.

    Existe porque la primera corrida del paso 5 (14 nov 2026) dio tres falsos
    positivos de la misma causa: la celda declaraba `epsilon_del_empate_16W.py`,
    `landscape_engine.py` y `calibrate.py` sin carpeta, y medirlos contra la
    raíz del repo decía que no existían. **Existen**: en `experiments/` y en
    `services/`. Un nombre suelto no afirma dónde vive — es la misma corrección
    que `verificar_rutas_en_md.py` hizo con la clase `nombre_suelto`.
    """
    global _PY_POR_BASENAME
    if _PY_POR_BASENAME is None:
        r = subprocess.run(["git", "ls-files", "-z", "*.py"], cwd=RAIZ,
                           capture_output=True, text=True)
        _PY_POR_BASENAME = {}
        for ruta in r.stdout.split("\0"):
            if ruta:
                _PY_POR_BASENAME.setdefault(ruta.rpartition("/")[2], []).append(ruta)
    return sorted(_PY_POR_BASENAME.get(nombre, []))


def medir_simbolo(simbolo: str) -> list[str]:
    """Dónde aparece hoy un identificador, en services/ e iap_chatroom/."""
    r = subprocess.run(
        ["grep", "-rl", "-e", simbolo, "--include=*.py", "services", "iap_chatroom"],
        cwd=RAIZ, capture_output=True, text=True)
    return sorted(p for p in r.stdout.split("\n") if p and "/tests/" not in p)


# La columna que no puede quedar vacía, por familia. Para `frentes` es la del
# dueño: un frente sin dueño no compila (paso 6 de TASK_mecanismo_v1). Se
# aceptan los nombres que la tabla usa hoy y el del esquema de §4 (`duenio`).
OBLIGATORIAS = {
    "frentes": ("de quién", "de quien", "dueño", "duenio"),
    "objetos": ("nombre", "objeto"),
    "codigos": ("clave",),
}


def validar(nombre: str, datos: dict) -> list[str]:
    """Lo que tiene que estar antes de generar nada. Devuelve los errores.

    Lista vacía = compila. No corrige ni completa nada: una fuente que no
    compila se arregla **en la fuente**, que es de Opus.
    """
    errores: list[str] = []
    obligatorias = OBLIGATORIAS.get(nombre, ())
    tablas_con_obligatoria = 0

    for tabla in datos.get("tabla", []):
        seccion = tabla.get("seccion", "(sin sección)")
        columnas = list(tabla.get("columnas", []))
        if not columnas:
            errores.append(f"{nombre}: la sección «{seccion}» no declara columnas")
            continue
        indices = [i for i, c in enumerate(columnas)
                   if c.strip().lower() in obligatorias]
        if indices:
            tablas_con_obligatoria += 1
        for k, fila in enumerate(tabla.get("fila", []), start=1):
            celdas = list(fila.get("celdas", []))
            if len(celdas) != len(columnas):
                errores.append(
                    f"{nombre}: «{seccion}», fila {k}: {len(celdas)} celdas "
                    f"para {len(columnas)} columnas. Un desalineado corre las "
                    f"columnas y miente")
                continue
            for i in indices:
                if not celdas[i].strip():
                    errores.append(
                        f"{nombre}: «{seccion}», fila {k} "
                        f"({celdas[0][:40] or 'sin nombre'}): la columna "
                        f"obligatoria «{columnas[i]}» está vacía")

    if obligatorias and nombre == "frentes" and tablas_con_obligatoria == 0:
        errores.append(
            f"{nombre}: ninguna tabla tiene columna de dueño "
            f"({' / '.join(obligatorias)}). Sin esa columna, sacarla haría "
            f"pasar la validación en vez de romperla")
    return errores


# Lo que una `nota` dice cuando la ausencia **está declarada**: ahí "no aparece"
# es lo que la fila afirma, no una divergencia. Es la misma clase que la
# "ausencia declarada" de `verificar_rutas_en_md.py` (un `.md` que dice "hoy no
# existe `.devcontainer/`" es verdadero y sale como roto).
AUSENCIA_DECLARADA = ("no existe como identificador", "no existe como símbolo",
                      "no aparece", "no existe en el código", "no está en el código")


def ausencia_declarada(nota: str) -> bool:
    """`True` si la nota **declara** que eso no está en el código.

    Lo pidió el caso de `frac_neg` (Opus, 14 nov 2026): la celda ya decía *"no
    existe como identificador… medido el 13 nov"*, así que la medición y la
    declaración **dicen lo mismo**. Contarlo como divergencia era leer una
    coincidencia como un choque.
    """
    bajo = nota.lower()
    return any(m in bajo for m in AUSENCIA_DECLARADA)


def celda_medida(declarado: str) -> tuple[str, list[str], bool]:
    """La celda **armada con la medición**, lo que falta, y si perdió prosa.

    Por cada identificador entre backticks: en qué `.py` de `services/` o
    `iap_chatroom/` aparece hoy, o `no aparece`. Por cada ruta `.py`: si
    existe. **No se copia nada de la celda declarada**: lo único que la celda
    declarada aporta es *qué* medir.

    El tercer valor es `True` cuando la celda traía, además de los símbolos,
    texto que no es medible —la razón por la que algo no está en el código—.
    Eso es lo que la medición **pierde**, y por eso se cuenta.
    """
    simbolos = [x for x in SIMBOLO.findall(declarado) if not HASH.match(x)]
    partes: list[str] = []
    faltan: list[str] = []
    for sim in simbolos:
        if sim.endswith(".py"):
            if "/" in sim:
                existe = (RAIZ / sim).exists()
                partes.append(
                    f"`{sim}` {'existe' if existe else '**no existe**'}")
                if not existe:
                    faltan.append(sim)
            else:
                # Un `.py` sin carpeta no dice dónde vive: se busca por nombre.
                donde = py_por_basename(sim)
                if donde:
                    partes.append(f"`{sim}` en {', '.join(donde)}")
                else:
                    partes.append(f"`{sim}` **no existe**")
                    faltan.append(sim)
            continue
        donde = medir_simbolo(sim)
        if donde:
            partes.append(f"`{sim}` en {', '.join(donde)}")
        else:
            partes.append(f"`{sim}` **no aparece**")
            faltan.append(sim)
    # La prosa que la medición no puede llevar: lo que queda al sacar los
    # símbolos y los separadores.
    resto = SIMBOLO.sub("", declarado)
    perdio_prosa = len(re.sub(r"[\s,;.()\[\]*_y/-]+", "", resto)) > 0
    if not partes:
        return "**nada medible declarado**", faltan, perdio_prosa
    return " · ".join(partes), faltan, perdio_prosa


def generar(nombre: str, destino: Path, medir: bool,
            fuente: Path | None = None) -> list[str]:
    toml = (fuente or FUENTE) / f"{nombre}.toml"
    datos = tomllib.loads(toml.read_text(encoding="utf-8"))
    archivo, titulo = LISTADOS[nombre]
    avisos: list[str] = []
    declaradas: list[str] = []

    lineas = [f"# {titulo}", "",
              f"<!-- GENERADO de fuente/{nombre}.toml por "
              f"tools/mecanismo/generar_listados.py. No se edita a mano. -->",
              "",
              "<!-- A MANO: el encabezado con la fecha, el commit, la declaración "
              "de borrador y la regla de lectura. La fuente no los lleva. -->",
              ""]
    for tabla in datos["tabla"]:
        lineas += [f"## {tabla['seccion']}", ""]
        columnas = tabla["columnas"]
        lineas.append("| " + " | ".join(columnas) + " |")
        lineas.append("|" + "---|" * len(columnas))
        for fila in tabla.get("fila", []):
            celdas = list(fila["celdas"])
            if medir and nombre == "objetos" and "en el código" in columnas:
                i = columnas.index("en el código")
                medida, faltan, perdio = celda_medida(celdas[i])
                nota = celdas[columnas.index("nota")] if "nota" in columnas else ""
                if faltan and ausencia_declarada(nota):
                    # La nota ya declara la ausencia: medición y declaración
                    # dicen lo mismo. Se cuenta, y no es un aviso.
                    declaradas.append(
                        f"{nombre}: `{celdas[0]}` — {len(faltan)} símbolo(s) que "
                        f"no aparecen, y la nota lo declara")
                elif faltan:
                    avisos.append(f"{nombre}: `{celdas[0]}` declara "
                                  f"{', '.join('`' + f + '`' for f in faltan)} "
                                  f"y hoy no aparece en services/ ni iap_chatroom/")
                # Con la columna `nota` (P35, Opus 14 nov 2026) la prosa
                # tiene su lugar y no se pierde: sólo se cuenta como pérdida
                # donde esa columna no existe.
                if perdio and "nota" not in columnas:
                    avisos.append(f"{nombre}: `{celdas[0]}` tenía en esa "
                                  f"columna prosa que la medición no lleva "
                                  f"(por qué algo no está en el código), y "
                                  f"esta tabla no tiene columna `nota` (P35)")
                celdas[i] = medida
            lineas.append("| " + " | ".join(celdas) + " |")
        lineas.append("")
    lineas += ["<!-- A MANO: la sección final de qué no cubre este listado "
               "(M.M.). La fuente no la lleva. -->", ""]
    (destino / archivo).write_text("\n".join(lineas), encoding="utf-8")
    if declaradas:
        print(f"  AUSENCIAS DECLARADAS en {nombre} (medición y nota dicen lo "
              f"mismo; no son hallazgos):")
        for d in declaradas:
            print(f"    {d}")
    return avisos


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--salida", required=True, type=Path)
    ap.add_argument("--medir", action="store_true",
                    help="medir la columna del código en vez de copiarla")
    ap.add_argument("--familia", choices=sorted(LISTADOS), default=None,
                    help="generar una sola familia (default: las tres)")
    ap.add_argument("--fuente", type=Path, default=None,
                    help="otro directorio de fuente (para un control plantado)")
    args = ap.parse_args()
    destino = args.salida if args.salida.is_absolute() else RAIZ / args.salida
    fuente = args.fuente or FUENTE
    if not fuente.is_absolute():
        fuente = RAIZ / fuente
    familias = [args.familia] if args.familia else list(LISTADOS)
    if destino.exists():
        print(f"EL DESTINO EXISTE, no se escribe nada: {destino}")
        return 1
    for nombre in familias:
        if not (fuente / f"{nombre}.toml").exists():
            print(f"FALTA {fuente}/{nombre}.toml — corré el bootstrap primero")
            return 1

    # La validación va **antes** de crear el destino: una fuente que no
    # compila no deja ni la carpeta.
    errores: list[str] = []
    for nombre in familias:
        datos = tomllib.loads(
            (fuente / f"{nombre}.toml").read_text(encoding="utf-8"))
        errores += validar(nombre, datos)
    if errores:
        print("LA FUENTE NO COMPILA, no se escribe nada:")
        for e in errores:
            print(f"  {e}")
        return 2

    destino.mkdir(parents=True)
    avisos: list[str] = []
    for nombre in familias:
        avisos += generar(nombre, destino, args.medir, fuente)
        try:
            donde = destino.relative_to(RAIZ)
        except ValueError:      # un destino fuera del repo (una prueba)
            donde = destino
        print(f"{donde}/{LISTADOS[nombre][0]}")
    if avisos:
        print("\nLO DECLARADO QUE HOY NO SE MIDE (muestra y no corrige):")
        for a in avisos:
            print(f"  {a}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
