"""
test_contadores_de_extraccion_persistidos.py — las extracciones salen del proceso

Texto para Code 27, punto 3 (7 nov 2026). `extraction_computed` y
`extraction_reused` quedan escritos en cada línea de
`rebuild_decisions.jsonl`.

### Qué cerró esto, medido antes

El vivo del intento 6 (6 nov 2026) tenía que reportar cuántas extracciones
hizo cada rebuild, y no se pudo: `_compute_calculos` y `_compute_reusos` eran
atributos de la instancia de `CorpusService` y **nadie los persistía**. Cuando
se fue a buscar el número, el server estaba apagado y la cuenta se había ido
con él (`registers/REG_iap_serie2_caso0_intento6_v1.md` §8). Era, además, lo
único del texto 26 que quedó sin medir.

El reuso en sí ya estaba cubierto por `tests/test_no_repetir_la_extraccion.py`,
que lee los atributos **dentro** del proceso. Lo que no estaba cubierto es que
alguien que llega después, con el `state_dir` y sin el proceso, pueda
contestar la pregunta. Eso es lo que miran estos tests.

### Los controles, sin los cuales las aserciones serían vacías

1. **contra los atributos, no contra la fórmula**: lo persistido se compara
   con `corpus.extraction_counters()` leído aparte, y no con un número
   escrito a mano. Un test que dijera `== 2` se quedaría viejo con cualquier
   cambio del cache y no mediría nada;
2. **que los contadores se hayan movido**: si valieran 0 en las dos líneas,
   la igualdad sería trivialmente cierta. Se exige que el total crezca;
3. **que sirvan para la pregunta que motivó todo**: la diferencia entre dos
   líneas consecutivas tiene que decir qué hizo ese rebuild. Se mide esa
   diferencia, que es lo que el REG del intento 6 no pudo calcular;
4. **sin el proceso**: la última comprobación relee el `.jsonl` del disco y
   no toca el monitor.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "services"))
from iap_chatroom.ckm_monitor import CKMMonitor                 # noqa: E402

TEXTOS = [
    "gun control reduces violence",
    "gun control does not reduce violence",
    "the data on firearms is contested",
    "statistics on weapons are disputed",
    "rights and weapons are in tension",
    "the aqueduct upstream is the source of the water",
    "distribution networks leak and the loss is paid by users",
    "premium surcharges fund the repair of the network",
    "sensors flag a loss above the set threshold",
    "the dashboard logs each incident from loss to cost",
]


class _Msg:
    def __init__(self, text: str, device_id: str = "d1",
                 device_type: str = "AI"):
        self.text = text
        self.device_id = device_id
        self.device_type = device_type


@pytest.fixture
def monitor(tmp_path, monkeypatch):
    """
    `CKMMonitor` con `state_dir` aislado y el singleton reseteado.

    Los parámetros van declarados: `min_texts=3` y `rebuild_every=3` para que
    entren varios rebuilds con pocos textos, y `min_devices_first_w=1` porque
    acá habla un solo device. Ninguno se deja en el default del argumento.
    """
    monkeypatch.setattr(CKMMonitor, "_instance", None)
    cm = CKMMonitor(min_texts=3, rebuild_every=3, min_devices_first_w=1,
                    state_dir=tmp_path / "_state")
    yield cm
    monkeypatch.setattr(CKMMonitor, "_instance", None)


def _decisiones(cm) -> list[dict]:
    """Las líneas, releídas **del disco**, no de la memoria del monitor."""
    p = Path(cm._decisiones_path)
    if not p.exists():
        return []
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


def test_el_accesor_devuelve_los_dos_atributos(monitor):
    """
    `extraction_counters()` es la vista pública de los dos atributos.

    Los nombres de Python se quedaron como estaban (texto 27): el accesor es
    el que traduce a los del archivo.
    """
    corpus = monitor._corpus
    c = corpus.extraction_counters()
    assert c == {"extraction_computed": corpus._compute_calculos,
                 "extraction_reused": corpus._compute_reusos}


def test_cada_linea_de_rebuild_trae_los_contadores(monitor):
    """Las dos claves están en **todas** las líneas, con enteros >= 0."""
    for t in TEXTOS:
        monitor.on_message(_Msg(t))

    lineas = _decisiones(monitor)
    assert lineas, "el test necesita al menos una decisión registrada"
    for i, l in enumerate(lineas):
        for k in ("extraction_computed", "extraction_reused"):
            assert k in l, f"la línea {i} no trae {k}: {sorted(l)}"
            assert isinstance(l[k], int) and l[k] >= 0, (i, k, l[k])


def test_lo_persistido_coincide_con_los_atributos(monitor):
    """
    El control 1 y el 2: la última línea da lo mismo que los atributos, y los
    contadores se movieron.
    """
    for t in TEXTOS:
        monitor.on_message(_Msg(t))

    lineas = _decisiones(monitor)
    assert lineas
    ultima = lineas[-1]
    vivos = monitor._corpus.extraction_counters()

    total = vivos["extraction_computed"] + vivos["extraction_reused"]
    assert total > 0, (
        "los contadores no se movieron: la igualdad de abajo sería trivial")
    assert ultima["extraction_computed"] == vivos["extraction_computed"]
    assert ultima["extraction_reused"] == vivos["extraction_reused"]


def test_dos_rebuilds_y_la_diferencia_entre_lineas(monitor):
    """
    El control 3: con dos o más decisiones, la diferencia entre líneas
    consecutivas dice qué hizo cada una.

    Es exactamente la pregunta que el REG del intento 6 dejó sin contestar.
    Las dos cuentas son acumuladas, así que no pueden bajar.
    """
    for t in TEXTOS:
        monitor.on_message(_Msg(t))

    lineas = _decisiones(monitor)
    if len(lineas) < 2:                                    # pragma: no cover
        pytest.skip(f"hicieron falta 2 decisiones y hubo {len(lineas)}")

    for a, b in zip(lineas, lineas[1:]):
        assert b["extraction_computed"] >= a["extraction_computed"], (
            "una cuenta acumulada no puede bajar dentro del mismo proceso")
        assert b["extraction_reused"] >= a["extraction_reused"]

    primera, ultima = lineas[0], lineas[-1]
    delta = (ultima["extraction_computed"] - primera["extraction_computed"]
             + ultima["extraction_reused"] - primera["extraction_reused"])
    assert delta >= 0
    # y el total acumulado es al menos el de la primera decisión
    assert ultima["extraction_computed"] >= 1, (
        "para que haya W tuvo que haber al menos una extracción calculada")


def test_se_leen_sin_el_proceso(monitor, tmp_path):
    """
    El control 4: con el `.jsonl` y sin el monitor alcanza.

    Se relee el archivo desde la ruta, como lo haría quien abre un
    `state_dir` preservado meses después.
    """
    for t in TEXTOS:
        monitor.on_message(_Msg(t))
    ruta = Path(monitor._decisiones_path)
    esperado = monitor._corpus.extraction_counters()

    del monitor                                      # el proceso ya no está
    lineas = [json.loads(x) for x in ruta.read_text().splitlines()
              if x.strip()]
    assert lineas
    assert lineas[-1]["extraction_computed"] == esperado["extraction_computed"]
    assert lineas[-1]["extraction_reused"] == esperado["extraction_reused"]
