"""La prueba en frío: el mapa entero, en un clon limpio.

El **paso 10** de `docs/tasks/TASK_mecanismo_v1.md`, y la §8.2 de
`docs/tasks/MECANISMO_texto34.md`:

> *"La prueba en frío: `git clone` del repo público a un directorio vacío,
> `pip install` de lo declarado, y correr el mapa entero. **Lo que falle es lo
> que al repo público le falta.**"*

Escrita el 14 nov 2026 por Code.

### Qué hace, y contra qué repo

Clona **`HEAD` de este repo** —lo **trackeado**, sin nada de lo que no está en
git— a un directorio nuevo, corre ahí el mapa de `fuente/afirmaciones.toml`
(comparación 7) y las comparaciones que no necesitan nada de afuera, y compara
el resultado con el de este repo. **Lo que cambia es lo que el clon no tiene.**

**El repo público todavía no existe** (Fase D, de delamor). Hasta que exista, el
clon de `HEAD` es la pregunta que sí se puede hacer hoy: *¿alcanza lo
trackeado?* Cuando el repo público exista, se le pasa con `--origen`.

### Qué mide, en dos mitades

1. **los archivos** (siempre): el clon trae sólo lo trackeado. Si una afirmación
   necesitaba un archivo que nadie commiteó, acá **falla y lo dice**. Es la
   mitad barata y es la que responde la pregunta de la Fase D;
2. **las dependencias** (`--con-instalar`): un `venv` nuevo y `pip install` de
   lo que declara `pyproject.toml`. Es la mitad **cara** —minutos y cientos de
   megas— y se pide a propósito. Sin ella, el mapa corre con el entorno de
   **esta** máquina, y entonces la prueba **no dice nada sobre lo declarado**:
   eso queda escrito en el reporte, no se tapa.

### El clon no entra al repo, y el reporte sí

**Decidido acá y declarado** (14 nov 2026): el clon se hace **fuera del repo**,
en el directorio temporal del sistema, y su ruta queda escrita en el reporte. El
que **entra a git es el reporte**, no el clon.

La razón no es el tamaño: es que **el clon no es información nueva**. Es una
copia byte por byte de lo que ya está trackeado, y además trae su propio `.git`
—al commitearlo, git lo tomó como repositorio embebido y guardó **un puntero
vacío**, que no sirve para nada—. El camino A de delamor dice *"archivo que se
genera se trackea"*, y eso vale para lo que una corrida **produce**; una copia de
lo que ya está no produce nada. **El reporte sí**: dice qué corrió, dónde y qué
salió distinto, y eso no está en ninguna otra parte.

*Medido: la primera corrida (20:20:57Z) clonó dentro de `process/`, y git avisó
`adding embedded git repository`. Queda dicho porque el reporte de esa corrida
está en el repo y su clon no.*

Si delamor o Opus quieren el clon trackeado, es `--destino process/<nombre>` y
una decisión suya: `P36`.

### Oneshot y fechado

El directorio del clon **no puede existir** y el reporte tampoco
(`REPORTE_frio_<AAAAMMDD>T<HHMMSS>Z.md` en `docs/indice/`): es la regla (a) de
`iap_chatroom/run_dir.py`, de donde se importa el sello. **Ningún reporte
reescribe a otro.**

### Qué NO mide (M.M.)

- **si el clon es el repo público**: hoy clona `HEAD` de este repo, que tiene
  todo adentro. La curaduría del público es de delamor (Fase D);
- **lo privado al revés** (§8.4: que ninguna ruta marcada privada aparezca en el
  clon público): necesita `fuente/traza.toml`, que escribe delamor y hoy no
  existe;
- **el costo de los drivers**: las afirmaciones pesadas no se corren, igual que
  en la comparación 7;
- **la máquina**: un clon en este Codespace no dice nada sobre otra máquina. El
  reporte declara dónde corrió.

Uso:
    python3 tools/mecanismo/prueba_en_frio.py
    python3 tools/mecanismo/prueba_en_frio.py --con-instalar
    python3 tools/mecanismo/prueba_en_frio.py --origen /ruta/al/repo/publico
Sale con 0 si el clon da lo mismo que el repo; con 1 si da algo distinto (eso es
el hallazgo); con 2 si la prueba no se pudo hacer.
"""

from __future__ import annotations

import argparse
import platform
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
INDICE = RAIZ / "docs" / "indice"

sys.path.insert(0, str(RAIZ / "iap_chatroom"))
from run_dir import utc_stamp  # noqa: E402

GMT3 = timezone(timedelta(hours=-3))

# El resumen de la comparación 7, para comparar dos corridas sin leer el detalle.
RESUMEN_7 = re.compile(
    r"(\d+) afirmaciones · (\d+) VERIFICADAS · (\d+) DIVERGENTES · "
    r"(\d+) SIN_COMANDO · (\d+) NO_PUDE")

# Lo que se corre en el clon. Cada una dice qué necesita.
EN_EL_CLON = [
    ("comparación 7 — el mapa de afirmaciones",
     ["tools/verify/verificar_afirmaciones.py"]),
    ("comparación 9 — tests que leen algo sin trackear",
     ["tools/verify/verificar_tests_sin_trackear.py"]),
    ("comparación 10 — escrituras con ruta fija",
     ["tools/verify/verificar_gate_vivos.py"]),
]


def correr(cmd: list[str], cwd: Path, timeout: int) -> tuple[int, str]:
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                           timeout=timeout)
        return r.returncode, (r.stdout + r.stderr)
    except subprocess.TimeoutExpired:
        return 124, f"TIMEOUT a los {timeout} s"
    except OSError as e:
        return 125, f"no se pudo ejecutar: {e}"


def clonar(origen: Path, destino: Path) -> tuple[bool, str]:
    """Clona `HEAD` del origen al destino, que **no tiene que existir**."""
    if destino.exists():
        return False, f"el destino ya existe y no se pisa: {destino}"
    codigo, salida = correr(
        ["git", "clone", "--no-hardlinks", "--quiet", str(origen), str(destino)],
        cwd=RAIZ, timeout=600)
    return codigo == 0, salida


def instalar(clon: Path, timeout: int) -> tuple[bool, str, str]:
    """Un `venv` nuevo en el clon y `pip install .` — la mitad cara."""
    codigo, salida = correr([sys.executable, "-m", "venv", ".venv_frio"],
                            cwd=clon, timeout=timeout)
    if codigo != 0:
        return False, "", f"el venv no se pudo crear:\n{salida}"
    py = clon / ".venv_frio" / "bin" / "python"
    if not py.exists():
        return False, "", f"no apareció {py}"
    codigo, salida = correr([str(py), "-m", "pip", "install", "--quiet", "."],
                            cwd=clon, timeout=timeout)
    if codigo != 0:
        return False, str(py), f"pip install falló:\n{salida[-3000:]}"
    return True, str(py), salida[-2000:]


def resumen_de(salida: str) -> str | None:
    m = RESUMEN_7.search(salida)
    return m.group(0) if m else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--origen", type=Path, default=RAIZ,
                    help="el repo a clonar (default: este)")
    ap.add_argument("--destino", type=Path, default=None,
                    help="dónde clonar (default: el temporal del sistema; el "
                         "clon no entra al repo, el reporte sí)")
    ap.add_argument("--con-instalar", action="store_true",
                    help="la mitad cara: venv nuevo y pip install")
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--sin-reporte", action="store_true")
    args = ap.parse_args()

    sello = utc_stamp()
    ahora = datetime.now(timezone.utc)
    destino = args.destino or (
        Path(tempfile.gettempdir()) / f"ckm_frio_{sello}")
    reporte = INDICE / f"REPORTE_frio_{sello}.md"
    if not args.sin_reporte and reporte.exists():
        print(f"el reporte ya existe y no se pisa: {reporte}")
        return 2

    L: list[str] = [f"# Prueba en frío — {sello}", "",
                    f"*{ahora.strftime('%Y-%m-%d, %H:%M:%S UTC')} / "
                    f"{ahora.astimezone(GMT3).strftime('%H:%M:%S GMT−3')}. "
                    f"Lo escribe `tools/mecanismo/prueba_en_frio.py` (paso 10, "
                    f"TASK_mecanismo_v1).*", ""]
    commit = correr(["git", "rev-parse", "--short", "HEAD"], RAIZ, 30)[1].strip()
    L += [f"**Origen:** `{args.origen}`, en `{commit}`.",
          f"**Clon:** `{destino}`.",
          f"**Máquina:** {platform.platform()}, Python "
          f"{platform.python_version()}.", ""]

    print(f"clonando {args.origen} -> {destino}")
    ok, salida = clonar(args.origen, destino)
    if not ok:
        L += ["## No pude revisar", "", "El clon no se pudo hacer:", "",
              "```", salida.strip() or "(sin salida)", "```", ""]
        print(f"EL CLON FALLÓ: {salida}")
        if not args.sin_reporte:
            INDICE.mkdir(parents=True, exist_ok=True)
            reporte.write_text("\n".join(L) + "\n", encoding="utf-8")
            print(f"reporte: {reporte}")
        return 2

    python = sys.executable
    L += ["## Las dependencias", ""]
    if args.con_instalar:
        print("instalando en un venv nuevo (la mitad cara)…")
        ok_i, py, salida_i = instalar(destino, args.timeout)
        if ok_i:
            python = py
            L += ["**Instaladas desde `pyproject.toml`, en un `venv` nuevo.** "
                  "El mapa corre con **lo declarado**, no con el entorno de esta "
                  "máquina.", ""]
        else:
            L += ["**La instalación falló, y eso es un hallazgo de la Fase D:** "
                  "lo declarado no alcanza para armar el entorno desde cero.",
                  "", "```", salida_i.strip()[-2000:], "```", "",
                  "El mapa se corre igual, con el entorno de esta máquina: lo "
                  "que diga **no verifica lo declarado**.", ""]
            print(f"LA INSTALACIÓN FALLÓ: {salida_i[:300]}")
    else:
        L += ["**No se instaló nada** (`--con-instalar` no se pidió). El mapa "
              "corre con el entorno de **esta** máquina, así que esta corrida "
              "**no dice nada sobre lo declarado en `pyproject.toml`**: mide los "
              "**archivos** del clon, que es la otra mitad.", ""]

    L += ["## El mapa, en el clon", ""]
    distinto = False
    for titulo, cmd in EN_EL_CLON:
        if not (destino / cmd[0]).exists():
            L += [f"### {titulo}", "",
                  f"**FALTA EN EL CLON:** `{cmd[0]}` no está en lo trackeado. "
                  f"Es un hallazgo: el mapa no se puede correr allá.", ""]
            distinto = True
            print(f"  [{titulo}] FALTA {cmd[0]}")
            continue
        cod_clon, sal_clon = correr([python] + cmd, destino, args.timeout)
        cod_aca, sal_aca = correr([sys.executable] + cmd, RAIZ, args.timeout)
        r_clon, r_aca = resumen_de(sal_clon), resumen_de(sal_aca)
        igual = (cod_clon == cod_aca) and (r_clon == r_aca)
        if not igual:
            distinto = True
        L += [f"### {titulo}", "",
              f"| | código | resumen |", "|---|---|---|",
              f"| **el clon** | `{cod_clon}` | {r_clon or '—'} |",
              f"| **este repo** | `{cod_aca}` | {r_aca or '—'} |", "",
              ("**Coincide.**" if igual else
               "**NO coincide: eso es lo que el clon no tiene.**"), ""]
        if not igual:
            L += ["Lo que salió en el clon:", "", "```",
                  sal_clon.strip()[-2500:] or "(sin salida)", "```", ""]
        print(f"  [{titulo}] clon={cod_clon} aca={cod_aca} "
              f"{'igual' if igual else 'DISTINTO'}")

    L += ["## Lo que esta prueba no sabe (M.M.)", "",
          "- **si el clon es el repo público**: hoy clona `HEAD` de este repo, "
          "que tiene todo adentro. La curaduría del público es de delamor "
          "(Fase D);",
          "- **lo privado al revés** (§8.4): que ninguna ruta marcada privada "
          "aparezca en el clon necesita `fuente/traza.toml`, que escribe delamor "
          "y hoy no existe;",
          "- **las afirmaciones pesadas** no se corren, igual que en la "
          "comparación 7;",
          "- **la máquina**: un clon acá no dice nada sobre otra máquina.", ""]

    if not args.sin_reporte:
        INDICE.mkdir(parents=True, exist_ok=True)
        reporte.write_text("\n".join(L) + "\n", encoding="utf-8")
        print(f"\nreporte: {reporte}")
    else:
        print("\n".join(L))
    return 1 if distinto else 0


if __name__ == "__main__":
    sys.exit(main())
