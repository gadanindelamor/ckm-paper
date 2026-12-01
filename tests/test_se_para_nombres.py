"""
test_se_para_nombres.py — `se_para`: los nombres nuevos, y que el registro
siga diciendo lo mismo

Texto para Code 24, punto 1 (delamor, 4 nov 2026: *"se_para, porque se detiene,
se pausa, en vez de: divide, traza líneas, clasifica"*).

**Qué observa, que ningún test observaba:** que un registro **fresco** de
`calibrate` trae `margen_se_para` y la causa `no_se_para`, y **no** trae las
claves de antes. Sin esto, un renombre a medias —el código escribiendo una clave
y un lector buscando la otra— deja `None` donde había un número y la suite pasa
igual, porque `dict.get` no se queja.

**El control, sin el cual las aserciones serían vacías:** las dos W de abajo
están elegidas para caer una en cada rama. Si las dos cayeran en la misma, la
mitad de las aserciones no se ejecutaría y el test diría "verde" sin haber mirado
esa rama; por eso cada aserción de rama va con la verificación de que la rama es
la que se esperaba (`estado`).

Lo que **no** cambia y acá se afirma: los tres estados, y el valor del margen,
que es la misma cantidad calculada igual.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "services"))

from calibrate import (CALIBRADO, NO_CALIBRADO, NO_SE_PARA,      # noqa: E402
                       NULO_CALIBRADO, calibrate, registro_nulo)

VIEJAS = ("margen_separacion", "frac_rec_no_separa")


def _W_que_se_para() -> np.ndarray:
    """
    Una W donde el colapso **sí** da más D_ckm que la W sin tocar.

    Es la del test del mecanismo: signo mixto y diagonal en cero. Si esta W
    dejara de caer en `calibrado`, el test lo dice en su propia aserción en vez
    de saltearse la rama.
    """
    rng = np.random.default_rng(7)
    A = rng.uniform(-1.0, 1.0, size=(12, 12))
    W = (A + A.T) / 2.0
    np.fill_diagonal(W, 0.0)
    return W


def _W_que_no_se_para() -> np.ndarray:
    """
    Una W que **ya es** su propio extremo de colapso: todos los acoplamientos
    iguales y positivos.

    Ahí `W_λ = W` para todo λ, así que `d_colapso = d_sin_cambio = 0` y el
    margen no puede ser positivo: es la rama `no_calibrado` por `no_se_para`,
    sin depender de ninguna semilla.
    """
    W = np.full((12, 12), 1.0)
    np.fill_diagonal(W, 0.0)
    return W


def test_el_registro_fresco_trae_los_nombres_nuevos() -> None:
    """`margen_se_para` está; las claves de antes no, en ninguna de las ramas."""
    for W in (_W_que_se_para(), _W_que_no_se_para()):
        r = calibrate(W, w_sha="sha_de_prueba", n_runs=40, seed=0)
        cond = r["condiciones"]
        assert "margen_se_para" in cond, f"falta margen_se_para: {list(cond)}"
        for vieja in VIEJAS:
            assert vieja not in cond, f"quedó la clave de antes: {vieja}"
        # `get`: en la rama que se para no hay causa, y eso no es un fallo
        assert cond.get("causa") != "sin_separacion"


def test_la_rama_que_se_para_y_la_que_no_dicen_lo_que_son() -> None:
    """
    Las dos ramas, cada una con su verificación de que es la rama esperada.

    `calibrado` → margen **> 0** y sin causa de no pararse.
    `no_calibrado` por `no_se_para` → margen **≤ 0** y `valores` vacío.
    """
    r_si = calibrate(_W_que_se_para(), w_sha="a", n_runs=40, seed=0)
    assert r_si["estado"] == CALIBRADO, (
        f"la W del control dejó de ser la rama que se para: {r_si['estado']} "
        f"({r_si['condiciones'].get('causa')})")
    assert r_si["condiciones"]["margen_se_para"] > 0.0
    assert r_si["condiciones"].get("causa") is None
    assert set(r_si["valores"]) == {"D_CKM_THRESHOLD", "FRAC_REC_MIN"}

    r_no = calibrate(_W_que_no_se_para(), w_sha="b", n_runs=40, seed=0)
    assert r_no["estado"] == NO_CALIBRADO, (
        f"la W que es su propio colapso dejó de caer en no_calibrado: "
        f"{r_no['estado']}")
    assert r_no["condiciones"]["causa"] == NO_SE_PARA == "no_se_para"
    assert r_no["condiciones"]["margen_se_para"] <= 0.0
    assert r_no["valores"] == {}


def test_el_margen_es_la_misma_cantidad_calculada_a_mano() -> None:
    """
    `margen_se_para` **es** `d_colapso − d_sin_cambio`, con los dos de la curva
    del propio registro. El renombre no cambió la cuenta.
    """
    r = calibrate(_W_que_se_para(), w_sha="a", n_runs=40, seed=0)
    cond = r["condiciones"]
    curva = cond["curva"]
    a_mano = curva[-1]["d_ckm"] - curva[0]["d_ckm"]
    assert cond["margen_se_para"] == pytest.approx(a_mano, abs=0.0)
    assert cond["d_sin_cambio"] == curva[0]["d_ckm"]
    assert cond["d_colapso"] == curva[-1]["d_ckm"]


def test_los_tres_estados_no_cambiaron() -> None:
    """Los estados son los de antes: el texto 24 los deja igual."""
    assert (CALIBRADO, NO_CALIBRADO, NULO_CALIBRADO) == (
        "calibrado", "no_calibrado", "nulo_calibrado")
    assert registro_nulo("sin_W")["estado"] == NULO_CALIBRADO
    assert calibrate(None)["estado"] == NULO_CALIBRADO


def test_frac_rec_no_se_para_cuando_corresponde() -> None:
    """
    La tercera clave: `frac_rec_no_se_para`.

    Se marca cuando `D_ckm` se para y `frac_rec` no. No se fuerza ninguna W para
    que ocurra: si en esta corrida no ocurre, el test lo dice y **no** afirma
    nada sobre la clave —que es distinto de afirmar que está—.
    """
    r = calibrate(_W_que_se_para(), w_sha="a", n_runs=40, seed=0)
    cond = r["condiciones"]
    assert "frac_rec_no_separa" not in cond
    if r["valores"].get("FRAC_REC_MIN") == "UNKNOWN":
        assert cond["frac_rec_no_se_para"] is True
    else:
        assert "frac_rec_no_se_para" not in cond
        assert "margen_frac_rec" in cond
