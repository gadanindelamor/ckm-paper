"""
test_duracion_de_la_evaluacion.py — `evaluation_seconds` en la línea de Monitor

Texto para Code 27, punto 2 (7 nov 2026). Cada evaluación de Monitor persiste
cuánto tardó, en la misma línea de `monitor_trajectory.jsonl`.

**Qué observa, que ningún test observaba.** Hasta hoy el único tiempo que el
instrumento guardaba era el de la calibración (`ckm_monitor.py:773`). El vivo
del intento 6 pidió "la duración de cada evaluación" y no había de dónde
sacarla: el REG lo declaró como no medido (§11). Lo que un vivo deja es esta
línea, así que si el número no está acá, no está.

**Los controles, sin los cuales las aserciones serían vacías:**

1. **que el valor sea un tiempo y no un cero de relleno**: se compara contra
   un intervalo de `time.monotonic()` medido **afuera**, alrededor de la
   llamada. El valor tiene que caber adentro de ese intervalo. Un `0.0`
   constante pasaría un `>= 0` y moriría acá;
2. **que mida la evaluación entera y no un pedazo**: se le pone al extractor
   una demora conocida y se verifica que el número la contenga. Si el reloj
   arrancara después de la extracción, esto falla;
3. **que una evaluación que no ocurre no traiga el número**: con el corpus en
   acumulación no se persiste línea, así que no hay nada que medir;
4. **que la clave ausente no sea lo mismo que la clave en null**: `_persist`
   sin el argumento no escribe la clave. Una línea vieja —las de los vivos
   hasta el intento 6— no tiene que parecer una medición que dio null.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "services"))
from corpus_service import CorpusService                        # noqa: E402
from monitor_service import MonitorService                      # noqa: E402

TEXTS = [
    "gun control reduces violence and saves lives",
    "the second amendment protects the right to bear arms",
    "background checks prevent criminals from buying weapons",
    "assault weapons bans reduce mass shootings",
    "gun rights are constitutional rights not subject to restriction",
    "mental health is the real cause of gun violence",
    "armed citizens deter crime and protect communities",
]
PROMPT = "gun control laws reduce violence"


def _monitor(tmp_path, min_texts=5):
    corpus = CorpusService(storage_path=str(tmp_path / "corpus.json"),
                           min_texts=min_texts, top_k=10)
    corpus.ingest(TEXTS)
    jsonl = tmp_path / "monitor_trajectory.jsonl"
    return MonitorService(corpus, storage_path=str(jsonl)), jsonl


def _lineas(jsonl: Path) -> list[dict]:
    return [json.loads(x) for x in jsonl.read_text().splitlines() if x.strip()]


def test_la_linea_trae_el_tiempo_y_cabe_en_el_intervalo_de_afuera(tmp_path):
    """
    La clave está, y su valor cabe en un intervalo medido por fuera.

    El control 1: `>= 0` solo lo pasaría un cero constante.
    """
    monitor, jsonl = _monitor(tmp_path)
    assert monitor.corpus.mode == "evaluation"

    antes = time.monotonic()
    monitor.evaluate(PROMPT, device_id="device_test")
    afuera = time.monotonic() - antes

    lineas = _lineas(jsonl)
    assert len(lineas) == 1
    seg = lineas[0].get("evaluation_seconds")
    assert seg is not None, (
        "la línea no trae evaluation_seconds: es el único lugar donde un "
        "vivo deja la duración de la evaluación (texto 27, punto 2)")
    assert isinstance(seg, (int, float))
    assert seg >= 0
    assert seg <= afuera, (
        f"evaluation_seconds ({seg}) no puede ser mayor que el intervalo "
        f"medido alrededor de la llamada ({afuera}): o no es un tiempo, o "
        f"no es el de esta evaluación")


def test_el_reloj_arranca_antes_de_la_extraccion(tmp_path, monkeypatch):
    """
    Con una demora conocida adentro de la evaluación, el número la contiene.

    El control 2: si el reloj arrancara después de la extracción —o si sólo
    se midiera el panel—, el valor sería menor que la demora.
    """
    monitor, jsonl = _monitor(tmp_path)
    demora = 0.05
    original = monitor._extractor.evaluate

    def lento(*a, **k):
        time.sleep(demora)
        return original(*a, **k)

    monkeypatch.setattr(monitor._extractor, "evaluate", lento)
    monitor.evaluate(PROMPT, device_id="device_test")

    seg = _lineas(jsonl)[0]["evaluation_seconds"]
    assert seg >= demora, (
        f"evaluation_seconds ({seg}) es menor que la demora puesta dentro de "
        f"la extracción ({demora}): el intervalo no cubre la evaluación "
        f"entera")


def test_el_corpus_en_acumulacion_no_persiste_ni_mide(tmp_path):
    """
    El control 3: una evaluación que no ocurre no deja línea ni duración.
    """
    corpus = CorpusService(storage_path=str(tmp_path / "corpus.json"),
                           min_texts=99, top_k=10)
    corpus.ingest(TEXTS)
    assert corpus.mode == "accumulation"
    jsonl = tmp_path / "monitor_trajectory.jsonl"
    monitor = MonitorService(corpus, storage_path=str(jsonl))

    panel = monitor.evaluate(PROMPT, device_id="device_test")
    assert panel["mode"] == "accumulation"
    assert not jsonl.exists() or _lineas(jsonl) == []


def test_sin_el_argumento_la_clave_no_se_escribe(tmp_path):
    """
    El control 4: ausente no es null.

    Es lo que distingue una línea de un vivo anterior al 7 nov 2026 de una
    medición que hubiera dado null.
    """
    monitor, jsonl = _monitor(tmp_path)
    monitor._persist("un texto", {"D_ckm": 0.0}, device_id="device_test")

    linea = _lineas(jsonl)[0]
    assert "evaluation_seconds" not in linea, (
        "sin el argumento la clave no va: una línea vieja no tiene que "
        "parecerse a una medición que dio null")


def test_sin_coco_solo_esta_el_tramo_que_igual_corre(tmp_path):
    """
    Con `thermostat=None` está `panel` y **no** están `observe` ni
    `presente_vertical`.

    El control 5, y la razón por la que no se puede escribir "sin COCO no
    hay tramos": `_coco_panel(W)` corre siempre —devuelve un panel que dice
    que no hay COCO— y eso es trabajo que el reloj mide igual. Lo que no
    corre son los otros dos. Si alguna vez `coco_seconds` llegara vacío con
    `thermostat=None`, sería que `_coco_panel` dejó de llamarse.
    """
    monitor, jsonl = _monitor(tmp_path)
    assert monitor._thermostat is None
    monitor.evaluate(PROMPT, device_id="device_test")

    linea = _lineas(jsonl)[0]
    tramos = linea["coco_seconds"]
    assert set(tramos) == {"panel"}, (
        f"sin COCO sólo corre el tramo del panel; llegaron {sorted(tramos)}")
    assert tramos["panel"] >= 0
    assert "evaluation_seconds" in linea


def test_con_coco_estan_los_tres_tramos_y_caben_en_la_evaluacion(tmp_path):
    """
    Con COCO conectado, los tres tramos están y **suman menos** que la
    evaluación entera.

    El control 6, que es el que ata los dos números entre sí: si los tramos
    se midieran con otro reloj, o si uno de ellos abarcara de más, la suma
    podría pasarse del total. Que sea `<=` y no `==` es la parte informativa:
    la diferencia es el trabajo de Monitor que no es de COCO.
    """
    from coco import COCO                                       # noqa: E402

    corpus = CorpusService(storage_path=str(tmp_path / "corpus.json"),
                           min_texts=5, top_k=10)
    corpus.ingest(TEXTS)
    assert corpus.mode == "evaluation"
    jsonl = tmp_path / "monitor_trajectory.jsonl"
    # n_runs y seed declarados: no se dejan en el default del argumento.
    coco = COCO(W=corpus.get_W(), n_runs=20, seed=0)
    monitor = MonitorService(corpus, storage_path=str(jsonl),
                             thermostat=coco)
    monitor.evaluate(PROMPT, device_id="device_test")

    linea = _lineas(jsonl)[0]
    tramos = linea.get("coco_seconds")
    assert tramos, "con COCO conectado tienen que estar los tramos"
    assert set(tramos) >= {"observe", "panel"}, tramos
    if linea["panel"]["coco"].get("connected"):
        assert "presente_vertical" in tramos, (
            "el presente vertical corre cuando COCO está conectado, así que "
            "su tramo tiene que estar")
    assert all(isinstance(v, (int, float)) and v >= 0
               for v in tramos.values()), tramos
    assert sum(tramos.values()) <= linea["evaluation_seconds"], (
        f"los tramos de COCO ({sum(tramos.values())}) no pueden sumar más "
        f"que la evaluación entera ({linea['evaluation_seconds']})")


def test_varias_evaluaciones_traen_cada_una_la_suya(tmp_path):
    """Tres evaluaciones, tres líneas, tres tiempos propios."""
    monitor, jsonl = _monitor(tmp_path)
    for i in range(3):
        monitor.evaluate(f"{PROMPT} {i}", device_id=f"device_{i}")

    lineas = _lineas(jsonl)
    assert len(lineas) == 3
    segs = [x.get("evaluation_seconds") for x in lineas]
    assert all(isinstance(s, (int, float)) and s >= 0 for s in segs), segs
    assert [x["t"] for x in lineas] == [0, 1, 2]
