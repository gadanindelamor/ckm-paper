"""
run_dir.py — **el directorio de una corrida: nuevo siempre, y copiado al
terminar**

El mecanismo *oneshot* del punto (2) del texto 30 v3.1 (delamor, 11 nov 2026):
*"verificar el mecanismo ONESHOT para que antes verifique que no exista la
carpeta destino, el state dir, que se va a crear y no pisar, y después, cuando
termina, hace copia de lo generado a process. Lo mismo para logs, archivos
generados, etc."*

### Las cuatro reglas, y qué función es cada una

| | regla | acá |
|---|---|---|
| **(a)** | ANTES: la carpeta de destino **no existe**. Se crea nueva. Si existe, la corrida **no arranca**: dice cuál es y para. No se pisa, no se limpia, no se reusa. | `create_run_dir()`, que levanta `RunDirExists` |
| **(b)** | DURANTE: se escribe **sólo ahí adentro**. | `run_path()`, que resuelve cualquier salida adentro del directorio |
| **(c)** | DESPUÉS: se **copia** lo generado a `process/`, con fecha y nombre de corrida. Copia, no mueve: el directorio de la corrida queda como estaba. | `copy_run_to_process()` |
| **(d)** | Los logs y los archivos generados **fuera** del directorio siguen la misma regla. | el parámetro `extra_files` de `copy_run_to_process()` |

### Por qué un módulo y no una línea en cada driver

Hasta acá cada corrida resolvía su directorio por su cuenta, y **el default era
pisar**: `CKMMonitor.__init__` hace `state.mkdir(parents=True, exist_ok=True)`,
que sobre un directorio que ya existe sigue de largo sin decir nada. Lo mismo
en los drivers de `experiments/`, que escriben su `<nombre>_resultado.json` con
ruta fija. Mientras el directorio se elige a mano eso funciona; el día que dos
corridas eligen el mismo nombre, la segunda se lleva la primera y **no queda
registro de que pasó**.

Lo que esto cierra no es un descuido: es que *no existía el lugar* donde la
regla pudiera estar escrita una sola vez.

### Esto NO reemplaza a `preservar_estado()`, y la diferencia importa

`preservar_estado()` (`iap_chatroom/tests/test_caso_serie2_caso0.py`) es **la
otra punta del mismo problema**: mueve el estado anterior a `process/` *antes*
de correr, y la corrida **reusa el mismo directorio**. Este módulo hace lo
inverso: directorio **nuevo** siempre, y copia *después*.

Las dos cosas preservan la traza, y por caminos que no son equivalentes:

- `preservar_estado()` **mueve**, así que el estado anterior deja de estar donde
  estaba. Los 33 `process/*.bak_<epoch>_serie2_caso0` del repo existen por eso,
  y son la traza de seis corridas. Lo que *no* preserva es lo que no esté en su
  tupla `ARCHIVOS_DE_ESTADO`: eso se queda y lo hereda la corrida siguiente
  —el hueco que el vivo del intento 6 dejó a la vista con
  `calibrate_segment.json`—.
- `copy_run_to_process()` **copia el directorio entero**, sin lista de nombres,
  así que no puede tener ese hueco. Y como el directorio es nuevo, no hay nada
  que heredar.

**Con el mecanismo oneshot, `preservar_estado()` queda sin nada que preservar**
en el camino nuevo: un directorio recién creado está vacío, y el `--reset` pasa
a ser un no-op cuyo resultado es el mismo. **No se borra:** sigue siendo el
camino del `state_dir` que ya existe (`experiments/_state_S2-C0`, que hoy tiene
el estado del intento 6) y del `--modo CONTINUA`, que acumula a propósito.

### `process/<nombre>_<UTC>/`, que es la convención que ya estaba

El destino sigue el nombre que dejó la copia a mano del 6 nov 2026,
`process/state_S2-C0_intento6_20261106T043301Z/`: `<run_name>_<sello UTC>`. No
se inventa un esquema nuevo para que las copias de antes y las de ahora se
lean juntas.

El destino **también** pasa por `create_run_dir()`: una copia que pisa otra
copia tendría el problema que este módulo viene a cerrar.

### Qué no hace

- **No borra nada, nunca.** Ni el directorio de la corrida, ni el destino, ni
  en el camino de error. Es la condición para aplicar M.M. y NEWTON: sin el
  estado de aquel momento no se puede ver si hubo coherencia.
- **No elige el nombre de la corrida.** Lo declara quien corre, y queda en el
  nombre del directorio de `process/`.
- **No toca el reloj del sistema.** El sello sale de `datetime.now(timezone.utc)`
  al momento de copiar, salvo que se le pase `when` —que está para los tests—.
"""

from __future__ import annotations

import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable, Optional

# La raíz del repo: este archivo vive en `iap_chatroom/`.
ROOT = Path(__file__).resolve().parent.parent

# Donde van las copias. Es el directorio de la traza del repo, el mismo que usa
# `preservar_estado()`.
PROCESS_DIR = ROOT / "process"

# El formato del sello, el de `process/state_S2-C0_intento6_20261106T043301Z/`.
STAMP_FORMAT = "%Y%m%dT%H%M%SZ"

# Lo que se acepta en un `run_name`. Va a ser un nombre de directorio, así que
# nada de separadores ni de `..`: un nombre de corrida no elige dónde escribir.
_RUN_NAME_OK = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


class RunDirExists(FileExistsError):
    """
    La carpeta de destino de la corrida **ya existe**, y la corrida no arranca.

    Es una excepción propia y no un `FileExistsError` pelado para que quien
    llama pueda distinguir *"esto ya corrió"* de cualquier otro choque con el
    sistema de archivos, y para que el mensaje diga **cuál** es el directorio
    sin que haya que leerlo del traceback.
    """


def utc_stamp(when: Optional[datetime] = None) -> str:
    """
    El sello de la copia: `20261106T043301Z`, en UTC.

    `when` está para los tests, que necesitan un sello que no se mueva. Sin él
    sale del reloj al momento de llamar.
    """
    momento = when or datetime.now(timezone.utc)
    return momento.astimezone(timezone.utc).strftime(STAMP_FORMAT)


def create_run_dir(path: "str | Path") -> Path:
    """
    **Regla (a).** Crea el directorio de la corrida, que **no tiene que
    existir**.

    Si existe —aunque esté vacío—, levanta `RunDirExists` nombrándolo, y la
    corrida no arranca. No se pisa, no se limpia y no se reusa: reusar es lo
    que hace que una corrida se lleve a la anterior sin dejar registro.

    Los directorios padre **sí** se crean si faltan (`experiments/`, `process/`
    y los suyos existen siempre; el que no existe es el de la corrida). Es el
    único `mkdir` con `parents=True` de este módulo, y no lleva
    `exist_ok=True`.

    Devuelve el `Path` ya creado.
    """
    destino = Path(path)
    if destino.exists():
        raise RunDirExists(
            f"el directorio de la corrida ya existe y no se pisa: {destino}. "
            f"Elegí un nombre nuevo, o —si lo que querés es acumular sobre lo "
            f"que hay— declaralo y no pases por create_run_dir()."
        )
    destino.mkdir(parents=True)
    return destino


def run_path(run_dir: "str | Path", name: str) -> Path:
    """
    **Regla (b).** La ruta de una salida, **adentro** del directorio de la
    corrida.

    Existe para que un log o un resultado no se escriba al lado por descuido:
    `run_path(d, "server.log")` en lugar de `experiments/_server_<fecha>.log`.
    Levanta `ValueError` si `name` se iría del directorio (`..`, una ruta
    absoluta), porque entonces no sería una salida de esta corrida.

    **No crea el archivo ni el directorio**: sólo resuelve la ruta.
    """
    base = Path(run_dir).resolve()
    candidato = (base / name).resolve()
    if candidato == base or base not in candidato.parents:
        raise ValueError(
            f"{name!r} se iría del directorio de la corrida ({base}). "
            f"Una salida de la corrida se escribe adentro."
        )
    return candidato


def copy_run_to_process(
    run_dir: "str | Path",
    run_name: str,
    *,
    extra_files: Optional[Iterable["str | Path"]] = None,
    process_dir: "str | Path | None" = None,
    when: Optional[datetime] = None,
) -> Path:
    """
    **Reglas (c) y (d).** Copia lo generado a
    `process/<run_name>_<sello UTC>/`, y devuelve ese directorio.

    - **Copia, no mueve.** El directorio de la corrida queda exactamente como
      estaba: el que corrió puede seguir mirándolo.
    - **El directorio entero**, sin lista de nombres. Una lista se queda vieja
      el día que nace un archivo nuevo, que es el hueco que ya tuvo
      `preservar_estado()` con `calibrate_segment.json`.
    - **`extra_files`** es la regla (d): los archivos generados *fuera* del
      directorio —el log del server, el log del driver— se copian a un
      subdirectorio `outside/` del destino, para que se vea que no estaban
      adentro. Un archivo que falta no se traga: levanta `FileNotFoundError`.
    - **El destino pasa por `create_run_dir()`**, así que una copia no puede
      pisar otra. Dos copias de la misma corrida en el mismo segundo levantan
      `RunDirExists`, y eso es correcto: son dos cosas distintas con el mismo
      nombre.

    `process_dir` y `when` están para los tests. Los defaults son
    `process/` y el reloj.
    """
    origen = Path(run_dir)
    if not origen.is_dir():
        raise FileNotFoundError(
            f"no hay directorio de corrida que copiar: {origen}"
        )
    if not _RUN_NAME_OK.match(run_name):
        raise ValueError(
            f"run_name inválido: {run_name!r}. Va a ser un nombre de "
            f"directorio: letras, dígitos, punto, guion y guion bajo, "
            f"empezando por letra o dígito."
        )

    base = Path(process_dir) if process_dir is not None else PROCESS_DIR
    destino = create_run_dir(base / f"{run_name}_{utc_stamp(when)}")

    # `dirs_exist_ok=True` porque `create_run_dir()` acaba de crear el destino.
    # No afloja la regla (a): la verificación ya pasó, y es una línea más abajo.
    shutil.copytree(origen, destino, dirs_exist_ok=True)

    for suelto in extra_files or ():
        archivo = Path(suelto)
        if not archivo.is_file():
            raise FileNotFoundError(
                f"extra_files nombra algo que no es un archivo: {archivo}"
            )
        afuera = destino / "outside"
        afuera.mkdir(exist_ok=True)
        shutil.copy2(archivo, afuera / archivo.name)

    return destino
