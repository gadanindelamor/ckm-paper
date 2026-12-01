"""
`preservar_estado()` se lleva `calibrate_segment.json` del `state_dir`.

Texto para Code 27, punto 1 (7 nov 2026). Sin red y sin vivo: se le cambian a
`test_caso_serie2_caso0` su `STATE_DIR` y su `RAIZ` por directorios temporales
y se corre `preservar_estado()` sobre archivos de mentira.

## Qué se está cubriendo, y por qué este test y no otro

El vivo del intento 6 (6 nov 2026) dejó 11 archivos en el `state_dir` y la
tupla `ARCHIVOS_DE_ESTADO` listaba 11 nombres — pero no eran los mismos 11:
`calibrate_segment.json` estaba en el disco y no en la tupla, y
`rejected_attempts.jsonl` al revés. El `--reset` mueve **sólo** los nombres de
la tupla, así que el segmento de calibraciones de un intento se quedaba en el
`state_dir` y Monitor lo leía al arrancar el siguiente
(`ckm_monitor.py:335`), como contexto de una corrida que no era la suya.

Por eso el test no se conforma con "el archivo llegó a destino": verifica
también que **no quedó** en el `state_dir`, que es la mitad que importa. Y
compara la tupla contra los archivos que el `state_dir` tiene de verdad, que
es la comprobación que habría encontrado esto el día que el segmento nació
(texto 24, 3c) en vez de un vivo después.
"""

import importlib.util
import json
import sys
from pathlib import Path

import pytest

RAIZ_REPO = Path(__file__).resolve().parent.parent
CASO = RAIZ_REPO / "iap_chatroom/tests/test_caso_serie2_caso0.py"


def _cargar_caso():
    """
    El módulo del caso, importado por ruta.

    No es importable como `iap_chatroom.tests.test_caso_serie2_caso0` sin
    arrastrar el resto del paquete, y lo que este test necesita son dos
    constantes y una función.
    """
    if not CASO.exists():                                  # pragma: no cover
        pytest.skip(f"no está el caso: {CASO}")
    sys.path.insert(0, str(RAIZ_REPO))
    spec = importlib.util.spec_from_file_location("caso_s2c0_para_el_test",
                                                  CASO)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_el_segmento_esta_en_la_tupla():
    """`calibrate_segment.json` es uno de los nombres que el --reset mueve."""
    caso = _cargar_caso()
    assert "calibrate_segment.json" in caso.ARCHIVOS_DE_ESTADO, (
        "calibrate_segment.json tiene que estar en ARCHIVOS_DE_ESTADO: sin "
        "eso el --reset lo deja en el state_dir y las calibraciones de un "
        "intento entran como contexto del siguiente (texto 27, punto 1)"
    )


def test_preservar_estado_mueve_el_segmento_y_no_lo_deja(tmp_path,
                                                         monkeypatch):
    """
    Con un `calibrate_segment.json` en el `state_dir`, `preservar_estado()`
    lo deja en el destino y **el `state_dir` queda sin él**.
    """
    caso = _cargar_caso()
    state = tmp_path / "state"
    raiz = tmp_path / "raiz"
    state.mkdir()
    raiz.mkdir()

    segmento = {"calibraciones": {"abc123": {"estado": "no_calibrado"}},
                "nota": "de mentira, para el test"}
    (state / "calibrate_segment.json").write_text(
        json.dumps(segmento, ensure_ascii=False))
    (state / "corpus_state.json").write_text('{"W": []}')
    # uno que la tupla no lista: tiene que quedarse donde está
    (state / "no_es_del_estado.txt").write_text("x")

    monkeypatch.setattr(caso, "STATE_DIR", state)
    monkeypatch.setattr(caso, "RAIZ", raiz)

    movidos = caso.preservar_estado()

    destino = raiz / "process"
    nombres_movidos = [Path(m).name for m in movidos]
    del_segmento = [n for n in nombres_movidos
                    if n.startswith("calibrate_segment.json.bak_")]

    assert len(del_segmento) == 1, (
        f"preservar_estado() tenía que mover calibrate_segment.json una vez; "
        f"movió {nombres_movidos}")
    assert not (state / "calibrate_segment.json").exists(), (
        "quedó en el state_dir: ésta es la mitad que importa, porque un "
        "segmento que se queda lo hereda la corrida siguiente")
    guardado = json.loads((destino / del_segmento[0]).read_text())
    assert guardado == segmento, "el contenido cambió al moverlo"

    # lo que la tupla no lista no se toca, y eso también es parte del contrato
    assert (state / "no_es_del_estado.txt").exists()
    assert not (state / "corpus_state.json").exists()


def test_la_tupla_cubre_lo_que_dejo_el_ultimo_vivo():
    """
    La tupla contra los archivos que un vivo dejó de verdad.

    Se mide sobre la copia trackeada del intento 6
    (`process/state_S2-C0_intento6_20261106T043301Z/`), no sobre
    `experiments/_state_S2-C0/`, que lo pisa el próximo vivo. Si esa copia no
    está, el test se saltea diciéndolo: es una comprobación contra evidencia,
    y sin la evidencia no hay nada que comprobar.

    Al revés no se exige: un nombre de la tupla puede no aparecer en una
    corrida (`rejected_attempts.jsonl` no apareció en el intento 6) sin que
    eso sea un problema.
    """
    caso = _cargar_caso()
    copia = RAIZ_REPO / "process/state_S2-C0_intento6_20261106T043301Z"
    if not copia.is_dir():                                 # pragma: no cover
        pytest.skip(f"no está la copia del intento 6: {copia}")

    en_disco = sorted(p.name for p in copia.iterdir() if p.is_file())
    faltan = [n for n in en_disco if n not in caso.ARCHIVOS_DE_ESTADO]
    assert not faltan, (
        f"el vivo dejó archivos que ARCHIVOS_DE_ESTADO no lista y el --reset "
        f"no va a preservar: {faltan}")
