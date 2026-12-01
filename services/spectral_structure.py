"""
spectral_structure.py — el corte espectral, SALAMANCA y Néel, en el instrumento

Lo que hasta el 17 nov 2026 vivía **sólo** en `experiments/driver_neel_salamanca.py`:
las DEFS v21 desarrollan estos dos nombres 34 veces y el instrumento no los
tenía (inventario, fichas 24 y 25). Entran por
`TASK_metrics_integration_v1`, unidad 2, punto 11.

    spectral_partition  — el Fiedler del laplaciano normalizado: parte W en dos
    ncut               — el costo del corte
    salamanca          — ¿ese corte existe, o es lo que daría el azar?
    neel_sweep         — barrido de β: cuánto resiste cada par cruzante
    shuffled_weight_null — un nulo barajando los pesos de W

**Un solo Fiedler.** `cluster_frontier_density.spectral_cut_coercivity` tenía
su propia copia desde esta misma mañana —la escribí yo, unidad 1— y ahora
importa de acá. Dos implementaciones del mismo corte es exactamente la forma
en que un nombre diverge, y la encontré escribiendo la unidad 2.

**Dos cosas que no se tapan, y las dos cambian cómo se lee el resultado:**

1. **El nulo de acá no es el nulo del driver.** El driver baraja los **textos**
   y vuelve a extraer W en cada réplica: su nulo es el de la **tubería de
   extracción**. `shuffled_weight_null` baraja los **pesos de W** y deja la
   extracción afuera: es un nulo **más débil**, porque no pregunta si la
   estructura viene del texto, sino si viene de algo más que la distribución
   de pesos. Son dos preguntas distintas y por eso `salamanca` recibe sus
   nulos **del que llama**: quien mide elige su nulo y lo declara.
2. **Néel no tiene control positivo.** El barrido mide dónde cada par cruzante
   pierde correlación, pero **nadie verificó todavía que el método encuentre
   una temperatura de Néel plantada en un campo que la tenga**. Hasta que eso
   se haga, el resultado describe la curva y no confirma nada:
   `control_positivo: "pendiente"` viaja en la salida.

Nada de este módulo regula: todo sale con `usado_para_regular: False`.

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

from typing import Iterable, Optional, Sequence

import numpy as np

from landscape_engine import beta_c_landscape, boltzmann_warmup, sample_s0


def ncut(A: np.ndarray, g: np.ndarray) -> float:
    """El `ncut` de la bipartición `g`: `cut · (1/vol0 + 1/vol1)`.

    Más chico = corte más barato = las dos mitades están más separadas.
    `inf` si alguna mitad no tiene volumen."""
    cut = float(A[np.ix_(g, ~g)].sum())
    vol0, vol1 = float(A[g].sum()), float(A[~g].sum())
    if vol0 <= 0 or vol1 <= 0:
        return float("inf")
    return float(cut * (1.0 / vol0 + 1.0 / vol1))


def spectral_partition(W: np.ndarray) -> tuple:
    """
    Parte W en dos por el **Fiedler del laplaciano normalizado**, cortando por
    la mediana. Devuelve `(máscara, ncut, causa)`.

    La máscara es `None` **con causa** cuando el corte no se puede medir: con
    menos de 4 nodos, con algún nodo de grado 0, o si la mediana deja una
    mitad vacía. Ninguna de las tres es un corte de costo 0.

    Es la misma rutina de `experiments/driver_neel_salamanca.py:particion_espectral`,
    traída al instrumento; lo que se agrega es la **causa**, porque un `None`
    sin causa no dice qué pasó.
    """
    A = np.abs(np.asarray(W, dtype=float)).copy()
    np.fill_diagonal(A, 0.0)
    N = A.shape[0]
    if N < 4:
        return None, None, f"N={N}: hacen falta al menos 4 nodos"
    grados = A.sum(axis=1)
    if (grados <= 0).any():
        return None, None, "hay nodos de grado 0 en W"
    dm = 1.0 / np.sqrt(grados)
    L = np.eye(N) - (dm[:, None] * A * dm[None, :])
    _, vectores = np.linalg.eigh(L)
    fiedler = vectores[:, 1] * dm
    g = fiedler > np.median(fiedler)
    if g.all() or (~g).all():
        return None, None, "la mediana del Fiedler deja una mitad vacía"
    return g, ncut(A, g), None


def shuffled_weight_null(W: np.ndarray, seed: int) -> np.ndarray:
    """
    Un nulo barajando los **pesos** del triángulo superior de W.

    Conserva el multiconjunto de pesos y destruye con quién va cada uno.
    **No es el nulo del driver**, que baraja los textos y vuelve a extraer W:
    éste deja la extracción afuera y por eso es **más débil**. Se nombra así
    para que nadie compare dos p-valores que no preguntan lo mismo.
    """
    A = np.asarray(W, dtype=float).copy()
    N = A.shape[0]
    iu = np.triu_indices(N, 1)
    pesos = A[iu].copy()
    np.random.default_rng(seed).shuffle(pesos)
    out = np.zeros_like(A)
    out[iu] = pesos
    return out + out.T


def salamanca(
    W: np.ndarray,
    nulls: Optional[Iterable[np.ndarray]] = None,
    *,
    alpha: float = 0.05,
) -> dict:
    """
    **SALAMANCA** — ¿la bipartición de W existe, o es lo que daría el azar?

    Mide el `ncut` observado y lo compara contra el `ncut` de cada W nula. El
    corte observado tiene que ser **menor** que el del nulo (más barato), así
    que `p` es la fracción de nulos que lo igualan o lo mejoran.

    **Los nulos los pasa el que llama**, y es a propósito: el nulo **es** la
    pregunta. El del driver baraja los textos y vuelve a extraer W —pregunta
    si la estructura viene del texto—; `shuffled_weight_null` baraja los pesos
    —pregunta si viene de algo más que su distribución—. Sin nulos, `p` es
    `None` y `existe` también: no hay con qué comparar, y eso no es un "no".

    `alpha` se declara en la salida: 0,05 es convención, no calibrado.
    """
    g, observado, causa = spectral_partition(W)
    salida = {
        "ncut": observado,
        "partition": None if g is None else [bool(x) for x in g],
        "n_T0": None if g is None else int(g.sum()),
        "n_T1": None if g is None else int((~g).sum()),
        "p": None,
        "existe": None,
        "n_nulos": 0,
        "null_median": None,
        "null_p10": None,
        "alpha": alpha,
        "alpha_source": "convención, sin calibrar",
        "causa": causa,
        "usado_para_regular": False,
    }
    if g is None or nulls is None:
        if g is not None and nulls is None:
            salida["causa"] = "sin nulos: p no se puede medir, y eso no es un 'no'"
        return salida

    valores = []
    for Wn in nulls:
        _, n, _ = spectral_partition(Wn)
        if n is not None and np.isfinite(n):
            valores.append(n)
    if not valores:
        salida["causa"] = "ningún nulo dio un ncut medible"
        return salida

    arr = np.array(valores, dtype=float)
    p = float((arr <= observado).mean())
    salida.update({
        "p": p,
        "existe": bool(p < alpha),
        "n_nulos": int(arr.size),
        "null_median": float(np.median(arr)),
        "null_p10": float(np.percentile(arr, 10)),
        "causa": None,
    })
    return salida


def pair_correlations(
    W: np.ndarray,
    beta: float,
    *,
    n_samples: int = 200,
    n_warmup: int = 400,
    seed: int = 0,
) -> np.ndarray:
    """Correlación de Pearson entre nodos sobre muestras calentadas a 1/beta."""
    rng = np.random.default_rng(seed)
    N = W.shape[0]
    S = np.empty((n_samples, N))
    for m in range(n_samples):
        S[m] = boltzmann_warmup(rng, sample_s0(rng, N, None), W, beta, n_warmup)
    return np.nan_to_num(np.corrcoef(S.T))


def neel_sweep(
    W: np.ndarray,
    partition: Optional[Sequence[bool]] = None,
    *,
    n_betas: int = 15,
    n_samples: int = 200,
    n_warmup: int = 400,
    seed: int = 0,
    drop_threshold: float = 0.1,
) -> dict:
    """
    **Néel** — barrido de β de frío a caliente sobre los pares que cruzan la
    frontera.

    Para cada β mide la correlación media **interna** (pares del mismo lado) y
    **cruzada**, y su diferencia `S`. Después, por par cruzante, el primer β
    donde `|C|` cae por debajo de `drop_threshold`: dónde ese par "suelta".

    **No tiene control positivo, y la salida lo dice**
    (`control_positivo: "pendiente"`). Nadie verificó todavía que el método
    encuentre una temperatura de Néel **plantada** en un campo que la tenga,
    así que la curva describe lo que pasa y **no confirma** que lo que se ve
    sea una transición. Mientras eso falte, el número se mira, no se afirma.

    `drop_threshold` es una elección: 0,1 viene del driver y **no está
    calibrado**; viaja declarado.

    `partition` es la bipartición; sin ella se usa la del corte espectral.
    """
    W = np.asarray(W, dtype=float)
    if partition is None:
        g, _, causa = spectral_partition(W)
        if g is None:
            return {"curve": [], "causa": causa, "control_positivo": "pendiente",
                    "usado_para_regular": False}
    else:
        g = np.asarray(partition, dtype=bool)

    bc = beta_c_landscape(W) or 1.0
    betas = np.geomspace(bc * 8, bc / 8, n_betas)
    ii, jj = np.triu_indices(W.shape[0], 1)
    cruza = g[ii] != g[jj]
    if not cruza.any():
        return {"curve": [], "causa": "no hay pares que crucen la frontera",
                "control_positivo": "pendiente", "usado_para_regular": False}

    curva = []
    por_par = []
    for b in betas:
        C = pair_correlations(W, float(b), n_samples=n_samples,
                              n_warmup=n_warmup, seed=seed)
        u = C[ii, jj]
        curva.append({
            "beta": float(b),
            "C_internal": float(u[~cruza].mean()),
            "C_crossing": float(u[cruza].mean()),
            "S": float(u[~cruza].mean() - u[cruza].mean()),
        })
        por_par.append(np.abs(u[cruza]).copy())

    matriz = np.array(por_par)
    resistencia = []
    for k in range(matriz.shape[1]):
        columna = matriz[:, k]
        idx = int(np.argmax(columna < drop_threshold)) if (columna < drop_threshold).any() \
            else int(len(columna) - 1)
        resistencia.append({
            "pair": (int(ii[cruza][k]), int(jj[cruza][k])),
            "beta_release": float(betas[idx]),
        })

    return {
        "curve": curva,
        "beta_c_landscape": float(bc),
        "n_crossing_pairs": int(cruza.sum()),
        "pair_release": sorted(resistencia, key=lambda r: r["beta_release"]),
        "drop_threshold": drop_threshold,
        "drop_threshold_source": "viene del driver, sin calibrar",
        "control_positivo": "pendiente",
        "nota": ("sin control positivo: nadie verificó que el método encuentre "
                 "una temperatura de Néel plantada. La curva describe; no confirma"),
        "causa": None,
        "usado_para_regular": False,
    }
