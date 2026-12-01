"""
test_calibrate_reusa_A0_en_lambda_cero.py — el 17% de `calibrate`, verificado

27 oct 2026, CP2 de `TASK_calibrate_en_el_build_v2`, commit aparte.

`calibrate` hacía **6** llamadas a `count_attractors` con una grilla de 5 puntos
y sólo **5** eran distintas: `A0 = count_attractors(Wc)` y el punto λ=0, que es
`interpolar(Wc, W_col, 0.0)` — o sea `1.0·Wc + 0.0·W_col`—, contado con el mismo
`n_runs` y la misma seed.

**Estos tests verifican la premisa, no el ahorro.** Si la premisa no se cumpliera
—si esa interpolación no diera un resultado idéntico con la misma semilla— el
cambio no entra. La condición la puso Opus en el texto 11: *"con un test que
verifique resultado idéntico con la misma semilla. Si no sale idéntico, no entra,
y se reporta."*

No se toca el patrón: ni la grilla, ni los extremos, ni el margen.

## La W del vivo: anclada a una copia preservada (P18, 6 nov 2026)

El caso `vivo` leía `experiments/_state_S2-C0/corpus_state.json`, que es el
**state_dir de una corrida**: cambia con cada vivo y depende de quién corre la
suite. Eso hacía que la cobertura se moviera sin que nada lo declarara —medido
el 29 oct: la recolección pasó de **910** a **913** tests por la aparición de
la W de un vivo—.

**Decisión de delamor del 28 oct 2026 (P18, regla E1):** el caso se ancla a la
copia preservada en `process/`, declarada en el docstring. Lo anclado es

    process/corpus_state.json.bak_1793150043_serie2_caso0

el estado del **intento 4** de `serie2_caso0`, preservado el **27 oct 2026
07:35 UTC** por el `--reset` de la corrida siguiente. Tiene N = 20, 94 textos,
y su `w_version_history` son las 7 W del intento 4 (`62d909d4` … `6ca344c3`);
la W del archivo es la última, **`6ca344c3`**, que es la que este caso usa y la
que `experiments/margen_exacto_14W.py` enumera. El sha se **verifica** antes de
usarla: si el archivo cambiara, el caso no corre con otra W en silencio.

**Ese archivo no está trackeado** —es un `.bak` de una corrida, de la clase que
el repo no commitea—, así que en un clon nuevo **el caso se salta y dice por
qué**. Lo que ya no pasa es que corra con la W de un vivo cualquiera.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "services"))
from calibrate import (                                        # noqa: E402
    GRILLA_LAMBDA_DEFAULT,
    N_RUNS_DEFAULT,
    SEED_DEFAULT,
    calibrate,
    extremo_colapso,
    interpolar,
)
from landscape_engine import count_attractors                  # noqa: E402
from w_version import sha256_W                                 # noqa: E402

# P18: la copia preservada del intento 4, no el state_dir de una corrida. Ver
# el docstring de arriba: ruta, fecha y sha de la W que este caso usa.
W_PRESERVADA = RAIZ / "process/corpus_state.json.bak_1793150043_serie2_caso0"
W_PRESERVADA_SHA = "6ca344c3"
W_PRESERVADA_FECHA = "27 oct 2026 07:35 UTC (intento 4 de serie2_caso0)"


def _W_sintetica(n: int = 12, seed: int = 7) -> np.ndarray:
    """Una W con signo mixto y diagonal en cero, como las del corpus."""
    rng = np.random.default_rng(seed)
    A = rng.uniform(-1.0, 1.0, size=(n, n))
    W = (A + A.T) / 2.0
    np.fill_diagonal(W, 0.0)
    return W


def _por_que_no_esta() -> str | None:
    """
    Por qué el caso de la W preservada no corre, o `None` si corre.

    Es lo que el `skip` dice. Un caso que no corre tiene que decir por qué, y
    con qué se lo esperaba: si no, la cobertura se mueve en silencio (P18).
    """
    if not W_PRESERVADA.exists():
        return (f"no está {W_PRESERVADA.relative_to(RAIZ)} — es la copia "
                f"preservada del {W_PRESERVADA_FECHA}, no trackeada a "
                f"propósito, así que en un clon nuevo este caso no corre")
    crudo = json.loads(W_PRESERVADA.read_text()).get("W")
    if crudo is None:
        return f"{W_PRESERVADA.relative_to(RAIZ)} no tiene clave 'W'"
    sha = sha256_W(np.array(crudo, dtype=float))
    if not sha.startswith(W_PRESERVADA_SHA):
        return (f"la W de {W_PRESERVADA.relative_to(RAIZ)} tiene sha "
                f"{sha[:8]} y se esperaba {W_PRESERVADA_SHA}: el archivo "
                f"cambió, y este caso no corre con otra W sin decirlo")
    return None


def _W_preservada() -> np.ndarray:
    """La W del intento 4, con su sha ya verificado por `_por_que_no_esta`."""
    return np.array(json.loads(W_PRESERVADA.read_text())["W"], dtype=float)


def _Ws():
    """
    Las W sobre las que se verifica: las dos sintéticas, y la **preservada**
    si está y su sha coincide (P18). Nunca el state_dir de una corrida.
    """
    out = [("sintetica_N12", _W_sintetica()), ("sintetica_N20", _W_sintetica(20, 3))]
    motivo = _por_que_no_esta()
    out.append(pytest.param(
        f"preservada_intento4_{W_PRESERVADA_SHA}",
        None if motivo else _W_preservada(),
        marks=pytest.mark.skipif(motivo is not None,
                                 reason=f"P18: {motivo}"),
    ))
    return out


# ── la premisa: la interpolación en λ=0 devuelve la misma W ─────────────────

@pytest.mark.parametrize("nombre,W", _Ws())
def test_interpolar_en_lambda_cero_devuelve_la_misma_W(nombre, W) -> None:
    """
    `(1−0)·Wc + 0·W_extremo` tiene que ser `Wc`. **Se compara bit a bit.**

    Es lo único que podría no cumplirse: `0.0 · x` da `-0.0` donde `x` es
    negativo, y `-0.0 + 0.0` da `+0.0`. Por eso se mira, en vez de suponerlo.
    """
    Wc = np.asarray(W, dtype=float).copy()
    W_lam0 = interpolar(Wc, extremo_colapso(Wc), 0.0)
    assert np.array_equal(W_lam0, Wc), (
        f"[{nombre}] la interpolación en λ=0 no devolvió la misma W"
    )


@pytest.mark.parametrize("nombre,W", _Ws())
def test_el_conteo_en_lambda_cero_es_identico_al_baseline(nombre, W) -> None:
    """
    **Lo que justifica el reuso**: el mismo W, el mismo `n_runs` y la misma
    seed dan el **mismo** `N_eff`. Igualdad exacta, no tolerancia.
    """
    Wc = np.asarray(W, dtype=float).copy()
    A0 = count_attractors(Wc, n_runs=N_RUNS_DEFAULT, seed=SEED_DEFAULT)
    W_lam0 = interpolar(Wc, extremo_colapso(Wc), 0.0)
    A_lam0 = count_attractors(W_lam0, n_runs=N_RUNS_DEFAULT, seed=SEED_DEFAULT)
    assert A_lam0 == A0, (
        f"[{nombre}] el conteo en λ=0 ({A_lam0}) no es el baseline ({A0}): el "
        "reuso de A0 no entra"
    )


# ── el resultado: la curva sale igual ───────────────────────────────────────

@pytest.mark.parametrize("nombre,W", _Ws())
def test_el_punto_lambda_cero_de_la_curva_es_exactamente_cero(nombre, W) -> None:
    """
    Consecuencia directa: con `A = A0`, `d_ckm(A0, A0)` es exactamente `0.0` y
    `frac_rec` exactamente `1.0`. **Es lo que se ve en las 7 curvas de los dos
    vivos**, que corrieron antes del reuso: la igualdad ya ocurría.
    """
    reg = calibrate(np.asarray(W, dtype=float))
    curva = reg["condiciones"]["curva"]
    assert curva[0]["lambda"] == 0.0
    assert curva[0]["d_ckm"] == 0.0, "el baseline no se mide contra sí mismo"
    assert curva[0]["frac_rec"] == 1.0


def test_la_grilla_y_el_numero_de_puntos_no_cambiaron() -> None:
    """
    **El patrón no se toca.** El ahorro es de cómputo: la grilla sigue siendo la
    de siempre y la curva sigue teniendo un punto por cada λ. `n_evaluaciones`
    declara **puntos de la curva**, no conteos.
    """
    reg = calibrate(_W_sintetica())
    cond = reg["condiciones"]
    assert tuple(cond["grilla_lambda"]) == tuple(GRILLA_LAMBDA_DEFAULT)
    assert cond["n_evaluaciones"] == len(GRILLA_LAMBDA_DEFAULT)
    assert len(cond["curva"]) == len(GRILLA_LAMBDA_DEFAULT)
