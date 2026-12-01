"""
test_simpson_al_lado_del_plugin.py — los dos estimadores de N_eff, a mano

Texto para Code 24, punto 2 (a, b y c). **El plug-in sigue siendo el operativo**;
Simpson va al lado. Lo que estos tests observan es que los dos dan lo que da la
cuenta a mano, que el `None` de Simpson venga **con su causa**, y que el campo
declarado de la Config se comporte como `n_runs` y `seed`.

**El control, sin el cual las aserciones serían vacías:** el caso `[1, 1, 1]`
—ninguna órbita alcanzada dos veces—. Ahí el plug-in devuelve **3**, que es `n`
y parece una medición, y Simpson devuelve `None`. Si el test sólo mirara casos
con repetición, la diferencia entre "medido" y "saturado" no se ejercitaría y las
aserciones pasarían sin haber mirado el único caso donde los dos estimadores
dicen cosas distintas.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "services"))

from ckm_landscape_config import (ESTIMADOR_N_EFF_DEFAULT,         # noqa: E402
                                  ESTIMADORES_N_EFF, SAMPLING_CASES,
                                  CKMlandscapeConfig)
from landscape_engine import (basin_counts, basin_masses,          # noqa: E402
                              d_ckm, n_eff, n_eff_simpson)

# (cuentas, plug-in a mano, simpson a mano, causa a mano)
A_MANO = (
    # n=4: plug-in 1/((3/4)²+(1/4)²)=1.6 · simpson 4·3/(3·2)=2.0
    ([3, 1], 1.6, 2.0, None),
    # n=4: plug-in 1/(0.25+0.25)=2.0 · simpson 12/(2+2)=3.0
    ([2, 2], 2.0, 3.0, None),
    # n=3: plug-in 3 (= n, el techo) · simpson NO EXISTE: Σc(c-1)=0
    ([1, 1, 1], 3.0, None, "ninguna_orbita_alcanzada_dos_veces"),
    # n=5, una sola órbita: los dos dan 1
    ([5], 1.0, 1.0, None),
    # n=1: no hay par que comparar
    ([1], 1.0, None, "n_menor_que_2"),
)


@pytest.mark.parametrize("cuentas,plugin,simpson,causa", A_MANO)
def test_los_dos_estimadores_contra_la_cuenta_a_mano(
        cuentas, plugin, simpson, causa) -> None:
    c = np.array(cuentas, dtype=float)
    assert n_eff(c / c.sum()) == pytest.approx(plugin)
    v, cau = n_eff_simpson(cuentas)
    assert cau == causa
    if simpson is None:
        assert v is None
    else:
        assert v == pytest.approx(simpson)


def test_nunca_devuelve_valor_y_causa_a_la_vez() -> None:
    """`(valor, causa)`: exactamente uno de los dos es `None`."""
    for cuentas, *_ in A_MANO:
        v, cau = n_eff_simpson(cuentas)
        assert (v is None) != (cau is None), (cuentas, v, cau)


def test_la_marca_de_saturacion() -> None:
    """
    Saturación: el plug-in da `n` y Simpson da `None`.

    Es el caso que el panel tiene que poder mostrar; sin él, "N_eff = n_runs" se
    lee como una medición.
    """
    cuentas = [1] * 7
    assert n_eff(np.array(cuentas, dtype=float) / 7) == pytest.approx(7.0)
    v, causa = n_eff_simpson(cuentas)
    assert v is None and causa == "ninguna_orbita_alcanzada_dos_veces"


def test_el_None_se_propaga_a_d_ckm_sin_inventar_nada() -> None:
    """
    Con Simpson en `None` no hay `d_ckm` de Simpson: `d_ckm` ya devuelve `None`
    cuando su A0 no es medible, y eso es lo que tiene que viajar.
    """
    v, causa = n_eff_simpson([1, 1, 1])
    assert v is None and causa
    assert d_ckm(2.0, None) is None        # A0 ausente → None, no 0.0
    assert d_ckm(2.0, 1.0) is None         # A0 = 1 → ln 1 = 0, tampoco medible
    assert d_ckm(2.0, 4.0) is not None     # control: con A0 medible sí hay d_ckm


def test_basin_counts_y_basin_masses_son_el_mismo_muestreo() -> None:
    """
    `basin_masses` es `basin_counts` normalizado: mismos conteos, misma seed.

    Control: con otra seed los conteos cambian, así que la igualdad de arriba no
    es trivialmente cierta para cualquier par de corridas.
    """
    rng = np.random.default_rng(3)
    A = rng.uniform(-1.0, 1.0, size=(12, 12))
    W = (A + A.T) / 2.0
    np.fill_diagonal(W, 0.0)

    cuentas, n = basin_counts(W, n_runs=60, seed=0)
    masas = basin_masses(W, n_runs=60, seed=0)
    assert n == 60 == int(cuentas.sum())
    assert np.array_equal(masas, cuentas.astype(float) / 60)
    assert cuentas.dtype == np.int64, "los conteos tienen que ser enteros"

    otras, _ = basin_counts(W, n_runs=60, seed=1)
    assert not np.array_equal(cuentas, otras) or cuentas.size == 1, (
        "con otra seed los conteos tendrían que diferir; si no, el test de "
        "arriba no afirma nada")


def test_el_estimador_declarado_en_la_config() -> None:
    """
    `estimador_n_eff` se comporta como `n_runs` y `seed`: uno para los tres, y
    un valor propio **sólo** con `declared_by`.
    """
    cfg = CKMlandscapeConfig(sampling_mode="uniform")
    assert cfg.estimador_n_eff == ESTIMADOR_N_EFF_DEFAULT == "plugin"
    assert cfg.declarado["estimador_n_eff"] == "plugin"
    for caso in SAMPLING_CASES:
        smp = cfg.sampling_for(caso)
        assert smp["estimador_n_eff"] == "plugin"
        assert smp["propios"] == [] and smp["declared_by"] is None

    con = CKMlandscapeConfig(
        sampling_mode="uniform",
        sampling_overrides={"coco": {"estimador_n_eff": "simpson",
                                     "declared_by": "un driver de prueba"}})
    assert con.sampling_for("coco")["estimador_n_eff"] == "simpson"
    assert con.sampling_for("coco")["propios"] == ["estimador_n_eff"]
    # control: el override es de un caso, no de los tres
    assert con.sampling_for("monitor")["estimador_n_eff"] == "plugin"

    with pytest.raises(ValueError, match="estimador_n_eff"):
        CKMlandscapeConfig(sampling_mode="uniform", estimador_n_eff="otro")
    with pytest.raises(ValueError, match="estimador_n_eff"):
        CKMlandscapeConfig(
            sampling_mode="uniform",
            sampling_overrides={"coco": {"estimador_n_eff": "otro",
                                         "declared_by": "x"}})
    assert ESTIMADORES_N_EFF == ("plugin", "simpson")


def test_la_recarga_de_un_estado_viejo_no_inventa_estimador() -> None:
    """Un `to_dict` sin la clave recarga en el default, que es el que usó."""
    d = CKMlandscapeConfig(sampling_mode="uniform").to_dict()
    del d["estimador_n_eff"]
    assert CKMlandscapeConfig.from_dict(d).estimador_n_eff == "plugin"
