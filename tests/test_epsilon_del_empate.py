"""
test_epsilon_del_empate.py — la regla de empate con ε declarado (P19 A)

Texto para Code 25, punto 1 (e). 6 nov 2026.

**Qué afirma cada test, y contra qué.** La regla escrita del paso dice que el
empate conserva `σ_i`. Hasta el 5 nov 2026 el paso comparaba `h` con 0 en
float64, y ahí el empate exacto casi nunca ocurría: `h` salía ±1e-17 y el nodo
se volteaba. Desde el 6 nov el paso es `|h_i| ≤ ε ⇒ conserva σ_i`, con
`ε = landscape_engine.epsilon_empate(W)`.

Los tests **no repiten la fórmula del código**: la W del primer bloque se
construye para que el `h` exacto sea 0 y el `h` de float64 **no** lo sea, y eso
se verifica con `Fraction` —aritmética exacta, otra implementación— antes de
mirar qué hace el paso. Un test que recalculara `np.where(h > eps, …)` no
encontraría nada.

Lo que estos tests **no** cubren: que ε quepa en el hueco de las W del corpus.
Eso es enumeración de los 2^N estados de 16 W y vive en
`experiments/epsilon_del_empate_16W.py`, con su JSON fechado; acá sólo se
afirma lo que se puede afirmar sin correrlo.
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import sys

import numpy as np
import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "services"))
sys.path.insert(0, str(RAIZ / "experiments"))

from landscape_engine import (EPSILON_EMPATE_FORMA, REGLA_DE_EMPATE,  # noqa: E402
                              U_FLOAT64, epsilon_empate, relax_orbit)


# ── la W donde el exacto cancela y el float no ──────────────────────────────
#
# 0,1 + 0,2 − 0,3 es 0 exacto y 5,55e-17 en float64: el caso clásico, y acá es
# la fila 0 de W contra σ = (−1, +1, +1, +1) con el signo dado vuelta.

PESOS = (Fraction(1, 10), Fraction(2, 10), Fraction(-3, 10))


def _W_que_cancela() -> np.ndarray:
    """W simétrica, diagonal 0, cuya fila 0 cancela en exacto y no en float."""
    W = np.zeros((4, 4))
    for j, w in enumerate(PESOS, start=1):
        W[0, j] = W[j, 0] = float(w)
    return W


SIGMA = np.array([-1.0, 1.0, 1.0, 1.0])


def test_el_h_del_nodo_0_es_cero_exacto_y_no_cero_en_float() -> None:
    """
    La premisa de todo lo demás, verificada con `Fraction` y no con la fórmula
    del código: `h_0` exacto es **0**, y el `h_0` que calcula numpy **no**.

    Si esta igualdad dejara de valer (otro numpy, otra máquina), los dos tests
    de abajo dejarían de probar lo que dicen probar, y se verían fallar acá
    primero.
    """
    W = _W_que_cancela()
    exacto = sum(w * Fraction(int(s)) for w, s in zip(PESOS, SIGMA[1:]))
    assert exacto == 0

    h_float = float((W @ SIGMA)[0])
    assert h_float != 0.0
    assert abs(h_float) < 1e-15        # es ruido de redondeo, no una señal


def test_el_empate_conserva_sigma_i() -> None:
    """
    El paso del código conserva `σ_0 = −1` donde el `h` exacto es 0.

    Con el paso de antes del 6 nov 2026 —`h > 0` contra 0— `h_0 = +5,55e-17`
    daba `σ_0 = +1`: el nodo se volteaba. Con ε, el empate conserva, que es lo
    que la regla escrita dice.
    """
    W = _W_que_cancela()
    un_paso = relax_orbit(SIGMA, W, max_iter=1)[3]
    assert un_paso[0] == -1.0, (
        "el empate exacto no conservó σ_0: el paso decidió con el ruido de "
        f"redondeo (h_0 = {float((W @ SIGMA)[0]):.3e})"
    )
    # los otros tres nodos no son empate y sí deciden
    assert list(un_paso[1:]) == [-1.0, -1.0, 1.0]


def test_epsilon_cubre_ese_ruido_y_no_toca_las_senales_de_esta_W() -> None:
    """
    ε está **entre** el ruido de redondeo y el |h| más chico que no es empate.

    Es el hueco del punto 1 (b), acá sobre una W de cuatro nodos donde las dos
    puntas se pueden escribir: el ruido es el `h_0` de float64 y la señal más
    chica es 0,1 (el peso más chico de la fila).
    """
    W = _W_que_cancela()
    eps = epsilon_empate(W)
    ruido = abs(float((W @ SIGMA)[0]))
    assert ruido < eps < 0.1


def test_epsilon_es_funcion_de_N_y_de_los_pesos() -> None:
    """
    ε no es una constante: escala con N y con los pesos de W, que es lo que
    `EPSILON_EMPATE_FORMA` dice.

    Dos W con los mismos pesos y distinto N dan distinto ε; la misma W por un
    factor da ε por el mismo factor (es homogénea de grado 1 en W).
    """
    W = _W_que_cancela()
    eps = epsilon_empate(W)

    assert epsilon_empate(10.0 * W) == pytest.approx(10.0 * eps, rel=1e-12)

    grande = np.zeros((8, 8))
    grande[:4, :4] = W
    assert epsilon_empate(grande) == pytest.approx(2.0 * eps, rel=1e-12)

    # u es el de float64, no un número escrito a mano
    assert U_FLOAT64 == float(np.finfo(np.float64).eps) / 2.0


def test_la_regla_declarada_es_la_que_el_paso_aplica() -> None:
    """
    Los rótulos que la Config declara son los del engine, **la misma
    definición**: no hay dos constantes que tengan que coincidir.
    """
    from ckm_landscape_config import CKMlandscapeConfig

    cfg = CKMlandscapeConfig(sampling_mode="uniform")
    decl = cfg.regla_de_empate
    assert decl["regla"] == REGLA_DE_EMPATE
    assert decl["epsilon"] == EPSILON_EMPATE_FORMA
    assert decl["u_float64"] == U_FLOAT64
    assert decl == cfg.panel()["regla_de_empate"]
    assert decl == cfg.to_dict()["regla_de_empate"]

    W = _W_que_cancela()
    assert cfg.epsilon_empate_de(W) == epsilon_empate(W)


# ── el colapso: F(20) no se mueve, y eso se demuestra ───────────────────────

F_20_DEL_CODIGO = 2.6122437437645316
"""
`F(20)` bajo la medida del código, el número que el paper cita. Es el
`n_eff_exacto` de `experiments/piso_del_colapso_resultado.json` para N = 20 y
la `n_eff_forma_cerrada` del lema, que coinciden.
"""


def test_en_la_W_del_colapso_epsilon_no_puede_cambiar_ningun_paso() -> None:
    """
    **Se demuestra, no se corre** (regla del proyecto).

    En la W del colapso todos los acoplamientos valen la escala `e` y la
    diagonal es 0, así que `h_i = e · (S − σ_i)` con `S = Σ_j σ_j` **entero**:
    `h_i` es un múltiplo entero de `e`, exacto en float64, y `|h_i| ≥ e` cuando
    no es 0. ε vale `2 · N · u · (N−1) · e`, que para N = 20 es ~1e-14 · e.
    Siendo ε ≪ e, ningún `h_i` cae en la banda de empate salvo los que ya eran
    0: el paso con ε y el paso sin ε son el mismo mapa, y por lo tanto F(20) no
    se mueve.

    El test afirma la desigualdad que cierra el argumento —no enumera 2^20
    estados para verla— y, al lado, la forma cerrada del lema.
    """
    import piso_del_colapso as PC

    N = 20
    W = PC.W_colapso(N)
    e = float(W[0, 1])
    eps = epsilon_empate(W)

    assert eps < e, "ε no es chico contra la escala: el argumento no cierra"
    assert eps == pytest.approx(2 * N * U_FLOAT64 * (N - 1) * e, rel=1e-12)
    assert PC.forma_cerrada(N, "codigo") == pytest.approx(F_20_DEL_CODIGO,
                                                          rel=1e-12)


def test_el_colapso_sigue_dando_F_con_el_paso_de_hoy() -> None:
    """
    El control corrido, en el N más chico donde el lema tiene el caso par y la
    enumeración entra en un test: `N = 12`. El paso con ε da exactamente la
    órbita que el lema predice, en **todos** los 2^12 estados.

    La forma cerrada y la enumeración de ese N coinciden, y es la misma función
    que da F(20). Lo de N = 20 queda demostrado en el test de arriba.
    """
    import piso_del_colapso as PC

    N = 12
    d = PC.verificar_paso_vectorizado(N)
    assert d["discrepancias_en_el_primer_paso"] == 0

    enum = PC.masas_por_enumeracion(N, "codigo")
    assert enum["pesos_suman_1"] == pytest.approx(1.0, rel=1e-12)
    assert enum["n_eff_exacto"] == pytest.approx(PC.forma_cerrada(N, "codigo"),
                                                 rel=1e-9)
