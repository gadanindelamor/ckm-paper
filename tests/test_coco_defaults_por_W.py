"""El default de COCO escalado a cada W, y el piso declarado (texto 39).

`TEXTO_PARA_CODE_39`, 17 nov 2026. La forma la decidió delamor el 12 nov
(*"los defaults se cambian a algo en la escala matemática posible al menos"*,
E3) y el vivo `serie2_caso2` mostró por qué: con `N_eff₀ ≈ 2` contra un piso
de colapso de 2,612, `D_max` fue **negativo en las 106 evaluaciones** y COCO
no podía disparar con **ningún** umbral.

Lo que se observa acá:

- `collapse_floor` reproduce lo medido —y **coincide con la enumeración**, que
  es de dónde salió—;
- el default por W **queda dentro del rango alcanzable**;
- **el par central del 16 nov se reproduce**, que es lo que la TASK pide para
  que la fracción no sea un número puesto a mano;
- cuando `N_eff₀` está por debajo del piso, **no se inventa un umbral**: se
  declara la condición;
- **la ruta calibrada no cambia**: si `calibrate` midió, no se escala nada.

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "services"))

from coco import (  # noqa: E402
    COCO,
    D_CKM_THRESHOLD,
    D_THRESHOLD_FRACTION,
    FRAC_REC_MIN,
    FRAC_REC_POSITION,
)
from landscape_engine import collapse_floor, reachable_d_ckm  # noqa: E402


def _W(n: int = 20, seed: int = 3) -> np.ndarray:
    rng = np.random.default_rng(seed)
    W = rng.normal(size=(n, n))
    W = (W + W.T) / 2
    np.fill_diagonal(W, 0.0)
    return W


# ── el piso ─────────────────────────────────────────────────────────────────

def test_el_piso_reproduce_lo_medido():
    """F(20) y F(21) bajo las dos medidas, contra los números registrados."""
    assert collapse_floor(20) == pytest.approx(2.612244, abs=1e-6)
    assert collapse_floor(20, "hypercube") == pytest.approx(2.947019, abs=1e-6)
    assert collapse_floor(21) == 2.0            # N impar: S nunca es 0
    assert collapse_floor(21, "hypercube") == 2.0
    assert collapse_floor(20) >= 2.0            # el lema: F >= 2 siempre


def test_el_piso_coincide_con_la_enumeracion():
    """La forma cerrada contra los 2^N estados, que es con lo que se verificó.

    `experiments/piso_del_colapso.py` enumera; acá se compara contra lo que esa
    enumeración dio, medido el 17 nov 2026 para N = 4, 6, 8, 10, 12 y 20. **Las
    seis coinciden**, así que la forma no es una aproximación válida sólo para
    N grande: es exacta en todo el rango probado.
    """
    enumerado = {
        4: 4.987012987012988,
        6: 5.333333333333336,
        8: 4.182030338389732,
        10: 3.5492957746478893,
        12: 3.190179342092644,
        20: 2.6122437437645316,
    }
    for N, esperado in enumerado.items():
        assert collapse_floor(N) == pytest.approx(esperado, rel=1e-12), N


def test_el_techo_de_d_ckm_y_sus_ausencias():
    """`D_max` es `None` sin baseline útil, y **negativo** bajo el piso."""
    assert reachable_d_ckm(None, 20) is None
    assert reachable_d_ckm(1.0, 20) is None     # ln 1 = 0, como en d_ckm
    assert reachable_d_ckm(0.5, 20) is None
    assert reachable_d_ckm(5.869, 20) == pytest.approx(0.4574, abs=1e-4)
    # el caso del vivo del 17 nov: N_eff0 ~ 2, por debajo de F(20) = 2,612
    assert reachable_d_ckm(2.02, 20) == pytest.approx(-0.3657, abs=1e-4)


# ── el default por W ────────────────────────────────────────────────────────

def _coco_con_A0(A0: float, *, N: int = 20, scale: bool = True) -> COCO:
    """Un COCO con `A0` puesto a mano, para medir el escalado sin muestrear."""
    th = COCO(W=_W(N), n_runs=10, seed=0, scale_defaults_to_w=scale)
    th._A0 = A0
    if scale:
        th._escalar_umbrales_a_la_W()
    return th


def test_el_par_central_del_16_nov_se_reproduce():
    """Con el `N_eff₀` de su ciclo, las fracciones devuelven el par medido.

    Es la condición que la TASK pone para aceptar la fracción: que no sea un
    número puesto a mano sino el que la calibración venía usando.
    """
    th = _coco_con_A0(5.869)
    assert th.threshold == pytest.approx(0.2483, abs=1e-3)
    assert th.frac_rec_min == pytest.approx(0.7076, abs=1e-3)


def test_el_default_queda_dentro_del_rango_alcanzable():
    """El umbral entre 0 y `D_max`, y `frac_rec_min` entre su piso y 1."""
    for A0 in (4.126, 5.103, 5.869, 8.525, 10.46, 40.0):
        th = _coco_con_A0(A0)
        d_max = reachable_d_ckm(A0, 20)
        piso = collapse_floor(20) / A0
        assert 0.0 < th.threshold < d_max, A0
        assert piso < th.frac_rec_min < 1.0, A0
        sc = th.threshold_scaling()
        assert sc["applied"] is True and sc["below_collapse_floor"] is False
        assert sc["d_threshold_fraction"] == D_THRESHOLD_FRACTION
        assert sc["frac_rec_position"] == FRAC_REC_POSITION


def test_bajo_el_piso_no_se_inventa_umbral_se_declara_la_condicion():
    """`N_eff₀` por debajo del piso: la condición, y los defaults fijos."""
    th = _coco_con_A0(2.02)
    sc = th.threshold_scaling()
    assert sc["below_collapse_floor"] is True
    assert sc["applied"] is False
    assert th.threshold == D_CKM_THRESHOLD        # no se tocó
    assert th.frac_rec_min == FRAC_REC_MIN
    assert "piso del colapso" in sc["causa"]
    assert sc["D_max"] < 0 and sc["collapse_floor"] == pytest.approx(2.612244, abs=1e-6)


def test_sin_baseline_util_tampoco_se_inventa():
    """`A0 ≤ 1`: no hay distancia que medir, y se dice."""
    th = _coco_con_A0(1.0)
    sc = th.threshold_scaling()
    assert sc["applied"] is False and sc["D_max"] is None
    assert "A0 <= 1" in sc["causa"]
    assert th.threshold == D_CKM_THRESHOLD


def test_la_medida_del_piso_sigue_al_modo_de_muestreo():
    """Con `full_space` el piso es el del hipercubo, no el de la banda.

    Calcular el piso con una medida y sortear con la otra daría un espacio
    alcanzable que no es el de esa corrida.
    """
    banda = COCO(W=_W(), n_runs=10, seed=0, scale_defaults_to_w=True)
    banda._A0 = 8.0
    banda._escalar_umbrales_a_la_W()
    hiper = COCO(W=_W(), n_runs=10, seed=0, scale_defaults_to_w=True,
                 sampling_mode="full_space")
    hiper._A0 = 8.0
    hiper._escalar_umbrales_a_la_W()
    assert banda.threshold_scaling()["measure"] == "code"
    assert hiper.threshold_scaling()["measure"] == "hypercube"
    assert banda.threshold_scaling()["collapse_floor"] == pytest.approx(2.612244, abs=1e-6)
    assert hiper.threshold_scaling()["collapse_floor"] == pytest.approx(2.947019, abs=1e-6)
    # el piso más alto deja menos espacio: umbral más chico
    assert hiper.threshold < banda.threshold


def test_sin_pedirlo_no_se_escala_nada():
    """`scale_defaults_to_w=False` deja exactamente el comportamiento de antes."""
    th = _coco_con_A0(8.0, scale=False)
    assert th.threshold_scaling() is None
    assert th.threshold == D_CKM_THRESHOLD and th.frac_rec_min == FRAC_REC_MIN


def test_se_escala_una_sola_vez_por_ciclo():
    """Dos llamadas no mueven el umbral: el A0 del ciclo es uno solo."""
    th = _coco_con_A0(8.0)
    primero = (th.threshold, th.frac_rec_min)
    th._A0 = 40.0                      # aunque cambie el baseline a mano
    th._escalar_umbrales_a_la_W()
    assert (th.threshold, th.frac_rec_min) == primero


# ── la ruta calibrada no cambia ─────────────────────────────────────────────

def test_si_calibrate_midio_no_se_escala():
    """Con umbrales medidos, Monitor no pide el escalado y COCO no lo hace."""
    from ckm_landscape_config import CKMlandscapeConfig
    from corpus_service import CorpusService
    from monitor_service import MonitorService

    textos = [
        "gun control reduces violence and saves lives",
        "the second amendment protects the right to bear arms",
        "background checks prevent criminals from buying weapons",
        "violence drops when access to weapons is limited",
        "armed citizens deter crime and protect families",
        "weapons training reduces accidents at home",
        "safe storage laws reduce accidental deaths at home",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        corpus = CorpusService(storage_path=f"{tmp}/c.json", min_texts=5, top_k=10)
        corpus.ingest(textos)
        cfg = CKMlandscapeConfig.create(corpus.get_W(), sampling_mode="uniform",
                                        n_runs=60, seed=0)
        monitor = MonitorService(corpus, storage_path=f"{tmp}/m.jsonl",
                                 landscape_config=cfg,
                                 coco_config={"track_landscape": True})
        panel = monitor.evaluate(textos[0])

    th = panel["coco"]["thresholds"]
    if th["source"] == "calibrate":
        assert th["scaling"] is None, "se escaló sobre umbrales calibrados"
    else:
        # sin calibración, el escalado corre y deja su traza
        assert th["scaling"] is not None
        assert th["below_collapse_floor"] in (True, False)


# ── de dónde salió el umbral de cada evaluación (texto 41) ─────────────────

def test_el_panel_dice_de_donde_salio_el_umbral():
    """Tres orígenes, y la traza los distingue en una palabra.

    Es la condición que el texto 41 puso para dejar las constantes como valor
    de arranque: sin esto, `calibrate`, el default por W y la constante se
    leerían como el mismo número.
    """
    from monitor_service import _origen_del_umbral

    assert _origen_del_umbral(2, None) == "calibrate"
    assert _origen_del_umbral(2, {"applied": True}) == "calibrate"   # gana calibrate
    assert _origen_del_umbral(0, {"applied": True}) == "default_por_W"
    assert _origen_del_umbral(0, {"applied": False,
                                  "below_collapse_floor": True}) == "valor_de_arranque"
    assert _origen_del_umbral(0, None) == "valor_de_arranque"
    assert _origen_del_umbral(1, {"applied": True}) == "default_por_W"


def test_el_origen_viaja_en_la_traza_del_panel():
    """La clave está en el panel, con uno de los tres valores."""
    from ckm_landscape_config import CKMlandscapeConfig
    from corpus_service import CorpusService
    from monitor_service import MonitorService

    textos = [
        "gun control reduces violence and saves lives",
        "the second amendment protects the right to bear arms",
        "background checks prevent criminals from buying weapons",
        "violence drops when access to weapons is limited",
        "armed citizens deter crime and protect families",
        "weapons training reduces accidents at home",
        "safe storage laws reduce accidental deaths at home",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        corpus = CorpusService(storage_path=f"{tmp}/c.json", min_texts=5, top_k=10)
        corpus.ingest(textos)
        cfg = CKMlandscapeConfig.create(corpus.get_W(), sampling_mode="uniform",
                                        n_runs=60, seed=0)
        monitor = MonitorService(corpus, storage_path=f"{tmp}/m.jsonl",
                                 landscape_config=cfg,
                                 coco_config={"track_landscape": True})
        th = monitor.evaluate(textos[0])["coco"]["thresholds"]

    assert th["threshold_origin"] in (
        "calibrate", "default_por_W", "valor_de_arranque")
    # y es congruente con lo que el resto del bloque dice
    if th["threshold_origin"] == "default_por_W":
        assert th["scaling"]["applied"] is True
    if th["threshold_origin"] == "calibrate":
        assert th["source"] == "calibrate"
