"""
test_los_dos_estimadores_en_el_panel.py — Simpson al lado, en los dos paneles

Texto para Code 24, punto 2 (d). Monitor y COCO publican, al lado de cada
N_eff, **con qué estimador se midió** y el valor de Simpson con su causa.

**Qué observa, que ningún test observaba:** que el número operativo —el
plug-in— **no se movió** al cambiar el muestreo a `basin_counts`, y que el
nombre del estimador del panel sale de la **Config** y no de un string escrito
a mano. Sin lo primero, un cambio de rutina de muestreo podría mover `D_ckm`
sin que nada lo señale; sin lo segundo, el panel diría `"plugin"` incluso con un
estimador propio declarado para un caso.

**Los controles, sin los cuales las aserciones serían vacías:**

1. el plug-in del panel se compara contra `n_eff(basin_masses(...))` calculado
   **aparte**, con los mismos `n_runs`, `seed` y modo: si la rutina nueva
   cambiara el muestreo, esta igualdad se rompe;
2. un caso **saturado** a mano (conteos todos en 1), donde el plug-in devuelve
   `n_runs` y Simpson no existe — es el único lugar donde los dos estimadores
   dicen cosas distintas;
3. un `sampling_override` que declara `"simpson"` **sólo para COCO**: el panel
   de COCO tiene que decir `simpson` y el de Monitor seguir diciendo `plugin`.
   Si el nombre estuviera escrito a mano, los dos dirían lo mismo.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "services"))
from ckm_landscape_config import CKMlandscapeConfig            # noqa: E402
from corpus_service import CorpusService                        # noqa: E402
from landscape_engine import (basin_masses, n_eff,              # noqa: E402
                              n_eff_simpson)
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


@pytest.fixture
def corpus(tmp_path):
    c = CorpusService(storage_path=str(tmp_path / "corpus.json"),
                      min_texts=5, top_k=10)
    c.ingest(TEXTS)
    assert c.mode == "evaluation"
    return c


def _monitor(corpus, tmp_path, *, overrides=None, n_runs=60):
    cfg = CKMlandscapeConfig.create(corpus.get_W(), sampling_mode="uniform",
                                    n_runs=n_runs, seed=0,
                                    sampling_overrides=overrides)
    return MonitorService(corpus, storage_path=str(tmp_path / "m.jsonl"),
                          landscape_config=cfg,
                          coco_config={"track_landscape": True}), cfg


def test_el_plugin_del_panel_es_el_mismo_numero_que_antes(corpus, tmp_path):
    """
    Control de no-regresión: el `N_eff` del panel **es**
    `n_eff(basin_masses(...))` sobre las mismas muestras.

    Se compara sin tolerancia contra el valor calculado aparte, redondeado como
    lo redondea el panel.
    """
    m, cfg = _monitor(corpus, tmp_path)
    panel = m.evaluate(PROMPT)

    W = corpus.get_W()
    Delta = np.zeros_like(W)               # primera evaluación: Δ_r en cero
    W_eff = m._combine_W_Delta(W, Delta)
    smp = cfg.sampling_for("monitor")
    masas = basin_masses(W_eff, n_runs=smp["n_runs"], seed=smp["seed"])
    esperado = n_eff(masas)

    assert panel["N_eff"] == round(esperado, 4)
    assert panel["N_eff0"] == round(esperado, 4)   # el baseline se fija acá
    # y Simpson sale de los MISMOS conteos
    cuentas = np.rint(masas * smp["n_runs"]).astype(int)
    simpson, causa = n_eff_simpson(cuentas)
    if simpson is None:
        assert panel["N_eff_simpson"] is None
        assert panel["N_eff_simpson_causa"] == causa
    else:
        assert panel["N_eff_simpson"] == round(simpson, 4)
        assert panel["N_eff_simpson_causa"] is None


def test_el_panel_de_monitor_trae_las_cinco_claves(corpus, tmp_path):
    """Las claves nuevas están, y el estimador es el de la Config."""
    m, _ = _monitor(corpus, tmp_path)
    panel = m.evaluate(PROMPT)
    for k in ("N_eff_estimador", "N_eff_simpson", "N_eff_simpson_causa",
              "N_eff0_simpson", "N_eff0_simpson_causa"):
        assert k in panel, f"falta {k}"
    assert panel["N_eff_estimador"] == "plugin"
    # exactamente uno de los dos: valor o causa
    assert (panel["N_eff_simpson"] is None) != (
        panel["N_eff_simpson_causa"] is None)
    # el baseline de Simpson se fijó en el mismo muestreo que el del plug-in
    assert panel["N_eff0_simpson"] == panel["N_eff_simpson"]
    assert panel["N_eff0_simpson_causa"] == panel["N_eff_simpson_causa"]


def test_el_panel_de_coco_trae_su_propio_N_eff_con_los_dos(corpus, tmp_path):
    """
    El panel de la conexión de COCO publica **su** N_eff (que es `A_current`)
    con los dos estimadores. Antes no publicaba ninguno.
    """
    m, _ = _monitor(corpus, tmp_path)
    panel = m.evaluate(PROMPT)
    coco = panel["coco"]
    assert coco["connected"] is True
    for k in ("N_eff", "N_eff0", "N_eff_estimador", "N_eff_simpson",
              "N_eff_simpson_causa", "N_eff0_simpson",
              "N_eff0_simpson_causa"):
        assert k in coco, f"falta {k} en el panel de COCO"
    assert coco["N_eff"] is not None and coco["N_eff0"] is not None
    assert coco["N_eff_estimador"] == "plugin"
    assert (coco["N_eff_simpson"] is None) != (
        coco["N_eff_simpson_causa"] is None)
    # el N_eff de COCO es el de SU W_eff: no tiene por qué ser el de Monitor,
    # y eso ya estaba declarado en el panel (`w_eff`). Acá sólo se afirma que
    # cada uno publica el suyo.
    assert "w_eff" in coco


def test_el_estimador_del_panel_sale_de_la_config_no_de_un_string(
        corpus, tmp_path):
    """
    Control: con `"simpson"` declarado **sólo para COCO**, el panel de COCO lo
    dice y el de Monitor sigue en `"plugin"`.

    El valor declarado no cambia ninguna cantidad —el operativo sigue siendo el
    plug-in—: cambia lo que el panel **declara**, que es de lo que se trata.
    """
    m, _ = _monitor(corpus, tmp_path, overrides={
        "coco": {"estimador_n_eff": "simpson",
                 "declared_by": "test_los_dos_estimadores_en_el_panel"}})
    panel = m.evaluate(PROMPT)
    assert panel["N_eff_estimador"] == "plugin"
    assert panel["coco"]["N_eff_estimador"] == "simpson"
    # y queda a la vista en el panel de la config, con quién lo declaró
    ov = panel["landscape_config"]["sampling_overrides"]
    assert ov["coco"]["estimador_n_eff"] == "simpson"
    assert ov["coco"]["declared_by"].startswith("test_")


def test_la_marca_de_saturacion_en_el_panel(corpus, tmp_path):
    """
    Saturación, a mano: con los conteos todos en 1 el plug-in da `n` y Simpson
    no existe. Es la marca que el panel tiene que poder mostrar.

    No se fuerza una W para producirla —eso sería elegir el dato—: se verifica
    la cuenta sobre conteos construidos acá, que es de dónde sale el valor del
    panel, y que el panel propague el `None` **con** su causa cuando ocurre.
    """
    cuentas = np.ones(37, dtype=int)
    assert n_eff(cuentas / cuentas.sum()) == pytest.approx(37.0)
    simpson, causa = n_eff_simpson(cuentas)
    assert simpson is None
    assert causa == "ninguna_orbita_alcanzada_dos_veces"

    m, _ = _monitor(corpus, tmp_path, n_runs=37)
    panel = m.evaluate(PROMPT)
    if panel["N_eff_simpson"] is None:
        assert panel["N_eff_simpson_causa"] in (
            "ninguna_orbita_alcanzada_dos_veces", "n_menor_que_2")
        assert panel["N_eff"] == pytest.approx(37.0, abs=1e-9), (
            "si Simpson no existe por conteos todos en 1, el plug-in tiene "
            "que estar en n_runs")
    else:
        # control: este corpus no satura a 37 corridas, y entonces el test
        # dice eso en vez de afirmar algo sobre una rama que no se ejecutó
        assert panel["N_eff"] < 37.0


def test_el_seam_de_count_attractors_sigue_siendo_parcheable() -> None:
    """
    `COCO._count_attractors` sigue siendo el punto donde se puede fijar
    `A_current`, y un stub deja Simpson en `None` **sin causa**.

    Por qué este test existe: al implementar 2d, `observe` dejó de pasar por
    `_count_attractors` y el parcheo de `tests/test_coco.py`
    (`TestSTOP::test_degrading_zone_stop_applied`) dejó de interceptar — el
    test pasó a medir el muestreo real en vez de la rama que quiere mirar, y
    falló. La forma final conserva el seam y Simpson sale por al lado. Esto lo
    fija, para que no se vuelva a mover sin que algo lo diga.

    Y fija la distinción de los dos `None`: **sin causa** es "nadie muestreó";
    **con causa** es "muestreé y el estimador no existe".
    """
    from coco import COCO

    rng = np.random.default_rng(11)
    A = rng.uniform(-1.0, 1.0, size=(10, 10))
    W = (A + A.T) / 2.0
    np.fill_diagonal(W, 0.0)

    th = COCO(W=W, n_runs=5, seed=0)
    th._A0 = 4.0
    th._count_attractors = lambda W_eff: 2.0      # el mismo stub del test viejo
    ts = th.observe(np.zeros((10, 10)))
    assert ts.A_current == 2.0, "el stub tiene que seguir interceptando"
    assert ts.A_current_simpson is None
    assert ts.A_current_simpson_causa is None, (
        "con un stub nadie muestreó: el None va SIN causa")

    # control: sin stub, el mismo COCO sí mide y Simpson sale con valor o con
    # causa, nunca los dos en None
    otro = COCO(W=W, n_runs=5, seed=0)
    ts2 = otro.observe(np.zeros((10, 10)))
    assert (ts2.A_current_simpson is None) != (
        ts2.A_current_simpson_causa is None)
