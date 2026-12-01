"""Las métricas que entraron el 17 nov 2026, con su control.

`TASK_metrics_integration_v1`, unidad 1. Cada cantidad entra **validada**: un
control con resultado conocido —plantado, enumerado, o la versión anterior— y
no "pasó la suite".

Lo que se observa acá:

- **el control de impacto cero de la ponderación:** con pesos uniformes, la
  co-presencia pesada da **exactamente** lo que daba `np.corrcoef` sobre las
  claves únicas, que es lo que el módulo hacía hasta hoy;
- **un solo sorteo:** `basin_orbits` y `basin_counts` son el mismo recorrido;
- **los controles plantados** de D.1 a D.5, `T_k` y las dos coercividades;
- **nada regula:** cada cantidad del bloque nuevo del panel lleva
  `usado_para_regular: False`, y el test lo recorre entero en vez de confiar
  en que esté;
- **los relojes no están en el panel:** van en la línea de la trayectoria.

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "services"))

from analytics import (  # noqa: E402
    DEFAULT_N_CLUSTERS,
    OPPOSITION_THRESHOLD,
    SATURATION_FRAC,
    attractor_stats,
    constant_presence_nodes,
    copresence_matrix,
    orbit_node_weights,
    perfect_oppositions,
)
from cluster_frontier_density import (  # noqa: E402
    copresence_cluster_coercivity,
    spectral_cut_coercivity,
)
from field_diagnostics import (  # noqa: E402
    DYADIC_K,
    exactness_diagnostics,
    frustration_index,
    marginal_cv,
    negative_weight_fraction,
    spectrum,
)
from landscape_engine import (  # noqa: E402
    basin_counts,
    basin_orbits,
    top_k_mass,
)


def _W_aleatoria(n: int = 10, seed: int = 11) -> np.ndarray:
    rng = np.random.default_rng(seed)
    W = rng.normal(size=(n, n))
    W = (W + W.T) / 2
    np.fill_diagonal(W, 0.0)
    return W


# ── un solo sorteo ──────────────────────────────────────────────────────────

def test_basin_orbits_es_el_mismo_recorrido_que_basin_counts():
    """Mismo sorteo, misma seed, mismos conteos: sólo cambia si se conserva la órbita."""
    W = _W_aleatoria()
    orbitas = basin_orbits(W, n_runs=300, seed=5)
    cuentas, n = basin_counts(W, n_runs=300, seed=5)
    assert sum(orbitas.values()) == n == 300
    assert sorted(orbitas.values(), reverse=True) == list(cuentas)


# ── la ponderación por masa (D2 de septiembre, decidida el 15 nov) ──────────

def test_control_de_impacto_cero_de_la_ponderacion():
    """Con pesos uniformes, la versión pesada da **exactamente** la anterior.

    "La anterior" se reconstruye acá con `np.corrcoef` sobre las claves
    únicas, que es lo que `copresence_matrix` hacía hasta el 17 nov 2026. Es
    el mismo control que el paso F2 del driver.
    """
    W = _W_aleatoria()
    orbitas = basin_orbits(W, n_runs=300, seed=5)
    claves = orbit_node_weights(orbitas, weighted=False)
    N = W.shape[0]

    X = np.zeros((len(claves), N))
    for fila, clave in enumerate(claves):
        for i in clave:
            X[fila, i] = 1.0
    anterior = np.nan_to_num(np.corrcoef(X.T), nan=0.0)

    assert np.allclose(copresence_matrix(claves, N), anterior, atol=1e-12)


def test_la_masa_se_reparte_entre_los_estados_de_la_orbita():
    """El peso total es el de las muestras, y una órbita de período p se parte en p."""
    W = _W_aleatoria()
    orbitas = basin_orbits(W, n_runs=200, seed=1)
    claves = orbit_node_weights(orbitas)
    assert sum(claves.values()) == pytest.approx(200.0)
    assert sum(orbit_node_weights(orbitas, weighted=False).values()) == pytest.approx(
        float(len(set(orbit_node_weights(orbitas, weighted=False))))
    )


def test_node_presence_pesada_difiere_de_la_no_pesada():
    """C.4: promediar sobre claves únicas hereda el sesgo de conteo.

    No se afirma cuánto: se afirma que **son dos cantidades distintas** y que
    las dos viajan, que es lo que permite mirarlas.
    """
    W = _W_aleatoria()
    claves = orbit_node_weights(basin_orbits(W, n_runs=300, seed=2))
    stats = attractor_stats(claves, W.shape[0])
    pesada = np.array(stats["node_presence"])
    plana = np.array(stats["node_presence_unweighted"])
    assert pesada.shape == plana.shape == (W.shape[0],)
    assert not np.allclose(pesada, plana)
    assert stats["saturation_frac"] == SATURATION_FRAC
    assert stats["saturation_frac_source"] == "sin criterio declarado"


# ── D.1 — frustración ───────────────────────────────────────────────────────

def test_frustracion_control_plantado():
    """Un triángulo con un solo negativo está frustrado; con tres positivos, no."""
    frustrado = np.array([[0.0, 1.0, 1.0], [1.0, 0.0, -1.0], [1.0, -1.0, 0.0]])
    balanceado = np.array([[0.0, 1.0, 1.0], [1.0, 0.0, 1.0], [1.0, 1.0, 0.0]])
    assert frustration_index(frustrado)["index"] == 1.0
    assert frustration_index(balanceado)["index"] == 0.0
    # dos negativos: el producto vuelve a ser positivo. No es "más frustrado".
    dos_neg = np.array([[0.0, -1.0, 1.0], [-1.0, 0.0, -1.0], [1.0, -1.0, 0.0]])
    assert dos_neg[0, 1] * dos_neg[1, 2] * dos_neg[0, 2] > 0
    assert frustration_index(dos_neg)["index"] == 0.0


def test_la_frustracion_no_se_mueve_al_escalar():
    """Depende sólo de los signos: amplificar los negativos ×16 no la mueve."""
    W = _W_aleatoria()
    escalada = W.copy()
    escalada[escalada < 0] *= 16
    assert (frustration_index(W)["index"]
            == frustration_index(escalada)["index"])


def test_sin_triangulos_completos_no_hay_indice():
    """Sin denominador, `index` es `None` — no 0."""
    W = np.zeros((4, 4))
    W[0, 1] = W[1, 0] = 1.0
    r = frustration_index(W)
    assert r["index"] is None and r["complete_triangles"] == 0


# ── D.2 — peso negativo relativo ────────────────────────────────────────────

def test_frac_neg_control_plantado_y_el_teorema():
    """Mitad del peso en oposición da 0,5; con W ≥ 0 da 0 **por teorema**."""
    W = np.array([[0.0, 1.0, -1.0], [1.0, 0.0, 0.0], [-1.0, 0.0, 0.0]])
    r = negative_weight_fraction(W)
    assert r["frac_neg"] == pytest.approx(0.5)
    assert r["n_negative_pairs"] == 1 and r["w_is_non_negative"] is False

    positiva = np.abs(W)
    rp = negative_weight_fraction(positiva)
    assert rp["frac_neg"] == 0.0 and rp["w_is_non_negative"] is True


def test_frac_neg_de_la_W_del_vivo_no_es_cero():
    """Medido: la W del vivo del 16 nov tiene negativos, y la TASK decía que no.

    La TASK dice *"con W ≥ 0 da 0 por teorema"*. Eso vale para `W_pos`; la W
    de un vivo no es ésa. Este test ata esa medición a la corrida registrada.
    """
    ruta = Path("process/serie2_caso0_20261116T034400Z/corpus_state.json")
    if not ruta.is_file():
        pytest.skip("el vivo del 16 nov no está en este clon")
    W = np.array(json.loads(ruta.read_text())["W"])
    r = negative_weight_fraction(W)
    assert r["n_negative_pairs"] == 50
    assert r["frac_neg"] == pytest.approx(0.2159, abs=1e-4)
    assert frustration_index(W)["index"] == pytest.approx(0.2490, abs=1e-4)


# ── D.3 y D.4 ───────────────────────────────────────────────────────────────

def test_espectro_control_conocido():
    """Para [[0,1],[1,0]] los autovalores son −1 y 1, y la brecha 2."""
    W = np.array([[0.0, 1.0], [1.0, 0.0]])
    r = spectrum(W)
    assert r["lambda_min"] == pytest.approx(-1.0)
    assert r["lambda_max"] == pytest.approx(1.0)
    assert r["gap"] == pytest.approx(2.0)
    assert r["threshold_declared"] is None  # entra sin criterio, y lo dice


def test_cv_de_marginales_control_plantado():
    """Marginales iguales → CV 0. Una periferia lo levanta."""
    anillo = np.array([[0.0, 1.0, 1.0], [1.0, 0.0, 1.0], [1.0, 1.0, 0.0]])
    assert marginal_cv(anillo)["cv"] == pytest.approx(0.0)
    # Estrella de 3: f = [2, 1, 1], media 4/3, CV = 0,3536. El número está
    # calculado a mano, no copiado de la salida: con 5 nodos, f = [4,1,1,1,1]
    # y el CV sube a 0,75, que es lo que "núcleo y periferia" quiere decir.
    estrella = np.array([[0.0, 1.0, 1.0], [1.0, 0.0, 0.0], [1.0, 0.0, 0.0]])
    assert marginal_cv(estrella)["cv"] == pytest.approx(0.353553, abs=1e-5)
    grande = np.zeros((5, 5))
    grande[0, 1:] = grande[1:, 0] = 1.0
    assert marginal_cv(grande)["cv"] == pytest.approx(0.75, abs=1e-6)


# ── D.5 — el diagnóstico de exactitud ───────────────────────────────────────

def test_diadico_control_plantado():
    """0,25 es diádico; 0,1 no lo es. `DYADIC_K` viaja en la salida."""
    diadica = np.array([[0.0, 0.25], [0.25, 0.0]])
    no_diadica = np.array([[0.0, 0.1], [0.1, 0.0]])
    assert exactness_diagnostics(diadica)["dyadic"] is True
    assert exactness_diagnostics(no_diadica)["dyadic"] is False
    assert exactness_diagnostics(diadica)["dyadic_k"] == DYADIC_K


def test_el_diagnostico_no_sortea():
    """Sin `sigmas`, los dos que necesitan muestras valen `None` **con causa**."""
    r = exactness_diagnostics(_W_aleatoria())
    assert r["tie_fraction"] is None and r["fragile"] is None
    assert r["causa"] and "no sortea" in r["causa"]


def test_empates_contados_sobre_un_caso_plantado():
    """Con un nodo desconectado, su h es 0 exacto: un empate de cada tres."""
    W = np.array([[0.0, 1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 0.0]])
    sigma = np.array([1.0, 1.0, 1.0])
    r = exactness_diagnostics(W, [sigma])
    assert r["tie_fraction"] == pytest.approx(1 / 3)
    assert r["tie_fraction_epsilon"] >= r["tie_fraction"]
    assert r["fragile"] == 0.0


# ── C.3 — T_k ───────────────────────────────────────────────────────────────

def test_top_k_mass_control_plantado():
    """Con masas conocidas, T_2 es la suma de las dos más grandes."""
    masas = np.array([0.5, 0.3, 0.15, 0.05])
    r = top_k_mass(masas, k=2)
    assert r["T_k"] == pytest.approx(0.8)
    assert r["k"] == 2 and r["k_effective"] == 2
    # con menos órbitas que k, T_k es 1 y k_effective lo dice
    chico = top_k_mass(np.array([0.7, 0.3]), k=10)
    assert chico["T_k"] == pytest.approx(1.0) and chico["k_effective"] == 2
    assert "al revés que N_eff" in r["orientation"]


# ── las dos coercividades (la D4 de septiembre) ─────────────────────────────

def test_el_corte_espectral_encuentra_dos_bloques_plantados():
    """Dos bloques unidos por una sola arista: el corte los separa."""
    W = np.zeros((8, 8))
    for i in range(4):
        for j in range(i + 1, 4):
            W[i, j] = W[j, i] = 1.0
            W[i + 4, j + 4] = W[j + 4, i + 4] = 1.0
    W[3, 4] = W[4, 3] = 0.05
    nodos = [f"n{i}" for i in range(8)]
    r = spectral_cut_coercivity(W, nodos)
    assert r["causa"] is None
    assert sorted(len(v) for v in r["groups"].values()) == [4, 4]
    assert set(r["groups"]["S1"]) in ({"n0", "n1", "n2", "n3"},
                                      {"n4", "n5", "n6", "n7"})
    assert r["ncut"] < 0.1  # el corte es barato: están separados


def test_el_corte_espectral_dice_su_causa_cuando_no_se_puede():
    """Con N < 4 no hay corte, y eso no es un 0."""
    r = spectral_cut_coercivity(np.ones((3, 3)) - np.eye(3), ["a", "b", "c"])
    assert r["ncut"] is None and "al menos 4 nodos" in r["causa"]


def test_las_dos_coercividades_declaran_de_donde_sale_su_particion():
    """Son dos caminos distintos para la misma palabra: el nombre no alcanza."""
    W = _W_aleatoria(n=8, seed=3)
    nodos = [f"n{i}" for i in range(8)]
    claves = orbit_node_weights(basin_orbits(W, n_runs=200, seed=0))
    por_clusters = copresence_cluster_coercivity(claves, nodos, W)
    por_corte = spectral_cut_coercivity(W, nodos)
    assert "depende de la sonda" in por_clusters["partition_from"]
    assert "W sola" in por_corte["partition_from"]
    assert por_clusters["n_clusters"] == DEFAULT_N_CLUSTERS
    assert por_clusters["n_clusters_source"] == "sin criterio declarado"


def test_la_coercividad_negativa_queda_declarada():
    """Con intra negativo la fórmula da un número negativo, y el módulo no lo nombraba."""
    W = np.array([
        [0.0, -1.0, 1.0, 1.0],
        [-1.0, 0.0, 1.0, 1.0],
        [1.0, 1.0, 0.0, 1.0],
        [1.0, 1.0, 1.0, 0.0],
    ])
    nodos = ["a", "b", "c", "d"]
    clusters_claves = {frozenset({0, 1}): 1.0, frozenset({2, 3}): 1.0}
    r = copresence_cluster_coercivity(clusters_claves, nodos, W, n_clusters=2)
    negativos = [c for c, v in r["intra"].items() if v < 0]
    if negativos:
        assert r["frontiers_with_negative_intra"]
    assert "frontiers_with_negative_intra" in r


# ── C.5 — las oposiciones ───────────────────────────────────────────────────

def test_las_oposiciones_declaran_umbral_y_nodos_constantes():
    """El −0,90 es un ejemplo de CRITERIOS, no un calibrado, y viaja dicho."""
    claves = {frozenset({0}): 3.0, frozenset({1}): 2.0}
    r = perfect_oppositions(claves, ["a", "b", "c"])
    assert r["threshold"] == OPPOSITION_THRESHOLD
    assert "sin calibrar" in r["threshold_source"]
    # el nodo 2 nunca aparece: su presencia es constante y se registra
    assert "c" in r["constant_presence_nodes"]
    assert 2 in constant_presence_nodes(claves, 3)


# ── nada de esto regula ─────────────────────────────────────────────────────

def _recorrer(bloque, ruta=""):
    """Todas las claves `usado_para_regular` del árbol, con su ruta."""
    salida = []
    if isinstance(bloque, dict):
        for k, v in bloque.items():
            if k == "usado_para_regular":
                salida.append((ruta, v))
            else:
                salida.extend(_recorrer(v, f"{ruta}.{k}" if ruta else k))
    return salida


def test_el_panel_lleva_las_metricas_y_ninguna_regula():
    """El bloque entra al panel, y **cada** cantidad declara que no regula."""
    from corpus_service import CorpusService
    from monitor_service import MonitorService

    textos = [
        "gun control reduces violence and saves lives",
        "the second amendment protects the right to bear arms",
        "background checks prevent criminals from buying weapons",
        "violence drops when access to weapons is limited",
        "armed citizens deter crime and protect families",
        "weapons training reduces accidents at home",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        corpus = CorpusService(storage_path=f"{tmp}/c.json", min_texts=5, top_k=10)
        corpus.ingest(textos)
        monitor = MonitorService(corpus, storage_path=f"{tmp}/m.jsonl")
        panel = monitor.evaluate(textos[0])

        fm = panel["field_metrics"]
        assert fm["causa"] is None
        assert set(fm["w_only"]) == {
            "frustration_index", "negative_weight_fraction", "spectrum",
            "marginal_cv", "exactness",
        }
        marcas = _recorrer(fm)
        assert marcas, "el bloque no declara usado_para_regular en ningún lado"
        assert all(valor is False for _, valor in marcas), [
            ruta for ruta, valor in marcas if valor is not False
        ]

        # los relojes no están en el panel: están en la línea de la trayectoria
        assert "seconds" not in fm
        linea = json.loads(Path(f"{tmp}/m.jsonl").read_text().splitlines()[-1])
        assert "field_metrics_seconds" in linea
        assert linea["field_metrics_seconds"]["total"] > 0
        assert "field_metrics" in linea["panel"]


# ── unidad 2 — las dos medidas, SALAMANCA y Néel, trace_ip ──────────────────

def test_la_medida_sobre_todo_el_espacio_no_es_la_banda():
    """Son dos medidas distintas, y se nota en lo que sortean.

    `sample_s0` sortea entre 30% y 70% de nodos activos; `sample_s0_full_space`
    sortea cada nodo con p=½, así que la fracción activa se concentra en ½ y
    **se sale de la banda** una buena parte de las veces. Eso es exactamente
    la diferencia entre "la banda" y "todo el espacio".
    """
    from landscape_engine import sample_s0, sample_s0_full_space

    rng = np.random.default_rng(0)
    N = 40
    banda = [sample_s0(rng, N, None) for _ in range(200)]
    assert all(0.3 <= (s > 0).mean() <= 0.7 + 1e-9 for s in banda)

    rng2 = np.random.default_rng(0)
    todo = [sample_s0_full_space(rng2, N) for _ in range(200)]
    fuera = [s for s in todo if not (0.3 <= (s > 0).mean() <= 0.7)]
    assert fuera, "ninguna muestra salió de la banda: no serían dos medidas"
    assert all(set(np.unique(s)) <= {-1.0, 1.0} for s in todo)


def test_las_dos_medidas_se_miden_y_la_operativa_no_cambia():
    """El panel lleva la otra medida al lado, y dice cuál es la operativa."""
    from corpus_service import CorpusService
    from monitor_service import MonitorService

    textos = [
        "gun control reduces violence and saves lives",
        "the second amendment protects the right to bear arms",
        "background checks prevent criminals from buying weapons",
        "violence drops when access to weapons is limited",
        "armed citizens deter crime and protect families",
        "weapons training reduces accidents at home",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        corpus = CorpusService(storage_path=f"{tmp}/c.json", min_texts=5, top_k=10)
        corpus.ingest(textos)
        monitor = MonitorService(corpus, storage_path=f"{tmp}/m.jsonl")
        panel = monitor.evaluate(textos[0])

    segunda = panel["second_measure"]
    assert segunda["measure_operativa"] == "uniform"   # la banda, como desde el 28 oct
    assert segunda["measure"] == "full_space"          # la otra, medida al lado
    assert segunda["N_eff"] > 0
    assert segunda["usado_para_regular"] is False


def test_el_switch_acepta_la_medida_nueva():
    """`full_space` es un valor válido del switch, en los tres lugares."""
    from ckm_landscape_config import SAMPLING_MODES

    assert "full_space" in SAMPLING_MODES
    from corpus_service import CorpusService
    from monitor_service import MonitorService

    textos = [
        "gun control reduces violence and saves lives",
        "the second amendment protects the right to bear arms",
        "background checks prevent criminals from buying weapons",
        "violence drops when access to weapons is limited",
        "armed citizens deter crime and protect families",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        corpus = CorpusService(storage_path=f"{tmp}/c.json", min_texts=5, top_k=10)
        corpus.ingest(textos)
        monitor = MonitorService(corpus, storage_path=f"{tmp}/m.jsonl",
                                 sampling_mode="full_space")
        panel = monitor.evaluate(textos[0])
    # con el switch movido, la que se mide al lado es la banda
    assert panel["second_measure"]["measure"] == "uniform"
    assert panel["second_measure"]["measure_operativa"] == "full_space"


def test_salamanca_encuentra_una_particion_plantada():
    """Dos bloques unidos por una arista débil: el corte observado gana al nulo."""
    from spectral_structure import salamanca, shuffled_weight_null

    W = np.zeros((10, 10))
    for i in range(5):
        for j in range(i + 1, 5):
            W[i, j] = W[j, i] = 1.0
            W[i + 5, j + 5] = W[j + 5, i + 5] = 1.0
    W[4, 5] = W[5, 4] = 0.02
    r = salamanca(W, [shuffled_weight_null(W, s) for s in range(50)])
    assert r["causa"] is None
    assert r["n_T0"] == r["n_T1"] == 5
    assert r["p"] is not None and r["p"] < 0.05 and r["existe"] is True
    assert r["alpha_source"] == "convención, sin calibrar"


def test_salamanca_sin_nulos_no_dice_que_no():
    """Sin nulos no hay `p`, y la ausencia va con causa — no es un 'no existe'."""
    from spectral_structure import salamanca

    W = np.ones((6, 6)) - np.eye(6)
    r = salamanca(W)
    assert r["p"] is None and r["existe"] is None
    assert "no es un 'no'" in r["causa"]


def test_el_nulo_de_pesos_no_es_el_nulo_del_driver():
    """`shuffled_weight_null` conserva los pesos y cambia con quién van."""
    from spectral_structure import shuffled_weight_null

    W = np.array([[0.0, 1.0, 2.0, 3.0],
                  [1.0, 0.0, 4.0, 5.0],
                  [2.0, 4.0, 0.0, 6.0],
                  [3.0, 5.0, 6.0, 0.0]])
    nulo = shuffled_weight_null(W, seed=3)
    iu = np.triu_indices(4, 1)
    assert sorted(nulo[iu]) == sorted(W[iu])     # mismo multiconjunto
    assert np.allclose(nulo, nulo.T)             # sigue simétrica
    assert float(np.diag(nulo).sum()) == 0.0


def test_neel_declara_que_no_tiene_control_positivo():
    """El barrido describe la curva y **no confirma** nada: lo dice en la salida."""
    from spectral_structure import neel_sweep

    W = np.zeros((8, 8))
    for i in range(4):
        for j in range(i + 1, 4):
            W[i, j] = W[j, i] = 1.0
            W[i + 4, j + 4] = W[j + 4, i + 4] = 1.0
    W[3, 4] = W[4, 3] = 0.05
    r = neel_sweep(W, n_betas=3, n_samples=20, n_warmup=50)
    assert r["control_positivo"] == "pendiente"
    assert r["drop_threshold_source"] == "viene del driver, sin calibrar"
    assert len(r["curve"]) == 3
    assert r["n_crossing_pairs"] == 16
    assert r["usado_para_regular"] is False


def test_un_solo_fiedler():
    """El corte de `cluster_frontier_density` es el de `spectral_structure`."""
    from spectral_structure import spectral_partition

    W = _W_aleatoria(n=9, seed=4)
    nodos = [f"n{i}" for i in range(9)]
    g, corte, causa = spectral_partition(W)
    por_corte = spectral_cut_coercivity(W, nodos)
    assert causa is None
    assert por_corte["ncut"] == pytest.approx(corte)


# ── trace_ip ────────────────────────────────────────────────────────────────

def test_trace_ip_mide_las_cuatro_y_no_elige():
    """Las cuatro candidatas se reportan, y ninguna queda elegida."""
    from trace_ip import CANDIDATES, trace_ip

    series = {
        "D_ckm": [0.0, 0.1, 0.0, 0.9, 1.0, 0.95],
        "N_eff": [10.0, 9.8, 10.1, 2.0, 2.1, 1.9],
        "zone": ["stable", "stable", "deep", "deep", "stable", "stable"],
        "temp_signal": ["NOMINAL"] * 6,
    }
    r = trace_ip(series)
    assert r["elegida"] is None
    assert set(r["candidates"]) == {n for n, _, _ in CANDIDATES}
    # el corte numérico cae donde la serie se parte de verdad
    assert r["candidates"]["N_eff"]["index"] == 3
    assert r["candidates"]["D_ckm"]["index"] == 3
    # en las de texto el cambio está escrito, no estimado
    assert r["candidates"]["zone"]["n_changes"] == 2
    assert r["candidates"]["temp_signal"]["n_changes"] == 0


def test_trace_ip_no_inventa_un_corte_donde_la_serie_no_se_mueve():
    """Serie constante → `index` es `None` con causa, no el primer empate."""
    from trace_ip import numeric_change_point

    r = numeric_change_point([3.0] * 6)
    assert r["index"] is None and r["jump"] == 0.0
    assert "no se mueve" in r["causa"]
    corto = numeric_change_point([1.0, 2.0])
    assert corto["index"] is None and "menos de" in corto["causa"]


def test_trace_ip_entra_al_panel_y_no_regula():
    """Monitor acumula la serie y la mide; el costo va al lado de los otros."""
    from corpus_service import CorpusService
    from monitor_service import MonitorService

    textos = [
        "gun control reduces violence and saves lives",
        "the second amendment protects the right to bear arms",
        "background checks prevent criminals from buying weapons",
        "violence drops when access to weapons is limited",
        "armed citizens deter crime and protect families",
        "weapons training reduces accidents at home",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        corpus = CorpusService(storage_path=f"{tmp}/c.json", min_texts=5, top_k=10)
        corpus.ingest(textos)
        monitor = MonitorService(corpus, storage_path=f"{tmp}/m.jsonl")
        for texto in textos[:4]:
            panel = monitor.evaluate(texto)
        linea = json.loads(Path(f"{tmp}/m.jsonl").read_text().splitlines()[-1])

    ip = panel["trace_ip"]
    assert ip["elegida"] is None
    assert ip["usado_para_regular"] is False
    assert ip["candidates"]["D_ckm"]["n"] == 4
    assert "trace_ip" in linea["field_metrics_seconds"]


def test_d_sigma_se_mide_una_de_cada_cinco_y_lo_declara():
    """`basin_distance` cuesta, así que no va en todas — y las otras lo dicen.

    `TASK_metrics_integration_v1` punto 3 lo previó: *"declará cada cuántas
    evaluaciones se calcula, si su costo lo pide"*. **Su costo lo pidió**,
    medido en el vivo del 17 nov 2026: 66,9 ms de mediana y 235 ms de pico, el
    95% del bloque de métricas y la mitad de la evaluación entera. La medición
    previa, sobre una W de prueba, había dado 0,17 ms: ahí σ caía pegado a la
    frontera y la búsqueda cortaba en el primer flip.

    Lo que este test observa: que se mida una de cada `BASIN_DISTANCE_CADA`,
    y que en las otras **haya una causa escrita** en vez de un hueco.
    """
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
        monitor = MonitorService(corpus, storage_path=f"{tmp}/m.jsonl")
        cada = MonitorService.BASIN_DISTANCE_CADA
        medidas, declaradas = [], []
        for i in range(1, cada * 2 + 1):
            panel = monitor.evaluate(textos[i % len(textos)])
            d = panel["field_metrics"]["basin_structure"]["basin_distance"]
            assert d is not None, "ni medida ni declarada: eso es un hueco"
            if "d" in d:
                medidas.append(i)
                assert d["cada"] == cada and d["N"] > 0
            else:
                declaradas.append(i)
                assert "no se mide en esta evaluación" in d["causa"]
            assert d["usado_para_regular"] is False

    assert medidas == [cada, cada * 2], medidas
    assert len(declaradas) == cada * 2 - 2
