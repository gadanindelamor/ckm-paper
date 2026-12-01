"""
ckm/analytics.py — Attractor Analytics

Co-presence clustering, attractor hierarchy, optimal density (P4).

**Ponderado por masa desde el 17 nov 2026** (`TASK_metrics_integration_v1`,
unidad 1; decisión de delamor del 15 nov, que es la `D2` especificada el 9 sep
2026 y nunca implementada). Hasta hoy `copresence_matrix` **descartaba el
entero que recibía**: una fila por clave, así que una órbita del 0,1% de masa
pesaba igual que una del 50%. En `caso09/informes`, el 99,9% de la masa está
en dos órbitas. Ahora las claves llevan **peso** y la correlación es pesada.

*Control de impacto cero:* con pesos uniformes, la versión pesada da
exactamente lo anterior. Lo verifica `tests/test_metrics_integration.py`, y
antes lo verificaba el paso F2 de `experiments/driver_neel_salamanca.py`, de
donde viene esta implementación —**un solo corazón:** el driver pasa a
importar de acá.

**Nada de este módulo regula.** Todo lo que sale va al panel con
`usado_para_regular: False`.

**Dos umbrales sin criterio, declarados como tales** (son la deuda que el
inventario nombró, ficha 2 y 4): `DEFAULT_N_CLUSTERS = 4` en `cluster_nodes` y
`SATURATION_FRAC = 0.85` en `attractor_stats`. Ninguno está calibrado: son
elecciones heredadas, y se las nombra para que se vean.
"""

from __future__ import annotations

from collections import defaultdict
from typing import TYPE_CHECKING, Mapping, Optional

import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial.distance import squareform

if TYPE_CHECKING:                      # solo anotacion: optimal_density(graph)
    from core import CKMGraph          # noqa: F401  (process/initial_static_model/)


# ─── Co-presence clustering ───────────────────────────────────────────────────

#: El `k` de `cluster_nodes`. **Sin criterio:** viene de la primera escritura
#: del módulo y nadie lo calibró. Se declara para que se vea (inventario,
#: ficha 2).
DEFAULT_N_CLUSTERS = 4

#: El corte de `n_saturated` en `attractor_stats`. **Sin criterio**, igual que
#: el anterior (inventario, ficha 4).
SATURATION_FRAC = 0.85


def orbit_node_weights(
    orbits: Mapping[frozenset, int],
    *,
    weighted: bool = True,
) -> dict[frozenset, float]:
    """
    El adaptador: órbitas de **estados** → claves de **nodos activos**, con peso.

    `landscape_engine.basin_orbits` devuelve `frozenset` de estados completos
    en bytes → conteo. Lo que la co-presencia necesita es `frozenset` de
    **índices de nodo en +1** → peso. Misma forma, contenido distinto; esa
    diferencia es la que tenía trabada la cadena entera.

    **El reparto entre estados:** una órbita es **una** cuenca con **una**
    masa, y el sistema alterna entre sus estados. Se reparte la masa en partes
    iguales entre ellos (elección medida en
    `TASK_representacion_atractores_adaptador_v1`, y la misma que hace
    `experiments/driver_neel_salamanca.py:atractores_para_clusters`, de donde
    viene).

    `weighted=False` reproduce el trato anterior —toda clave vale 1— y es el
    **control de impacto cero** de la ponderación.

    Traída al instrumento el 17 nov 2026. El driver pasa a importarla de acá.
    """
    out: dict[frozenset, float] = {}
    for orbit, count in orbits.items():
        states = sorted(orbit)
        if not states:
            continue
        weight = (count / len(states)) if weighted else 1.0
        for raw in states:
            state = np.frombuffer(raw, dtype=np.float64)
            key = frozenset(int(i) for i in np.nonzero(state > 0)[0])
            out[key] = out.get(key, 0.0) + weight
    return out


def constant_presence_nodes(
    attractors: Mapping[frozenset, float],
    N: int,
) -> list[int]:
    """
    Los nodos de presencia constante: varianza 0 entre las claves.

    Su correlación es **indefinida**, no 0. `copresence_matrix` la pone en 0
    —*"sin información de co-presencia diferencial, no correlación
    artificial"*— y **C.5 pide registrar cuáles fueron**. Esta función es ese
    registro, y por eso devuelve los índices y no un conteo.
    """
    keys = list(attractors.keys())
    X = np.zeros((len(keys), N))
    for idx, key in enumerate(keys):
        for i in key:
            if i < N:
                X[idx, i] = 1.0
    if not keys:
        return list(range(N))
    return [i for i in range(N) if float(np.ptp(X[:, i])) == 0.0]


def copresence_matrix(
    attractors: Mapping[frozenset, float],
    N: int,
) -> np.ndarray:
    """
    Pearson de co-presencia entre nodos, **ponderada por la masa de cada clave**.

    Devuelve la matriz N×N. Las claves son `frozenset` de nodos activos y su
    valor es el peso (masa); con pesos todos iguales, el resultado es
    exactamente `np.corrcoef` sobre las claves únicas, que es lo que este
    módulo hacía hasta el 17 nov 2026.

    Nodos con presencia constante (varianza 0, por ejemplo `traza_inferencia`
    al 84%) dan correlación indefinida. Se reemplaza por 0,0: sin información
    de co-presencia diferencial, no correlación artificial. **Cuáles fueron lo
    dice `constant_presence_nodes`** (C.5 lo pide registrado).
    """
    keys = list(attractors.keys())
    if not keys:
        return np.zeros((N, N))

    X = np.zeros((len(keys), N))
    for idx, key in enumerate(keys):
        for i in key:
            if i < N:
                X[idx, i] = 1.0

    w = np.array([float(attractors[k]) for k in keys], dtype=float)
    if w.sum() <= 0:
        w = np.ones(len(keys))
    w = w / w.sum()

    mu = w @ X
    Xc = X - mu
    cov = (Xc * w[:, None]).T @ Xc
    sd = np.sqrt(np.diag(cov))
    den = np.outer(sd, sd)
    with np.errstate(invalid="ignore", divide="ignore"):
        corr = np.where(den > 0, cov / den, 0.0)
    return np.nan_to_num(corr, nan=0.0)


def cluster_nodes(
    attractors: Mapping[frozenset, float],
    nodes: list[str],
    n_clusters: int = DEFAULT_N_CLUSTERS,
) -> dict[str, list[str]]:
    """
    Agrupa nodos por co-movimiento en el espacio de atractores.
    Devuelve `{etiqueta: [nombres]}`.

    Desde el 17 nov 2026 la correlación de la que parte es **pesada por masa**
    (ver `copresence_matrix`).

    **`n_clusters` no tiene criterio:** `DEFAULT_N_CLUSTERS = 4` es una
    elección heredada y nadie la calibró. Queda declarada en el módulo y
    viaja al panel con cada resultado, para que el número no se lea como
    medido.
    """
    N = len(nodes)
    corr = copresence_matrix(attractors, N)

    dist = 1 - corr
    dist = (dist + dist.T) / 2
    np.fill_diagonal(dist, 0)
    dist = np.clip(dist, 0, 2)

    condensed = squareform(dist)
    Z = linkage(condensed, method="ward")
    labels = fcluster(Z, n_clusters, criterion="maxclust")

    clusters: dict[str, list[str]] = {}
    for c in range(1, n_clusters + 1):
        clusters[f"C{c}"] = [nodes[i] for i in range(N) if labels[i] == c]

    return clusters


#: El umbral de `perfect_oppositions`. **Es el ejemplo de CRITERIOS C.5**
#: (*"pares con correlación por debajo de un umbral (p.ej. −0.90)"*), no un
#: valor calibrado. Declarado el 17 nov 2026.
OPPOSITION_THRESHOLD = -0.90


def perfect_oppositions(
    attractors: Mapping[frozenset, float],
    nodes: list[str],
    threshold: float = OPPOSITION_THRESHOLD,
) -> dict:
    """
    Pares de nodos con co-presencia fuertemente negativa.

    Devuelve `{"pairs": [(a, b, corr)], "threshold": …, "threshold_source": …,
    "constant_presence_nodes": […]}`, ordenado por correlación.

    **Dos cosas que antes no viajaban con el resultado**, y las dos las pide
    C.5 (17 nov 2026):

    - **el umbral es un ejemplo del documento, no un calibrado.** Va en la
      salida para que nadie lea −0,90 como medido;
    - **los nodos de presencia constante van nombrados.** Su correlación es
      indefinida y se la puso en 0; un 0 no está por debajo de −0,90, así que
      no aparecen como oposición — pero tampoco son una medición, y eso tiene
      que verse.
    """
    N = len(nodes)
    corr = copresence_matrix(attractors, N)
    constantes = constant_presence_nodes(attractors, N)

    pairs = []
    for i in range(N):
        for j in range(i + 1, N):
            if corr[i, j] <= threshold:
                pairs.append((nodes[i], nodes[j], float(corr[i, j])))

    return {
        "pairs": sorted(pairs, key=lambda x: x[2]),
        "n_pairs": len(pairs),
        "threshold": float(threshold),
        "threshold_source": "ejemplo de CRITERIOS C.5, sin calibrar",
        "constant_presence_nodes": [nodes[i] for i in constantes if i < len(nodes)],
        "usado_para_regular": False,
    }


# ─── Attractor statistics ─────────────────────────────────────────────────────

def attractor_stats(
    attractors: Mapping[frozenset, float],
    N: int,
) -> dict:
    """
    Resumen de la distribución de atractores, **con `node_presence` pesada (C.4)**.

    `node_presence[i]` es `p_i = Σ_k m_k · [i ∈ k]`, con `m_k` la masa
    normalizada de la clave: **P(nodo i activo en el estado final)**. Responde
    *qué nodos habitan los atractores*, no cuántos hay, y ninguna cantidad de
    C.1–C.3 lo captura.

    **Por qué pesada, medido en CRITERIOS C.4:** promediar sobre claves únicas
    sin ponderar hereda el sesgo de conteo — deriva **0,19** contra **0,03** de
    la versión ponderada al aumentar el presupuesto ×100. Hasta el 17 nov 2026
    esta función hacía justamente lo primero (`presence /= len(unique)`).
    `node_presence_unweighted` queda al lado para poder ver esa diferencia en
    el panel, no por compatibilidad.

    Los tamaños se reportan de las dos formas: por clave única y pesados por
    masa. `n_saturated` usa `SATURATION_FRAC`, que **no tiene criterio** y
    viaja declarado en la salida.
    """
    keys = list(attractors.keys())
    sizes_unique = [len(k) for k in keys]
    weights = np.array([float(attractors[k]) for k in keys], dtype=float)
    total = float(weights.sum())
    masses = weights / total if total > 0 else np.zeros_like(weights)

    presence = np.zeros(N)
    presence_unweighted = np.zeros(N)
    for idx, key in enumerate(keys):
        for i in key:
            if i < N:
                presence[i] += masses[idx]
                presence_unweighted[i] += 1.0
    presence_unweighted /= max(len(keys), 1)

    sizes = np.array(sizes_unique, dtype=float)
    mean_weighted = float(masses @ sizes) if keys else 0.0

    return {
        "n_unique": len(keys),
        "n_runs": total,
        "mean_size_unique": float(np.mean(sizes_unique)) if sizes_unique else 0.0,
        "mean_size_weighted": mean_weighted,
        "mean_frac_N": mean_weighted / N if N else 0.0,
        "std_size": float(np.std(sizes_unique)) if sizes_unique else 0.0,
        "min_size": int(min(sizes_unique)) if sizes_unique else 0,
        "max_size": int(max(sizes_unique)) if sizes_unique else 0,
        "n_saturated": sum(1 for s in sizes_unique if s / N >= SATURATION_FRAC),
        "n_asymmetric": sum(1 for s in sizes_unique if s / N < SATURATION_FRAC),
        "saturation_frac": SATURATION_FRAC,
        "saturation_frac_source": "sin criterio declarado",
        "node_presence": presence.tolist(),
        "node_presence_unweighted": presence_unweighted.tolist(),
        "usado_para_regular": False,
    }


# ─── P4: Optimal density Ω* ──────────────────────────────────────────────────

def optimal_density(
    graph: CKMGraph,
    rho_steps: int = 30,
    n_samples: int = 300,
    seed: int = 42,
) -> dict:
    """
    Measure c(S) vs density for W_base and W_mixta.
    P4 prediction: W_mixta has interior Ω* in ρ ∈ [0.5, 0.8].

    **What is closed about P4, and what is not** (noted 7 Nov 2026, texto 28,
    after reading `experiments/CERRADO_LEER_ANTES_ckm_p1p4_module.md`, the
    lock of 5 Oct 2026). That lock closes **P1 and P4 over a W_pos
    snapshot**: with `force_w_pos=True`, `E[c(S)] = mean(W)·g(ρ)` by
    linearity, so `mean(W) > 0` forces `ρ* = 1.0` and there is no interior
    optimum to find. It states just as explicitly that it does **not** close
    P1–P4 as properties of the Hybrid Model.

    This function is run on **W_mixta**, which has negative weights and is
    therefore outside what the lock closed. The prediction above is not
    reopened here and nothing is rerun: the pointer is added so that nobody
    reads "P4 prediction" without knowing which half of P4 was settled and
    on what. Where the front goes is in
    `process/model_properties_front_20261004/`, under a new series of names.
    """
    np.random.seed(seed)
    N = graph.N
    rho_grid = np.linspace(0.05, 1.0, rho_steps)

    def cs_at_rho(W, rho):
        n_active = max(1, int(rho * N))
        vals = []
        for _ in range(n_samples):
            active = np.random.choice(N, n_active, replace=False)
            sigma = np.full(N, -1.0)
            sigma[active] = 1.0
            pairs = [(i, j) for i in range(N) for j in range(i + 1, N)]
            vals.append(float(np.mean([W[i, j] * sigma[i] * sigma[j] for i, j in pairs])))
        return float(np.mean(vals)), float(np.std(vals))

    cs_means, cs_stds = [], []
    for rho in rho_grid:
        m, s = cs_at_rho(graph.W, rho)
        cs_means.append(m)
        cs_stds.append(s)

    cs_means = np.array(cs_means)
    omega_idx = int(np.argmax(cs_means))
    omega_rho = float(rho_grid[omega_idx])
    omega_interior = omega_rho < 0.95

    # Advantage in zone [0.5, 0.8]
    zone_mask = (rho_grid >= 0.5) & (rho_grid <= 0.8)

    return {
        "rho_grid": rho_grid.tolist(),
        "cs_means": cs_means.tolist(),
        "cs_stds": cs_stds,
        "omega_rho": omega_rho,
        "omega_interior": omega_interior,
        "omega_cs": float(cs_means[omega_idx]),
        "zone_mean_cs": float(np.mean(cs_means[zone_mask])),
        "confirmed": omega_interior,
    }
