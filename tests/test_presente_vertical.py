"""
test_presente_vertical.py — el presente vertical, medido y sin regular nada

Texto para Code 24, punto 5 (decisión (d) del 4 nov; doc X §7, camino b).

**Qué es:** a qué órbita cae **cada texto del corpus**, hoy, sobre una
representación. No hay muestreo: `n` es `|corpus|`, no un `n_runs` que se
elige.

**Los tests que pide el texto:**

1. un corpus chico **a mano** donde la partición de los textos se pueda
   calcular con lápiz;
2. **control**: dos textos idénticos caen en la misma órbita;
3. **control**: `W_COCO = W` da `D_vertical = 0`.

Y dos más, que son el filo del punto: que **nada decide con esto** (`observe`
no lo llama, la zona y el STOP no cambian), y que el cache de 5c no cambie
ningún número.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "services"))
from ckm_landscape_config import CKMlandscapeConfig              # noqa: E402
from coco import COCO                                            # noqa: E402
from corpus_service import CorpusService                         # noqa: E402
from landscape_engine import (d_vertical, presente_vertical,      # noqa: E402
                              relax_orbit)
from monitor_service import MonitorService                       # noqa: E402

# ── el corpus a mano ────────────────────────────────────────────────────────
# W de tres nodos: 0 y 1 acoplados con +1, el 2 aislado. La dinámica es
# calculable a mano:
#   σ = (+1, +1, −1) → h = (+1, +1, 0) → se queda igual: punto fijo
#   σ = (−1, −1, +1) → h = (−1, −1, 0) → se queda igual: otro punto fijo
# Son dos órbitas distintas, y el nodo 2 no cambia nada porque su fila es cero
# (empate h = 0 → conserva).
W_A_MANO = np.array([[0.0, 1.0, 0.0],
                     [1.0, 0.0, 0.0],
                     [0.0, 0.0, 0.0]])
SIGMA_MAS = np.array([1.0, 1.0, -1.0])
SIGMA_MENOS = np.array([-1.0, -1.0, 1.0])


def test_la_particion_a_mano() -> None:
    """
    Cuatro textos: tres con σ_mas y uno con σ_menos. La partición es [3, 1],
    y entonces:

        Σm² = (3/4)² + (1/4)² = 0,625   →   N_eff_vertical = 1,6
        Simpson = n(n−1)/Σc(c−1) = 12/(3·2 + 0) = 2,0
    """
    sigmas = [SIGMA_MAS, SIGMA_MAS, SIGMA_MAS, SIGMA_MENOS]
    r = presente_vertical(W_A_MANO, sigmas)
    assert r["n"] == 4
    assert r["n_orbitas"] == 2
    assert r["cuentas"] == [3, 1]
    assert r["n_eff_vertical"] == pytest.approx(1.6)
    assert r["n_eff_vertical_simpson"] == pytest.approx(2.0)
    assert r["n_eff_vertical_simpson_causa"] is None
    assert r["masa_maxima"] == pytest.approx(0.75)
    # y los dos puntos fijos son los que predice la cuenta de arriba
    assert relax_orbit(SIGMA_MAS, W_A_MANO)[1] == 1
    assert relax_orbit(SIGMA_MENOS, W_A_MANO)[1] == 1


def test_dos_textos_identicos_caen_en_la_misma_orbita() -> None:
    """Control del texto. Mismo σ → mismo identificador, por construcción."""
    r = presente_vertical(W_A_MANO, [SIGMA_MAS, SIGMA_MAS])
    assert r["orbita_por_texto"][0] == r["orbita_por_texto"][1]
    assert r["n_orbitas"] == 1
    assert r["cuentas"] == [2]
    assert r["n_eff_vertical"] == pytest.approx(1.0)
    # control: con σ distintos **no** caen en la misma, así que la igualdad de
    # arriba no es una propiedad de la función sino del σ
    r2 = presente_vertical(W_A_MANO, [SIGMA_MAS, SIGMA_MENOS])
    assert r2["orbita_por_texto"][0] != r2["orbita_por_texto"][1]


def test_el_techo_es_el_tamano_del_corpus() -> None:
    """`N_eff_vertical ≤ |corpus|`, que es el sesgo 4 declarado."""
    for n in (1, 2, 4):
        sigmas = [SIGMA_MAS if k % 2 else SIGMA_MENOS for k in range(n)]
        r = presente_vertical(W_A_MANO, sigmas)
        assert r["n_eff_vertical"] <= n + 1e-12


def test_corpus_vacio_lo_dice_con_causa() -> None:
    r = presente_vertical(W_A_MANO, [])
    assert r["n"] == 0 and r["n_eff_vertical"] is None
    assert r["n_eff_vertical_simpson_causa"] == "corpus_vacio"


def test_W_coco_igual_a_W_da_D_vertical_cero() -> None:
    """Control del texto: con Δ en cero, las dos representaciones coinciden."""
    c = COCO(W=W_A_MANO, n_runs=10, seed=0)
    r = c.presente_vertical([SIGMA_MAS, SIGMA_MAS, SIGMA_MENOS])
    assert r["sobre_W"]["cuentas"] == r["sobre_W_coco"]["cuentas"]
    assert r["D_vertical"] == 0.0
    assert r["usado_para_regular"] is False
    assert len(r["sesgos"]) == 5


def test_d_vertical_no_inventa_cuando_no_se_puede_medir() -> None:
    assert d_vertical(None, 4.0) is None
    assert d_vertical(2.0, None) is None
    assert d_vertical(2.0, 1.0) is None       # ln 1 = 0
    assert d_vertical(2.0, 4.0) == pytest.approx(0.5)


def test_el_cache_no_cambia_ningun_numero() -> None:
    """
    5c: la órbita sobre W se guarda por `(σ, w_sha)`. El cache tiene que
    cambiar **el costo**, no el resultado.
    """
    c = COCO(W=W_A_MANO, n_runs=10, seed=0)
    sigmas = [SIGMA_MAS, SIGMA_MENOS, SIGMA_MAS]
    primera = c.presente_vertical(sigmas)
    segunda = c.presente_vertical(sigmas)

    for k in ("n", "n_orbitas", "cuentas", "n_eff_vertical",
              "n_eff_vertical_simpson", "orbita_por_texto", "masa_maxima"):
        assert primera["sobre_W"][k] == segunda["sobre_W"][k], k
    assert primera["sobre_W"]["orbitas_calculadas_ahora"] == 2, (
        "dos σ distintos, dos órbitas calculadas")
    assert segunda["sobre_W"]["orbitas_calculadas_ahora"] == 0, (
        "la segunda vez no tenía que calcular ninguna")
    # y la función pura del engine da lo mismo que el camino con cache
    puro = presente_vertical(W_A_MANO, sigmas)
    assert puro["cuentas"] == primera["sobre_W"]["cuentas"]
    assert puro["n_eff_vertical"] == primera["sobre_W"]["n_eff_vertical"]
    assert puro["orbita_por_texto"] == primera["sobre_W"]["orbita_por_texto"]


def test_el_cache_de_la_representacion_de_coco_se_tira_cuando_delta_se_mueve() -> None:
    """La órbita sobre W_COCO se recalcula cuando cambia su Δ (5c)."""
    c = COCO(W=W_A_MANO, n_runs=10, seed=0)
    sigmas = [SIGMA_MAS, SIGMA_MENOS]
    c.presente_vertical(sigmas)
    sin_mover = c.presente_vertical(sigmas)
    assert sin_mover["sobre_W_coco"]["orbitas_calculadas_ahora"] == 0

    # Δ se mueve: COCO incorpora el incremento de Monitor
    c.observe(np.array([[0.0, 2.0, 0.0], [2.0, 0.0, 0.0], [0.0, 0.0, 0.0]]))
    movido = c.presente_vertical(sigmas)
    assert movido["sobre_W_coco"]["orbitas_calculadas_ahora"] == 2, (
        "con Δ movido, las órbitas sobre W_COCO se recalculan")
    # las de W no: W no cambió en la vida de este COCO
    assert movido["sobre_W"]["orbitas_calculadas_ahora"] == 0


def test_observe_no_usa_el_presente_vertical() -> None:
    """
    **El filo del punto 5.** Si `observe` lo usara, la zona o el STOP podrían
    cambiar por una cantidad que se declaró como "sólo se mide".

    Se verifica haciendo fallar el método: si `observe` lo llamara, levantaría.
    """
    c = COCO(W=W_A_MANO, n_runs=10, seed=0)

    def no_llamar(*a, **k):
        raise AssertionError("observe() llamó al presente vertical")

    c.presente_vertical = no_llamar
    ts = c.observe(np.zeros((3, 3)))
    assert ts.zone in ("stable", "degrading", "deep", "UNKNOWN")


# ── en el panel, por el camino real ─────────────────────────────────────────

TEXTS = [
    "gun control reduces violence and saves lives",
    "the second amendment protects the right to bear arms",
    "background checks prevent criminals from buying weapons",
    "assault weapons bans reduce mass shootings",
    "gun rights are constitutional rights not subject to restriction",
    "mental health is the real cause of gun violence",
    "armed citizens deter crime and protect communities",
]


def test_el_panel_lo_trae_y_el_corpus_sigue_siendo_de_solo_lectura(tmp_path):
    c = CorpusService(storage_path=str(tmp_path / "corpus.json"),
                      min_texts=5, top_k=10)
    c.ingest(TEXTS)
    cfg = CKMlandscapeConfig.create(c.get_W(), sampling_mode="uniform",
                                    n_runs=40, seed=0)
    m = MonitorService(c, storage_path=str(tmp_path / "m.jsonl"),
                       landscape_config=cfg,
                       coco_config={"track_landscape": True})
    panel = m.evaluate("gun control laws reduce violence")
    pv = panel["coco"]["presente_vertical"]

    assert pv["hay"] is True
    assert pv["sobre_W"]["n"] == len(TEXTS)
    assert pv["sobre_W"]["n_eff_vertical"] <= len(TEXTS)
    assert pv["usado_para_regular"] is False
    assert pv["D_vertical"] is not None or pv["sobre_W"]["n_eff_vertical"] <= 1
    assert pv["sigmas_en_cache"] == len(TEXTS)

    # 5a: el lector es de sólo lectura
    textos = c.get_texts()
    assert isinstance(textos, tuple)
    assert list(textos) == TEXTS
    with pytest.raises(AttributeError):
        textos.append("un texto que nadie ingestó")
