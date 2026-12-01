"""
cluster_frontier_density — Cluster Frontier Coercivity

Función propuesta para analytics.py (CKM).

Qué mide: densidad de peso W intra-cluster vs inter-cluster.
Técnica: partición de pares por cluster + mean(W_ij) por grupo.
Representación estructural CKM: coercitividad de cada frontera entre clusters
— cuánto más cohesionado es cada cluster internamente respecto a sus bordes.

Alta coercitividad(Ci, Cj): la frontera resiste el cruce.
Baja coercitividad: clusters porosos, la distinción es débil.
inf: sin aristas inter-cluster (clusters completamente separados en W).
"oposicion": inter < 0 — oposición estructural activa entre clusters. Otro
    régimen: min(intra)/inter no aplica. Semánticamente opuesto a inf.
Cluster de 1 nodo: intra = 0 → coercividad 0, se lee como porosa (anotado).

Claves de frontera: "Ca|Cb" (serializable a JSON).
Ver docs/tasks/TASK_neff_y_frontera_logica_v1.md.

**Las dos coercividades, con dos nombres (17 nov 2026).** CRITERIOS §III.4
nombra dos caminos para la misma palabra, y eso es la `D4` que quedó abierta el
9 sep 2026 en `TASK_criterios_diversidad_services_v1`: *"las dos coercividades
con el mismo nombre"*. Acá entran los dos, y **con nombres distintos**, que es
lo que la TASK pidió declarar:

    copresence_cluster_coercivity  — por los clusters de co-presencia entre
                                     atractores. **Depende de la sonda:** hace
                                     falta muestrear para saber qué órbitas hay.
    spectral_cut_coercivity        — por el corte espectral de W sola (Fiedler
                                     del laplaciano normalizado). **No depende
                                     de la sonda:** es W y nada más.

No miden lo mismo y por eso no comparten nombre: la primera pregunta cuánto
resiste la frontera entre grupos **que co-ocurren en los atractores**; la
segunda, cuánto resiste el mejor corte en dos **del campo**. Las dos usan la
misma fórmula de frontera (`cluster_frontier_density`), que es lo único que
tenían en común y lo que las confundía.

`cluster_frontier_density` no cambió: sigue siendo la fórmula de la frontera,
y ninguna de las dos regula nada (`usado_para_regular: False`).
"""

from __future__ import annotations
import numpy as np

OPOSICION = "oposicion"


def cluster_frontier_density(
    clusters: dict[str, list[str]],
    nodes: list[str],
    W: np.ndarray,
) -> dict:
    """
    Intra- and inter-cluster mean W weight density.

    Parameters
    ----------
    clusters : dict[str, list[str]]
        Partition from cluster_nodes(). {label: [node_names]}
    nodes : list[str]
        Node list matching W row/col order.
    W : np.ndarray
        N×N weight matrix (W_pos or W_mixta).

    Returns
    -------
    dict with keys:
        "intra"      : {label: float}         — mean W within cluster
        "inter"      : {"Ca|Cb": float}       — mean W across cluster pair
        "coercivity" : {"Ca|Cb": float | "oposicion"}
                       inter > 0 → min(intra_a, intra_b) / inter
                       inter = 0 → inf
                       inter < 0 → "oposicion"
        "n_pairs"    : {label or "Ca|Cb": int} — pair counts for each entry
    """
    node_idx = {n: i for i, n in enumerate(nodes)}
    labels = list(clusters.keys())

    # ── intra-cluster ─────────────────────────────────────────────────────────
    intra: dict[str, float] = {}
    n_pairs_intra: dict[str, int] = {}
    for label, members in clusters.items():
        idxs = [node_idx[m] for m in members if m in node_idx]
        if len(idxs) < 2:
            intra[label] = 0.0
            n_pairs_intra[label] = 0
            continue
        pairs = [(idxs[i], idxs[j])
                 for i in range(len(idxs))
                 for j in range(i + 1, len(idxs))]
        intra[label] = float(np.mean([W[i, j] for i, j in pairs]))
        n_pairs_intra[label] = len(pairs)

    # ── inter-cluster and coercivity ──────────────────────────────────────────
    inter: dict[str, float] = {}
    coercivity: dict[str, object] = {}
    n_pairs_inter: dict[str, int] = {}
    for ai in range(len(labels)):
        for bi in range(ai + 1, len(labels)):
            a, b = labels[ai], labels[bi]
            a_idxs = [node_idx[m] for m in clusters[a] if m in node_idx]
            b_idxs = [node_idx[m] for m in clusters[b] if m in node_idx]
            if not a_idxs or not b_idxs:
                continue
            pairs = [(i, j) for i in a_idxs for j in b_idxs]
            inter_val = float(np.mean([W[i, j] for i, j in pairs]))
            clave = f"{a}|{b}"
            inter[clave] = inter_val
            n_pairs_inter[clave] = len(pairs)
            if inter_val > 1e-12:
                coercivity[clave] = min(intra[a], intra[b]) / inter_val
            elif inter_val < -1e-12:
                coercivity[clave] = OPOSICION
            else:
                coercivity[clave] = float("inf")

    return {
        "intra": intra,
        "inter": inter,
        "coercivity": coercivity,
        "n_pairs": {**n_pairs_intra, **n_pairs_inter},
    }


# ── uso típico ────────────────────────────────────────────────────────────────
#
# from ckm.analytics import cluster_nodes
# from cluster_frontier_density import cluster_frontier_density
#
# clusters = cluster_nodes(attractors, nodes, n_clusters=4)
# result = cluster_frontier_density(clusters, nodes, graph.W)
#
# for clave, h in result["coercivity"].items():
#     ca, cb = clave.split("|")
#     print(f"{ca}↔{cb}  coercivity={h}  "
#           f"intra=({result['intra'][ca]:.4f}, {result['intra'][cb]:.4f})  "
#           f"inter={result['inter'][clave]:.4f}")


# ── Los dos caminos de la D4 — 17 nov 2026, TASK_metrics_integration_v1 ──────


def _negative_intra(resultado: dict) -> list[str]:
    """
    Las fronteras donde `min(intra)` es **negativo**. Medido, no corregido.

    La fórmula es `min(intra_a, intra_b) / inter`. El docstring del módulo
    enumera tres casos por el signo de `inter` (positivo, cero, negativo) y
    **no dice nada del signo de `intra`**: con una W con negativos —la de
    cualquier vivo— un cluster puede tener peso interno negativo, y entonces
    la coercividad sale **negativa**, que no es "alta" ni "baja" ni
    "oposición". Es un régimen que el módulo no nombra.

    Medido el 17 nov 2026 sobre la W del vivo del 16 nov: pasa de verdad
    (`C2|C4` dio −4,0). **No se cambia la fórmula** —eso es semántica del
    modelo, y la decide delamor—: se declara dónde ocurre, para que el número
    no se lea como una coercividad común.
    """
    intra = resultado.get("intra", {})
    fuera = []
    for clave in resultado.get("coercivity", {}):
        a, b = clave.split("|")
        if min(intra.get(a, 0.0), intra.get(b, 0.0)) < 0:
            fuera.append(clave)
    return fuera


def copresence_cluster_coercivity(
    attractors,
    nodes: list[str],
    W: np.ndarray,
    n_clusters: int = None,
) -> dict:
    """
    **Camino 1 — por los clusters de co-presencia.** Depende de la sonda.

    Agrupa los nodos por co-movimiento en el espacio de atractores
    (`analytics.cluster_nodes`, con la correlación **pesada por masa** desde
    hoy) y mide la frontera entre esos clusters sobre W.

    `attractors` es `{frozenset(nodos activos): peso}`, tal como lo devuelve
    `analytics.orbit_node_weights` sobre `landscape_engine.basin_orbits`: el
    **mismo sorteo** que N_eff y las masas, sin una relajación de más.

    Lleva declarado de dónde sale su partición, porque es lo que lo distingue
    del otro camino, y `n_clusters`, que **no tiene criterio**.
    """
    from analytics import DEFAULT_N_CLUSTERS, cluster_nodes

    k = DEFAULT_N_CLUSTERS if n_clusters is None else n_clusters
    clusters = cluster_nodes(attractors, nodes, n_clusters=k)
    out = dict(cluster_frontier_density(clusters, nodes, W))
    out.update({
        "frontiers_with_negative_intra": _negative_intra(out),
        "clusters": {label: list(members) for label, members in clusters.items()},
        "n_clusters": k,
        "n_clusters_source": "sin criterio declarado",
        "partition_from": "copresencia pesada entre atractores (depende de la sonda)",
        "usado_para_regular": False,
    })
    return out


def spectral_cut_coercivity(W: np.ndarray, nodes: list[str]) -> dict:
    """
    **Camino 2 — por el corte espectral de W sola.** No depende de la sonda.

    Parte W en dos por el vector de Fiedler del laplaciano normalizado (el
    mismo de SALAMANCA, `experiments/driver_neel_salamanca.py:particion_espectral`),
    cortando por la **mediana** —así las dos mitades no quedan vacías—, y mide
    la frontera con la misma fórmula que el otro camino.

    Devuelve también `ncut`, que es el costo del corte: cuanto más chico, más
    separadas están las dos mitades en W.

    `causa` dice por qué no se pudo medir, cuando no se pudo: con menos de 4
    nodos, con algún nodo aislado (grado 0) o cuando la mediana deja una mitad
    vacía. Eso no es un 0.
    """
    from spectral_structure import spectral_partition

    A = np.abs(np.asarray(W, dtype=float)).copy()
    np.fill_diagonal(A, 0.0)
    N = A.shape[0]
    vacio = {
        "intra": {}, "inter": {}, "coercivity": {}, "n_pairs": {},
        "ncut": None, "groups": {}, "n_cut_edges": 0,
        "partition_from": "corte espectral de W sola (no depende de la sonda)",
        "usado_para_regular": False,
    }
    # Un solo Fiedler: el corte vive en `spectral_structure` desde el 17 nov
    # 2026. Acá había una segunda copia, escrita esa misma mañana en la unidad
    # 1; dos implementaciones del mismo corte es cómo un nombre diverge.
    g, ncut_val, causa = spectral_partition(W)
    if g is None:
        return {**vacio, "causa": causa}

    grupos = {
        "S1": [nodes[i] for i in range(N) if g[i] and i < len(nodes)],
        "S2": [nodes[i] for i in range(N) if not g[i] and i < len(nodes)],
    }
    out = dict(cluster_frontier_density(grupos, nodes, np.asarray(W, dtype=float)))
    out.update({
        "ncut": ncut_val,
        "groups": grupos,
        "n_cut_edges": int(np.count_nonzero(A[np.ix_(g, ~g)])),
        "fiedler_split": "mediana",
        "partition_from": "corte espectral de W sola (no depende de la sonda)",
        "causa": None,
        "usado_para_regular": False,
    })
    return out
