"""Corre lo que el paper declara verificable, y compara con lo esperado.

Es la **comparación 7** de `docs/tasks/MECANISMO_texto34.md` §5, y el **paso 7**
de `docs/tasks/TASK_mecanismo_v1.md`. Escrita el 14 nov 2026 por Code.

Qué compara: cada fila de `fuente/afirmaciones.toml` —una afirmación, dónde está
escrita, el comando que la reproduce y lo esperado— contra **la salida del
comando, corrido hoy**. Clases:

  - VERIFICADA   : el comando corrió y su salida contiene lo esperado;
  - DIVERGENTE   : el comando corrió y **no** contiene lo esperado. **Es el
                   hallazgo**, y el único que hace salir con 1;
  - SIN_COMANDO  : la fila no declara comando, o declara `sin_comando`. **No es
                   un hallazgo: es el dato.** El conteo de `sin_comando` dice
                   qué parte del paper **no se puede reproducir desde el repo**,
                   que es el mapa de la Fase D (§8.1);
  - NO_PUDE      : el comando no se pudo correr (no existe, se cayó, venció el
                   tiempo). Sale con 2: no es "no encontré".

**La fuente es de Opus** (`MECANISMO §4`: *"`frentes` y `afirmaciones` las
escribe Opus, porque son decisiones y afirmaciones"*). Code **no la escribe**:
este script la lee y la corre. Si `fuente/afirmaciones.toml` no existe, no se
inventa ninguna fila: se dice y se sale con 2.

### Cómo se corre un comando, y por qué así

Con `shlex.split` y **sin shell** (`shell=False`): no hay pipes, ni redirección,
ni expansión de variables, ni `&&`. Una afirmación que necesite un pipe necesita
un script, y el script es trazable; una línea de shell dentro de un `.toml` no
lo es. El tiempo máximo por comando es `--timeout` (default 600 s), y el
directorio de trabajo es siempre la raíz del repo.

**La regla de comparación es la que declara la fuente**, y es **igualdad**:
`stdout` sin espacios a los costados **==** `esperado` (cabecera de
`fuente/afirmaciones.toml`, Opus, 14 nov 2026). Cada comando está escrito para
escribir **una sola línea**.

*La primera versión de este script (14 nov, antes de que la fuente existiera)
comparaba por **contención**, con la razón de que un driver trae su encabezado y
sus tiempos. La fuente resolvió eso de otro modo —los comandos leen el
`*_resultado.json` registrado y escriben una línea—, así que la contención
sobraba y además era **más laxa**: un esperado contenido en una salida más larga
pasaba. Se alineó a la igualdad el 14 nov. Cuando la salida **contiene** lo
esperado pero no es igual, se dice: no es lo mismo que un número distinto.*

Qué NO compara (M.M.):
  - **si la afirmación es verdadera o pertinente**: compara lo declarado con lo
    que sale hoy. Un comando que confirma una afirmación falsa sale VERIFICADA;
  - **lo que nadie declaró**: una afirmación del paper que no está en la fuente
    **no se verifica, y el reporte no puede saber que falta**. Es la grieta del
    diseño (§7, M.M.), y acá es la grieta mayor de todas: el conteo de
    `sin_comando` mide lo declarado-sin-comando, no lo no-declarado;
  - **si el comando mide lo que la afirmación dice**: que el comando sea el
    correcto es de quien escribió la fila;
  - **el costo**: un driver de enumeración puede tardar minutos u horas. Por eso
    cada fila puede declarar `pesado = true` y queda afuera salvo `--pesados`.

Reutilizable: sí. Antes de cada versión del paper (§7), y entera antes del tag.
Uso:
    python3 tools/verify/verificar_afirmaciones.py
    python3 tools/verify/verificar_afirmaciones.py --solo neff_piso --pesados
    python3 tools/verify/verificar_afirmaciones.py --fuente <dir>
Sale con 1 si hay alguna DIVERGENTE; con 2 si falta la fuente o algo quedó
NO_PUDE; con 0 si no.
"""

from __future__ import annotations

import argparse
import shlex
import subprocess
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
FUENTE = RAIZ / "fuente"

SIN_COMANDO = {"", "sin_comando", "SIN_COMANDO", None}


def leer(fuente: Path) -> list[dict] | None:
    """Las filas de `afirmaciones.toml`, o `None` si no existe."""
    toml = fuente / "afirmaciones.toml"
    if not toml.exists():
        return None
    datos = tomllib.loads(toml.read_text(encoding="utf-8"))
    return list(datos.get("afirmacion", []))


def correr(comando: str, timeout: int) -> tuple[int, str]:
    """Corre el comando sin shell. Devuelve `(código, salida)`.

    El código `125` quiere decir "no se pudo ejecutar" y `124` "venció el
    tiempo": los dos son NO_PUDE, que no es lo mismo que "no encontré".
    """
    try:
        partes = shlex.split(comando)
    except ValueError as e:
        return 125, f"el comando no se puede partir: {e}"
    if not partes:
        return 125, "comando vacío"
    try:
        r = subprocess.run(partes, cwd=RAIZ, capture_output=True, text=True,
                           timeout=timeout)
        return r.returncode, (r.stdout + r.stderr)
    except subprocess.TimeoutExpired:
        return 124, f"TIMEOUT a los {timeout} s"
    except OSError as e:
        return 125, f"no se pudo ejecutar: {e}"


def verificar(filas: list[dict], solo: str = "", pesados: bool = False,
              timeout: int = 600) -> int:
    verificadas: list[dict] = []
    divergentes: list[tuple[dict, str]] = []
    sin_comando: list[dict] = []
    no_pude: list[tuple[dict, str]] = []
    saltadas = 0

    for fila in filas:
        ident = fila.get("id", fila.get("afirmacion", "(sin id)"))[:60]
        if solo and solo not in str(ident):
            continue
        if fila.get("pesado") and not pesados:
            saltadas += 1
            continue
        comando = fila.get("comando")
        if comando in SIN_COMANDO:
            sin_comando.append(fila)
            continue
        codigo, salida = correr(str(comando), timeout)
        if codigo in (124, 125):
            no_pude.append((fila, salida.strip()[:400]))
            continue
        esperado = str(fila.get("esperado", ""))
        limpia = salida.strip()
        if esperado and limpia != esperado:
            nota = ""
            if esperado in limpia:
                nota = ("  (lo esperado **aparece** en la salida, pero la salida "
                        "no es sólo eso: no es un número distinto)")
            divergentes.append((fila, limpia[-400:] + nota))
        else:
            verificadas.append(fila)

    for fila, salida in divergentes:
        print(f"DIVERGENTE  {fila.get('id', '?')}")
        print(f"            afirmación: {fila.get('afirmacion', '')}")
        print(f"            donde     : {fila.get('donde', '')}")
        print(f"            comando   : {fila.get('comando', '')}")
        print(f"            esperaba  : {fila.get('esperado', '')}")
        print(f"            salió (cola): {salida}")
    for fila, salida in no_pude:
        print(f"NO_PUDE     {fila.get('id', '?')}: {salida}")
    if sin_comando:
        print("\nSIN_COMANDO — lo declarado que no se puede reproducir desde el "
              "repo. **No es un hallazgo: es el dato de la Fase D.**")
        for fila in sin_comando:
            print(f"  {fila.get('id', '?')}: {fila.get('afirmacion', '')} "
                  f"({fila.get('donde', '')})")

    total = len(verificadas) + len(divergentes) + len(sin_comando) + len(no_pude)
    print(f"\n{total} afirmaciones · {len(verificadas)} VERIFICADAS · "
          f"{len(divergentes)} DIVERGENTES · {len(sin_comando)} SIN_COMANDO · "
          f"{len(no_pude)} NO_PUDE"
          + (f" · {saltadas} pesadas no corridas (--pesados)" if saltadas else ""))
    if not divergentes and not no_pude:
        print("Ninguna DIVERGENTE. Lo que no compara, en el docstring (M.M.).")
    if no_pude:
        return 2
    return 1 if divergentes else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fuente", type=Path, default=None,
                    help="otro directorio de fuente (para un control plantado)")
    ap.add_argument("--solo", default="", help="sólo las filas cuyo id contenga esto")
    ap.add_argument("--pesados", action="store_true",
                    help="correr también las filas marcadas pesado = true")
    ap.add_argument("--timeout", type=int, default=600)
    args = ap.parse_args()
    fuente = args.fuente or FUENTE
    if not fuente.is_absolute():
        fuente = RAIZ / fuente
    filas = leer(fuente)
    if filas is None:
        print(f"FALTA {fuente.name}/afirmaciones.toml, y **no se inventa**: la "
              f"fuente de las afirmaciones la escribe Opus (MECANISMO §4). "
              f"Las filas propuestas están en docs/tasks/BANDEJA_code.md.")
        return 2
    if not filas:
        print("afirmaciones.toml existe y no tiene ninguna fila: nada que "
              "verificar, y eso también es el dato.")
        return 0
    return verificar(filas, solo=args.solo, pesados=args.pesados,
                     timeout=args.timeout)


if __name__ == "__main__":
    sys.exit(main())
