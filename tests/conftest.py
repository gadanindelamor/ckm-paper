"""
conftest.py — **la suite no escribe en el `state_dir` del repo**

### Por qué existe

El punto 3 de `serie2_caso0` hizo que `ChatChannel` y `AutonomousDevice`
escriban lo suyo en el `state_dir` de la corrida, y que ese directorio lo
declare `CKMMonitor.__init__` para todo el proceso (`run_store.set_state_dir`).

En la suite eso tiene una consecuencia que **medí al pasar**: un test que
construye `CKMMonitor()` sin `state_dir` deja el del default —
`iap_chatroom/_state/`, el corpus de agosto, que es traza y no se toca— como
directorio del proceso. Los tests siguientes que publican en un canal
escribían ahí: aparecieron `channel_messages.jsonl` y `channel_ticks.jsonl` en
el `_state` del repo, con tres líneas de dos tests distintos. No rompió nada y
no es inofensivo: es el estado acumulándose entre corridas sin que nadie lo
declare, que es exactamente lo que F3a vino a cerrar.

### Qué hace

Antes de cada test, `run_store` vuelve a *"nadie lo pidió"*. Un test que
quiera escritura fija su directorio —construyendo su `CKMMonitor` con
`tmp_path`, o llamando a `run_store.set_state_dir`—; el que no, no escribe en
ninguna parte. Y después de cada test se vuelve a limpiar, para que el
directorio de un test no sobreviva al `tmp_path` que ya no existe.

**No se desactiva la escritura**: se desactiva el *default heredado*. Los tests
del punto 3 fijan su directorio y verifican los archivos; si esto apagara el
mecanismo, esos tests pasarían sin medir nada.

### La guarda, ampliada a los directorios donde una corrida escribe (11 nov 2026)

Punto (2) del texto 30 v3.1: *"la suite: ningún test escribe fuera de un
directorio propio de la corrida"*. El guardia de `iap_chatroom/_state/` ya
estaba; lo que faltaba era el resto de los lugares donde una corrida deja
cosas: la **raíz del repo** —donde aparecieron `monitor_trajectory.jsonl` y
`baseline_d_ckm.json`, escritos fuera de todo `state_dir`—, `experiments/` y
`process/`.

**Medido antes de escribir esto** (11 nov 2026, 1008 tests): la suite **no
dejaba nada** en el repo. Así que esta guarda no corrige ningún test: fija lo
que hoy es verdad, para que el día que deje de serlo se vea **en qué test** y
no tres semanas después en un `git status`.

**No es recursiva**, a propósito: compara las entradas de cada directorio
—nombre y tamaño del archivo, nombre del subdirectorio— y no baja. Bajar por
`process/` en cada uno de 1008 tests costaría más que lo que mide. Un archivo
nuevo dos niveles adentro no lo ve; uno nuevo en los cuatro lugares donde esto
ya pasó, sí.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from iap_chatroom import run_store  # noqa: E402


# El `_state` del repo: el corpus de agosto. **Traza, y no se toca** — 8 de sus
# 12 textos son joins, que es la condición en la que corrió la serie congelada.
_STATE_DEL_REPO = RAIZ / "iap_chatroom" / "_state"

# Los directorios donde **una corrida** escribe, y que por eso ningún test
# puede tocar. El `_state` del repo va primero porque es el que ya se escribió
# dos veces.
_DIRS_DE_CORRIDA = (
    _STATE_DEL_REPO,
    RAIZ,                      # la raíz: ahí quedaron monitor_trajectory.jsonl
    RAIZ / "experiments",      # y los _state_* y los <driver>_resultado.json
    RAIZ / "process",          # la traza, y el destino de las copias
)


def foto_de_los_dirs(dirs) -> dict:
    """
    Entrada por entrada de cada directorio, por su ruta. **No recursiva.**

    Un directorio entra con `-1`; un archivo, con su tamaño, para que un
    *append* sobre un archivo que ya estaba tampoco pase. Dos fotos distintas
    dicen que algo escribió en el medio.

    `dirs` es parámetro y no la constante del módulo para que esto se pueda
    medir sin escribir en el repo: lo hace
    `tests/test_conftest_guarda_los_dirs_de_corrida.py`.
    """
    foto: dict = {}
    for d in dirs:
        d = Path(d)
        if not d.is_dir():
            continue
        for q in d.iterdir():
            try:
                foto[str(q)] = q.stat().st_size if q.is_file() else -1
            except OSError:
                # Desapareció entre el `iterdir` y el `stat`: lo movió algo de
                # afuera de la suite, y no es asunto de este guardia.
                continue
    return foto


@pytest.fixture(autouse=True)
def _run_store_aislado():
    """`run_store` arranca y termina cada test sin directorio fijado."""
    run_store.set_state_dir(None)
    run_store.reset_failures()
    yield
    run_store.set_state_dir(None)
    run_store.reset_failures()


@pytest.fixture(autouse=True)
def _el_state_del_repo_no_se_toca():
    """
    **Ningún test agrega archivos al `_state` del repo.**

    No es una precaución teórica: pasó dos veces mientras escribía el punto 3.
    La segunda fue por un test que importa `iap_chatroom.mcp_server`, y ese
    import construye el `CKMMonitor` por default, que fija el `state_dir` del
    proceso en `iap_chatroom/_state/`. El `_run_store_aislado` resetea **antes**
    del test, y el import ocurre **dentro**: cinco archivos nuevos en el corpus
    de agosto, y los encontré mirando `git status` por otra razón.

    Así que el guardia va acá y no en mi memoria. Compara el directorio antes y
    después de cada test y **falla nombrando los archivos**, con el nombre del
    test que los dejó. Un test que necesite escribir fija su directorio
    (`tmp_path`); el que no lo haga, se entera.

    **Compara nombre Y tamaño, no sólo nombre.** La primera versión miraba el
    listado, y eso deja pasar lo que importa: una vez que el archivo existe —lo
    dejó una corrida anterior, o la misma suite corriendo dos veces—, el
    nombre ya está en `antes` y **el crecimiento no se ve**. Fue lo que pasó:
    el archivo volvió a aparecer con 828 verdes y ningún test rojo, porque la
    corrida que lo creó fue otra. Con el tamaño adentro, un append también
    falla.

    **No se borra nada**: fallar es el punto. Borrar en silencio dejaría el
    mecanismo intacto y la próxima vez aparecerían nombres distintos.
    """
    antes = foto_de_los_dirs(_DIRS_DE_CORRIDA)
    yield
    despues = foto_de_los_dirs(_DIRS_DE_CORRIDA)
    nuevos = sorted(n for n in despues if n not in antes)
    crecieron = sorted(n for n, t in despues.items()
                       if n in antes and t != antes[n])
    assert not nuevos and not crecieron, (
        f"este test escribió en un directorio de corrida del repo — nuevos: "
        f"{nuevos}, modificados: {crecieron}. Esos directorios son la traza "
        f"(`iap_chatroom/_state/` es el corpus de agosto) y el lugar donde "
        f"escribe un vivo. Un test escribe en su `tmp_path`, o en un "
        f"directorio propio hecho con `iap_chatroom.run_dir.create_run_dir()` "
        f"— importar iap_chatroom.mcp_server ya apunta el state_dir al default."
    )
