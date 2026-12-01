"""
test_segmento_de_calibrate.py — el segmento guarda TODAS, sobrevive a la
recarga, y Monitor lo lee sin regular nada

Texto para Code 24, punto 3. Viene de lo que se midió en el intento 5: el lugar
guardaba **la última** calibración y la pisaba, así que *"una tercera habría
borrado a la segunda sin dejar traza"* (BANDEJA, 4 nov; REG del intento 5 §10).

Los tres tests que pide el texto, con sus controles:

1. **tres calibraciones sobre tres W y las tres quedan.** Control: la misma W
   recalibrada **reemplaza** su entrada y no agrega una —si el segmento sólo
   creciera, "todas" no diría nada—, y la vigente sigue siendo la última.
2. **recarga**: `to_dict` → `from_dict` devuelve las tres. Control: un estado
   **sin** la clave (como los guardados antes del 5 nov) recarga con segmento
   vacío y no inventa ninguna.
3. **Monitor lee el contexto y no cambia ninguna cantidad suya.** Control: el
   **mismo** panel con y sin segmento, comparado clave por clave fuera de
   `contexto_calibrate`. Sin esta comparación, "no regula nada" sería una
   afirmación sobre la intención y no sobre el código.

Y el de 3a: el segmento **sólo acepta la forma que produce `calibrate`**.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "services"))
from calibrate import calibrate, registro_nulo                  # noqa: E402
from ckm_landscape_config import CKMlandscapeConfig              # noqa: E402
from corpus_service import CorpusService                         # noqa: E402
from monitor_service import MonitorService                       # noqa: E402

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


def _W(n: int = 10, seed: int = 7) -> np.ndarray:
    rng = np.random.default_rng(seed)
    A = rng.uniform(-1.0, 1.0, size=(n, n))
    W = (A + A.T) / 2.0
    np.fill_diagonal(W, 0.0)
    return W


def _registro(sha: str, *, n_runs: int = 30) -> dict:
    """Un registro **de `calibrate` de verdad**, no un dict a mano."""
    r = calibrate(_W(seed=abs(hash(sha)) % 1000), w_sha=sha,
                  n_runs=n_runs, seed=0)
    return {**r, "w_sha": sha, "duration_s": 0.01, "blocking": True}


@pytest.fixture
def corpus(tmp_path):
    c = CorpusService(storage_path=str(tmp_path / "corpus.json"),
                      min_texts=5, top_k=10)
    c.ingest(TEXTS)
    return c


# ── 3b: todas quedan ────────────────────────────────────────────────────────

def test_tres_calibraciones_sobre_tres_W_y_las_tres_quedan() -> None:
    cfg = CKMlandscapeConfig(sampling_mode="uniform")
    for sha in ("w_uno", "w_dos", "w_tres"):
        cfg.registrar_calibracion(_registro(sha))

    assert list(cfg.calibraciones) == ["w_uno", "w_dos", "w_tres"]
    assert cfg.calibracion["w_sha"] == "w_tres", "la vigente es la última"
    for sha in ("w_uno", "w_dos", "w_tres"):
        assert cfg.calibracion_de(sha)["w_sha"] == sha
    assert cfg.calibracion_de("una_W_que_nunca_se_calibro") is None


def test_recalibrar_la_misma_W_reemplaza_su_entrada() -> None:
    """
    Control de "todas": el segmento guarda una por **W**, no una por llamada.
    Si creciera por llamada, el test de arriba pasaría igual y no diría nada.
    """
    cfg = CKMlandscapeConfig(sampling_mode="uniform")
    cfg.registrar_calibracion(_registro("w_uno", n_runs=30))
    cfg.registrar_calibracion(_registro("w_dos", n_runs=30))
    primera = cfg.calibracion_de("w_uno")["condiciones"]["n_runs"]
    cfg.registrar_calibracion(_registro("w_uno", n_runs=31))

    assert list(cfg.calibraciones) == ["w_dos", "w_uno"], (
        "la reemplazada va al final: el orden sigue siendo el de registro")
    assert len(cfg.calibraciones) == 2
    assert primera == 30
    assert cfg.calibracion_de("w_uno")["condiciones"]["n_runs"] == 31
    assert cfg.calibracion["w_sha"] == "w_uno"


def test_None_deja_sin_vigente_y_no_borra_la_traza() -> None:
    """`None` es "no hubo registro", no "borrá lo anterior"."""
    cfg = CKMlandscapeConfig(sampling_mode="uniform")
    cfg.registrar_calibracion(_registro("w_uno"))
    cfg.registrar_calibracion(None)
    assert cfg.calibracion is None
    assert list(cfg.calibraciones) == ["w_uno"]


# ── 3a: la forma que produce calibrate, y nada más ──────────────────────────

@pytest.mark.parametrize("malo,motivo", [
    ({"otra": "cosa"}, "sin las tres claves"),
    ({"valores": {}, "estado": "inventado",
      "condiciones": {"w_sha": "x"}}, "estado desconocido"),
    ({"valores": {}, "estado": "calibrado", "condiciones": {}}, "sin w_sha"),
    ({"valores": {}, "estado": "calibrado", "condiciones": "no un dict"},
     "condiciones no es dict"),
    ("ni un dict", "no es dict"),
])
def test_el_segmento_solo_acepta_la_forma_de_calibrate(malo, motivo) -> None:
    cfg = CKMlandscapeConfig(sampling_mode="uniform")
    with pytest.raises(ValueError):
        cfg.registrar_calibracion(malo)
    assert cfg.calibraciones == {}, f"no tenía que entrar nada ({motivo})"


def test_acepta_el_registro_nulo_y_las_claves_del_sobre_del_canal() -> None:
    """
    Control del chequeo: lo que **sí** produce `calibrate` entra, incluido
    `registro_nulo` y el sobre que le agrega el canal. Un chequeo que rechazara
    esto estaría de más.
    """
    cfg = CKMlandscapeConfig(sampling_mode="uniform")
    cfg.registrar_calibracion(registro_nulo("sin_W", w_sha="w_cero"))
    assert cfg.calibracion_de("w_cero")["estado"] == "nulo_calibrado"
    # sin w_sha: `calibrate(None)` es un registro legítimo
    cfg.registrar_calibracion(registro_nulo("sin_W"))
    assert cfg.calibracion_de(None)["estado"] == "nulo_calibrado"
    assert "sin_w_sha" in cfg.calibraciones


# ── 3c: sobrevive a la recarga ──────────────────────────────────────────────

def test_el_segmento_sobrevive_a_la_recarga() -> None:
    cfg = CKMlandscapeConfig(sampling_mode="uniform")
    for sha in ("w_uno", "w_dos", "w_tres"):
        cfg.registrar_calibracion(_registro(sha))

    otra = CKMlandscapeConfig.from_json(cfg.to_json())
    assert list(otra.calibraciones) == ["w_uno", "w_dos", "w_tres"]
    assert otra.calibracion["w_sha"] == "w_tres"
    assert otra.calibracion_de("w_dos") == cfg.calibracion_de("w_dos")


def test_un_estado_sin_la_clave_recarga_vacio_y_no_inventa() -> None:
    """Control: un `to_dict` de antes del 5 nov no tiene `calibraciones`."""
    cfg = CKMlandscapeConfig(sampling_mode="uniform")
    cfg.registrar_calibracion(_registro("w_uno"))
    d = cfg.to_dict()
    del d["calibraciones"]
    otra = CKMlandscapeConfig.from_dict(d)
    assert otra.calibraciones == {}
    assert otra.calibracion is None


def test_el_indice_tiene_que_ser_el_w_sha_del_registro() -> None:
    """Un segmento que llega del disco con la clave movida no se acepta."""
    reg = _registro("w_uno")
    with pytest.raises(ValueError, match="el índice"):
        CKMlandscapeConfig(sampling_mode="uniform",
                           calibraciones={"otro_sha": reg})


# ── 3d: Monitor lo lee como contexto y no regula nada ───────────────────────

def _panel_con(corpus, tmp_path, *, con_segmento: bool):
    tmp_path.mkdir(parents=True, exist_ok=True)
    cfg = CKMlandscapeConfig.create(corpus.get_W(), sampling_mode="uniform",
                                    n_runs=40, seed=0)
    if con_segmento:
        # la calibración **de esta W**, que es la que Monitor va a mirar
        cfg.registrar_calibracion(_registro(corpus.w_sha()))
        cfg.registrar_calibracion(_registro("otra_W_cualquiera"))
    m = MonitorService(corpus, storage_path=str(tmp_path / "m.jsonl"),
                       landscape_config=cfg,
                       coco_config={"track_landscape": True})
    return m.evaluate(PROMPT)


def test_monitor_no_cambia_ninguna_cantidad_suya_al_leer_el_contexto(
        corpus, tmp_path) -> None:
    """
    **El control del punto 3d.** El mismo panel con y sin segmento: todo lo que
    no es `contexto_calibrate` tiene que ser idéntico.

    `landscape_config` y `coco` se comparan aparte: el primero lleva la
    identidad de la config (un `config_id` nuevo por instancia) y el segundo el
    `id()` del COCO vivo y la calibración vigente, que es justamente lo que el
    segmento cambia. Lo que se afirma es que **ninguna cantidad medida** se
    mueve.
    """
    sin = _panel_con(corpus, tmp_path / "a", con_segmento=False)
    con = _panel_con(corpus, tmp_path / "b", con_segmento=True)

    aparte = {"contexto_calibrate", "landscape_config", "coco"}
    assert set(sin) == set(con)
    for k in set(sin) - aparte:
        assert sin[k] == con[k], f"el segmento movió {k}: {sin[k]} → {con[k]}"

    # y las cantidades del panel de COCO tampoco se mueven
    medidas_de_coco = ("N_eff", "N_eff0", "N_eff_simpson", "N",
                       "mu_W", "beta_c", "Delta_r_compressions_norm")
    for k in medidas_de_coco:
        assert sin["coco"][k] == con["coco"][k], f"el segmento movió coco.{k}"


def test_el_contexto_dice_lo_que_el_segmento_tiene(corpus, tmp_path) -> None:
    con = _panel_con(corpus, tmp_path / "c", con_segmento=True)
    ctx = con["contexto_calibrate"]
    assert ctx["hay"] is True
    assert ctx["w_sha"] == corpus.w_sha()
    assert ctx["estado"] in ("calibrado", "no_calibrado", "nulo_calibrado")
    assert ctx["n_runs"] == 30 and ctx["seed"] == 0
    assert ctx["n_eff_lambda_0"] is not None
    assert ctx["n_eff_lambda_1"] is not None
    assert ctx["margen_se_para"] is not None
    assert ctx["cuantas_en_el_segmento"] == 2
    assert ctx["usado_para_regular"] is False


def test_la_ausencia_se_declara_con_su_causa(corpus, tmp_path) -> None:
    """
    "No hay para esta W" y "no hay ninguna" son dos cosas, y el panel las
    distingue.
    """
    sin = _panel_con(corpus, tmp_path / "d", con_segmento=False)
    assert sin["contexto_calibrate"] == {
        "hay": False, "causa": "segmento_vacio",
        "w_sha": corpus.w_sha(), "cuantas_en_el_segmento": 0}

    cfg = CKMlandscapeConfig.create(corpus.get_W(), sampling_mode="uniform",
                                    n_runs=40, seed=0)
    cfg.registrar_calibracion(_registro("una_W_que_no_es_esta"))
    m = MonitorService(corpus, storage_path=str(tmp_path / "e.jsonl"),
                       landscape_config=cfg,
                       coco_config={"track_landscape": True})
    ctx = m.evaluate(PROMPT)["contexto_calibrate"]
    assert ctx["hay"] is False
    assert ctx["causa"] == "sin_calibracion_para_esta_W"
    assert ctx["cuantas_en_el_segmento"] == 1


def test_el_contexto_lee_el_nombre_viejo_del_margen(corpus, tmp_path) -> None:
    """
    Un `state_dir` de antes del texto 24 trae `margen_separacion`. Se lee, no
    se reescribe.
    """
    cfg = CKMlandscapeConfig.create(corpus.get_W(), sampling_mode="uniform",
                                    n_runs=40, seed=0)
    reg = _registro(corpus.w_sha())
    cond = reg["condiciones"]
    cond["margen_separacion"] = cond.pop("margen_se_para")
    cfg.registrar_calibracion(reg)
    m = MonitorService(corpus, storage_path=str(tmp_path / "f.jsonl"),
                       landscape_config=cfg,
                       coco_config={"track_landscape": True})
    ctx = m.evaluate(PROMPT)["contexto_calibrate"]
    assert ctx["margen_se_para"] == cond["margen_separacion"]


# ── 3c: el archivo del state_dir, por el mecanismo del canal ────────────────

def test_el_segmento_se_escribe_en_el_state_dir_y_vuelve(tmp_path,
                                                         monkeypatch) -> None:
    """
    El segmento va a `calibrate_segment.json` del `state_dir` y **un
    `CKMMonitor` nuevo en el mismo directorio lo recupera**.

    Mismo mecanismo que `rebuild_state.json`: un JSON snapshot que se
    sobreescribe (es estado, no un evento). Acá no se corre un vivo: se
    registra en la Config del canal y se verifica el archivo y la recarga, que
    es lo que el punto 3c pide.

    **Control:** un directorio **sin** el archivo arranca con el segmento
    vacío y sin error — "no hay archivo" no es "archivo roto".
    """
    sys.path.insert(0, str(Path(__file__).parent.parent))
    from iap_chatroom.ckm_monitor import CKMMonitor

    d = tmp_path / "estado"
    monkeypatch.setattr(CKMMonitor, "_instance", None)
    monkeypatch.setattr(CKMMonitor, "_initialized", False, raising=False)
    m = CKMMonitor(state_dir=d, min_texts=3)
    # control: un directorio nuevo arranca vacío y sin error
    assert m._landscape_config.calibraciones == {}
    assert m._calibrate_segment_error is None

    m._landscape_config.registrar_calibracion(_registro("w_uno"))
    m._guardar_calibrate_segment()
    m._landscape_config.registrar_calibracion(_registro("w_dos"))
    m._guardar_calibrate_segment()

    archivo = d / "calibrate_segment.json"
    assert archivo.exists(), "el segmento tiene que quedar en el state_dir"
    guardado = json.loads(archivo.read_text())["calibraciones"]
    assert list(guardado) == ["w_uno", "w_dos"]

    # un monitor nuevo en el MISMO directorio lo recupera
    monkeypatch.setattr(CKMMonitor, "_instance", None)
    monkeypatch.setattr(CKMMonitor, "_initialized", False, raising=False)
    otro = CKMMonitor(state_dir=d, min_texts=3)
    assert list(otro._landscape_config.calibraciones) == ["w_uno", "w_dos"]
    assert otro._calibrate_segment_error is None
    assert otro._landscape_config.calibracion_de("w_uno") is not None


def test_un_segmento_roto_no_se_tapa_en_silencio(tmp_path,
                                                 monkeypatch) -> None:
    """
    Un archivo ilegible deja el aviso y el segmento arranca vacío, como hace
    `rebuild_state.json`. **No se confunde con "no había archivo"**: ahí el
    error queda en `None`.
    """
    sys.path.insert(0, str(Path(__file__).parent.parent))
    from iap_chatroom.ckm_monitor import CKMMonitor

    d = tmp_path / "roto"
    d.mkdir(parents=True)
    (d / "calibrate_segment.json").write_text("{esto no es json")
    monkeypatch.setattr(CKMMonitor, "_instance", None)
    monkeypatch.setattr(CKMMonitor, "_initialized", False, raising=False)
    m = CKMMonitor(state_dir=d, min_texts=3)
    assert m._landscape_config.calibraciones == {}
    assert m._calibrate_segment_error is not None
    assert "Error" in m._calibrate_segment_error or ":" in m._calibrate_segment_error
