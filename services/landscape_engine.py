"""
landscape_engine.py — rutinas de paisaje compartidas por COCO y MonitorService

Cierra la duplicación que REG_monitor_service_unificar_rutinas_v1 dejó
declarada como pendiente: la opción C copió el código de `coco.py` dentro de
`monitor_service.py` y quedaron dos implementaciones sincronizadas a mano.
Acá viven una sola vez, como funciones puras; los dos servicios delegan.

Alcance: `coco.py` y `monitor_service.py` únicamente. `fabrication_service.py`
tiene una tercera copia y queda afuera — se reescribe de cero.

**La W_eff es UNA SOLA desde el 19 oct 2026** (decisión de delamor tras el
CP1b: *"dividir por el máximo re-escala, y lo único que cancela es la
acumulación"*). Los dos instrumentos combinan igual:

    COCO:            W_eff = W + Δ_r        (`coco.py:374`)
    MonitorService:  W_eff = W + Δ_r        (`_combine_W_Delta`)

Con la misma W y los mismos rechazos, las dos dan el mismo campo.

*Corregido el 7 nov 2026 (texto 28). Este bloque decía **"Lo que NO se
unifica: la W sobre la que cuenta cada instrumento"**, con Monitor en
`W + (Δ_r / max Δ_r) · mean(W>0)`, y agregaba que **"esa divergencia es lo que
distingue a los dos instrumentos — COCO ve dirección y magnitud de Δ_r,
Monitor sólo dirección"**. Era cierto hasta el 19 oct y quedó **tres semanas**
diciendo lo contrario de lo que el código hace, en el header del módulo del
que los dos servicios dependen. **Medido**: con W = [[0, ½], [½, 0]] y
Δ_r = [[0, 3], [3, 0]], `_combine_W_Delta` da 3,5 fuera de la diagonal — la
forma vieja daría 1,0. El docstring de `monitor_service._combine_W_Delta` sí
estaba al día y explicaba el cambio entero; el que no se movió fue éste.*

**Lo que sí sigue sin unificarse es el baseline**, no la W_eff: COCO fija su
A0 sobre `self.W` sola y no lo re-fija; Monitor lo fija sobre W + Δ_r y lo
resetea cuando W cambia (`monitor_service._D_ckm`).

N sale de `W_eff.shape[0]` en cada llamada: en COCO es fijo al construir, en
Monitor se reconstruye con el corpus.

**La regla de empate vive acá, una sola vez** (P19 A, 6 nov 2026):
`epsilon_empate`, `REGLA_DE_EMPATE` y `EPSILON_EMPATE_FORMA`. Quien la aplique
—`relax_orbit` acá, la Config para declararla, los scripts que emulan el paso—
importa esa definición. Dos constantes en dos módulos que tienen que coincidir
es cómo divergió un nombre antes.

**Un solo sorteo, y ahora también para la estructura** (17 nov 2026,
`TASK_metrics_integration_v1`): `basin_orbits` es el recorrido que
`basin_counts` ya hacía, pero conserva **qué** órbita es cada conteo. N_eff,
Simpson, las masas y la cadena de co-presencia salen de la misma secuencia de
`sigma_0`, sin una relajación de más.

Ver docs/tasks/TASK_landscape_engine_v1.md.
"""

from __future__ import annotations

from typing import Optional

from math import comb, log

import numpy as np

BETA_RHO_STAR = 0.5   # ρ* — identidad algebraica relax(-σ) = -relax(σ)


# ── la regla de empate y su ε (P19 A, 6 nov 2026) ───────────────────────────
#
# Una sola definición, acá. Quien aplique la regla de empate importa esto; no
# hay una segunda constante en otro módulo que tenga que coincidir.

U_FLOAT64 = float(np.finfo(np.float64).eps) / 2.0   # u = 2^-53

REGLA_DE_EMPATE = "|h_i| <= epsilon_empate(W) conserva sigma_i"

EPSILON_EMPATE_FORMA = "2 * N * u * max_i sum_j |W_ij|, con u = 2^-53"


def epsilon_empate(W: np.ndarray) -> float:
    """
    ε de la regla de empate: `2 · N · u · max_i Σ_j |W_ij|`, con u = 2^-53.

    **Por qué hay un ε** (P19, decidida por delamor el 30 oct 2026 —A y B—, con
    la forma de A decidida por Opus el 5 nov). La regla escrita dice que
    `h_i = 0` conserva `σ_i`. El paso se evalúa sobre `h = W @ s` en float64, y
    ahí el 0 exacto casi nunca sale 0: sale ±1e-17 y el nodo se **voltea** en
    lugar de conservarse. Medido sobre las 16 W de la serie 2 (texto 20, punto
    1, y texto 25, punto 1): **entre el 5,1 % y el 21,5 %** de los 2^N estados
    caían en un sucesor distinto del que la regla escrita describe — 53.138 a
    225.510 de los 1.048.576, W por W.

    **El 13 % a 22 % que decía acá hasta el 9 nov 2026 era el rango de las
    primeras tres filas de la tabla, no el de las catorce** (texto 28). Los dos
    números citados existen —21,5 % es el máximo real y 13,4 % es la tercera
    fila—, pero **once de las catorce W están por debajo del 13,4 %**, hasta el
    5,1 %. El rango se lee hoy del propio resultado del script
    (`control_del_paso.estados_con_sucesor_distinto_del_exacto_sin_epsilon`) y
    del freeze de antes del fix, que da lo mismo:
    `process/paso_de_float64_hasta_05nov2026/margen_exacto_14W_resultado.json`.

    **Qué es ε.** La cota clásica del error de un producto escalar de N
    términos en punto flotante (`γ_N = N·u/(1 − N·u)`, redondeada hacia arriba
    con el factor 2 porque N·u ≪ 1 para todo N de este proyecto), multiplicada
    por la fila de mayor suma absoluta, que es la que acota |Σ_j W_ij σ_j| con
    σ ∈ {−1,+1}^N. Depende sólo de **N y de los pesos de W**: no es un número
    elegido mirando un resultado, y no hay nada que calibrar.

    **Que quepa es medido, no supuesto.** `epsilon_del_empate_16W.py` mide, por
    enumeración de los 2^N estados de cada una de las 16 W, las dos puntas del
    hueco —`max |h_float − h_exacto|` y el `min |h_exacto| ≠ 0`— y el control
    de que con ε el paso del código coincide con el paso exacto en **todos** los
    estados. Lo medido el 6 nov 2026 está en
    `experiments/epsilon_del_empate_16W_resultado.json`.

    Una W cuyos pesos sean mucho más chicos que su propio error de redondeo no
    tendría hueco. Ese caso se mide, no se supone: si aparece, lo dice el
    script, y ahí la regla de empate no es representable en float64 para esa W.
    """
    Wf = np.asarray(W, dtype=np.float64)
    if Wf.ndim != 2 or Wf.shape[0] == 0:
        return 0.0
    return 2.0 * Wf.shape[0] * U_FLOAT64 * float(np.abs(Wf).sum(axis=1).max())


# ── Hopfield ────────────────────────────────────────────────────────────────

def relax_orbit(sigma: np.ndarray, W: np.ndarray, max_iter: int = 200) -> tuple:
    """
    Relajación de Hopfield síncrona, devolviendo la ÓRBITA alcanzada.

    Returns: (orbita, periodo, cola, estado_en_max_iter)
      orbita  — frozenset de los estados del conjunto invariante, SIN orden.
                Un punto fijo es la órbita de un elemento.
      periodo — |orbita|. 1 = punto fijo, 2 = órbita de dos elementos.
      cola    — pasos hasta entrar en la órbita.
      estado_en_max_iter — qué estado habría devuelto el loop de max_iter
                iteraciones. Es lo que retorna relax().

    Detección exacta, no heurística: el espacio de estados es finito
    ({-1,+1}^N) y el mapa es determinista, así que toda trayectoria entra en
    una órbita en tiempo finito (LaSalle, con V no creciente y espacio
    acotado). Se guarda cada estado visto con su paso; al repetirse uno, la
    órbita es el tramo entre las dos apariciones.

    La fase devuelta por el loop original depende de (max_iter - cola) mod
    periodo. Se reconstruye ese índice en vez de iterar hasta el final: mismo
    estado, sin recorrer el ciclo. Verificado bit a bit contra el loop previo,
    500/500 en tres corpus.

    **El empate, con ε declarado (P19 A, 6 nov 2026).** El paso es
    `|h_i| ≤ ε ⇒ conserva σ_i`, con `ε = epsilon_empate(W)` — ver su docstring
    por qué y de qué depende. Antes del 6 nov el paso comparaba `h` con 0 en
    float64, y ahí el empate exacto casi nunca ocurría: el nodo se volteaba.
    **Los números del repo anteriores al 6 nov 2026 son de ese paso**, y donde
    el paper los cita quedan fechados como "paso de float64".
    """
    visto : dict = {}
    seq   : list = []
    s = sigma
    eps = epsilon_empate(W)
    for t in range(max_iter):
        k    = s.tobytes()
        prev = visto.get(k)
        if prev is not None:
            per = t - prev
            idx = prev + ((max_iter - prev) % per)
            orbita = frozenset(a.tobytes() for a in seq[prev:])
            return orbita, per, prev, seq[idx]
        visto[k] = t
        seq.append(s)
        h = W @ s
        s = np.where(h > eps, 1., np.where(h < -eps, -1., s))
    # max_iter agotado sin cerrar órbita — no observado en ningún corpus del
    # proyecto (0 de 800 runs), se preserva como salida defensiva.
    return frozenset([s.tobytes()]), 0, -1, s


def fases_de_orbita(orbita: frozenset, N: int) -> list:
    """
    Los estados de una órbita, decodificados del frozenset que devuelve
    relax_orbit.

    relax_orbit guarda cada fase como `tobytes()` para poder usarlas de clave,
    y el frozenset **no tiene orden**: eso es deliberado, porque una órbita no
    tiene una fase primera. Esta función sólo las vuelve a arrays; el orden en
    que salgan no significa nada y nada debería depender de él.
    """
    return [np.frombuffer(b, dtype=np.float64).reshape(N) for b in orbita]


def pares_por_orbita(sigma_prompt: np.ndarray, fases: list) -> tuple:
    """
    Clasifica los pares de nodos declarados activos según TODA la órbita.

    La órbita es el objeto, no la fase que cae en max_iter. Para cada par
    (i, j) de nodos que sigma_prompt declaró activos, con R_f los pares
    expulsados en la fase f:

        aceptado   — en ninguna R_f
        expulsado  — en todas las R_f
        torsion    — en algunas y no en otras

    Returns: (aceptados, expulsados, torsion), tres sets de tuplas (i, j)
    con i < j.

    **Un par está expulsado en una fase si alguno de sus dos nodos quedó en
    −1 en esa fase.** Es la misma regla que MonitorService._rejected_pairs;
    acá se aplica por fase en vez de una sola vez.

    **No depende del orden de `fases`**: las tres clases salen de
    intersección y unión, que son conmutativas. Intercambiar A y B da lo
    mismo.

    **En un punto fijo la torsión es vacía**, porque hay una sola R_f y
    "en todas" y "en algunas" coinciden. Esa es la invariante de
    compatibilidad: con torsión vacía, `expulsados` es exactamente lo que
    devuelve _rejected_pairs hoy.

    La invariante vale **a igual W_eff**. No vale a lo largo de un recorrido:
    medido en el CP1, una vez que dos trayectorias acumulan Δ_r distintos el
    W_eff deja de ser el mismo y hasta los puntos fijos difieren
    (BANDEJA_code, REPORTE CP1, texto i=22 de caso09).

    La torsión **no se promedia**: es la marca del período 2, y promediar las
    dos fases la lleva a cero y la aplana.
    """
    declarados = np.where(sigma_prompt > 0)[0]
    pares = [(int(declarados[a]), int(declarados[b]))
             for a in range(len(declarados))
             for b in range(a + 1, len(declarados))]
    if not fases:
        raise ValueError("pares_por_orbita necesita al menos una fase")

    expulsados_por_fase = []
    for s in fases:
        caidos = set(np.where(s < 0)[0])
        expulsados_por_fase.append(
            {(i, j) for i, j in pares if i in caidos or j in caidos}
        )

    en_todas   = set.intersection(*expulsados_por_fase)
    en_alguna  = set.union(*expulsados_por_fase)
    return (set(pares) - en_alguna, en_todas, en_alguna - en_todas)


def relax(sigma: np.ndarray, W: np.ndarray, max_iter: int = 200) -> np.ndarray:
    """Estado tras max_iter pasos de relajación síncrona — ver relax_orbit."""
    return relax_orbit(sigma, W, max_iter)[3]


# ── Muestreo de sigma_0 ─────────────────────────────────────────────────────

def node_probs(W_eff: np.ndarray, weighted: bool) -> Optional[np.ndarray]:
    """
    Distribución sobre nodos para el muestreo de sigma_0.

    weighted=False → None (uniforme). weighted=True → fi / fi.sum(), con
    fi = |W_eff|.sum(axis=1): actividad marginal de cada nodo en el paisaje
    que se evalúa.

    Fallback a uniforme (None) sin error si fi.sum()==0, o si hay menos nodos
    con peso no nulo que el n_act máximo posible (0.7·N) — rng.choice sin
    reposición no puede muestrear más nodos que los de probabilidad > 0.
    """
    if not weighted:
        return None
    N  = W_eff.shape[0]
    fi = np.abs(W_eff).sum(axis=1)
    fi_sum = fi.sum()
    if fi_sum <= 0:
        return None
    n_act_max = max(1, int(round(0.7 * N)))
    if int(np.count_nonzero(fi)) < n_act_max:
        return None
    return fi / fi_sum


def beta_c_landscape(W_eff: np.ndarray) -> Optional[float]:
    """
    β_c del paisaje que se evalúa, para el calentamiento Boltzmann:

        β_c = 1 / (ρ* · N · μ_W)     con μ_W = mean(W_eff[W_eff > 0])

    NO es el mismo número que COCO.beta_c_corpus(): ese usa μ_W sobre el
    triángulo superior incluyendo ceros y sobre self.W. Medido en
    W_ckm_corpus_v2.json: beta_c_corpus()=13.83, éste=10.46. Son dos
    temperaturas distintas — beta_c_corpus() es la referencia de TEMP_SIGNAL,
    ésta es sólo la temperatura de muestreo.

    None si W_eff no tiene pesos positivos; el llamador cae a uniforme.
    """
    pos = W_eff[W_eff > 0]
    if pos.size == 0:
        return None
    mu_W = float(np.mean(pos))
    if mu_W <= 0:
        return None
    return 1.0 / (BETA_RHO_STAR * W_eff.shape[0] * mu_W)


def boltzmann_warmup(
    rng      : np.random.Generator,
    sigma    : np.ndarray,
    W_eff    : np.ndarray,
    beta     : float,
    n_warmup : int,
) -> np.ndarray:
    """
    Calentamiento estocástico asíncrono a temperatura 1/beta:

        p(σ_i = +1) = 1 / (1 + exp(-2·β·h_i))    con h_i = Σ_j W_ij σ_j

    Misma regla que la rama estocástica de relax() en hopfield.py, que no se
    importa: usa el estado global de numpy, lo que rompería el aislamiento de
    semilla del que dependen experiments/stochastic_attractor_eval.py y
    REG_stochastic_eval_v1/v2.

    n_warmup se cuenta en actualizaciones de UN nodo, con reposición: n_warmup
    = N equivale a un barrido en promedio, no a un barrido completo. No hay
    garantía de mezcla; n_warmup óptimo es pregunta abierta.
    """
    N = W_eff.shape[0]
    sigma = sigma.copy()
    for _ in range(n_warmup):
        i = int(rng.integers(N))
        h = float(W_eff[i] @ sigma)
        p = 1.0 / (1.0 + np.exp(-2.0 * beta * h))
        sigma[i] = 1.0 if rng.random() < p else -1.0
    return sigma


def sample_s0(rng: np.random.Generator, N: int, probs: Optional[np.ndarray]) -> np.ndarray:
    """
    Un sigma_0 ∈ {+1,-1}^N con 30–70% de nodos activos.

    Compartido por count_attractors() y mean_cS() para que ambos consuman el
    RNG en la misma secuencia con la misma semilla. probs=None → uniforme.
    """
    n_act = max(1, int(round(rng.uniform(0.3, 0.7) * N)))
    s0    = np.full(N, -1.)
    s0[rng.choice(N, n_act, replace=False, p=probs)] = 1.
    return s0


def sample_s0_full_space(rng: np.random.Generator, N: int) -> np.ndarray:
    """
    Un sigma_0 uniforme sobre **todo** `{+1,−1}^N`: cada nodo ±1 con p = ½.

    **Es la otra medida**, no otro modo de la misma. `sample_s0` sortea dentro
    de una **banda** —entre 30% y 70% de nodos activos—, que es una elección
    sobre qué masas se miden; ésta no elige nada y da el **volumen
    geométrico** de cada cuenca.

    delamor, 16 nov 2026: *"el criterio es el mismo que plug-in vs Simpson:
    VAN los dos"*. Son dos elecciones en serie — primero la medida (qué masas),
    después el estimador (plug-in o Simpson sobre esas masas)— y las dos se
    miden. **La operativa sigue siendo la banda con el plug-in**, como desde el
    28 oct 2026; esta función entra como **medición que reporta**.

    Consume **una** llamada al RNG, contra las dos de `sample_s0`
    (`uniform` + `choice`): las dos secuencias no son comparables muestra a
    muestra, y por eso la segunda medida se sortea aparte y no "la misma con
    otra regla".

    Escrita el 17 nov 2026, `TASK_metrics_integration_v1`, unidad 2.
    """
    return np.where(rng.random(N) < 0.5, 1.0, -1.0)


def _setup(W_eff, seed, weighted, boltzmann, n_warmup):
    """rng, beta y probs del modo activo. boltzmann tiene precedencia."""
    rng   = np.random.default_rng(seed)
    beta  = beta_c_landscape(W_eff) if boltzmann else None
    probs = None if boltzmann else node_probs(W_eff, weighted)
    n_w   = n_warmup if n_warmup is not None else W_eff.shape[0]
    return rng, beta, probs, n_w


def _muestra(rng, W_eff, probs, beta, n_w, full_space=False) -> np.ndarray:
    if full_space:
        s0 = sample_s0_full_space(rng, W_eff.shape[0])
        if beta is not None:
            s0 = boltzmann_warmup(rng, s0, W_eff, beta, n_w)
        return s0
    s0 = sample_s0(rng, W_eff.shape[0], probs)
    if beta is not None:
        s0 = boltzmann_warmup(rng, s0, W_eff, beta, n_w)
    return s0


# ── Cantidades del paisaje ──────────────────────────────────────────────────

def count_attractors(
    W_eff    : np.ndarray,
    *,
    n_runs   : int,
    seed     : int,
    weighted : bool = False,
    boltzmann: bool = False,
    n_warmup : Optional[int] = None,
) -> float:
    """
    Número efectivo de órbitas sobre W_eff — n_eff(basin_masses(...)).

    Desde el 5 de octubre de 2026 devuelve masa de cuenca, no conteo: es la
    cantidad que entra a `d_ckm` como A_actual y A0. Sólo se llama distinto:
    el nombre se conserva por regresión, como el de `d_ckm`. El conteo de
    estados terminales distintos queda en `deprecated_count_attractors`.

    Dos diferencias con el conteo: agrupa por ÓRBITA (relax_orbit) y no por
    estado terminal — una órbita de período 2 es una entrada y no dos —, y
    pesa cada órbita por su masa. k órbitas de igual masa → k. El muestreo
    es el mismo: misma seed → mismas sigma_0.

    Los tres modos de muestreo de sigma_0 (uniforme, weighted, boltzmann)
    están documentados en `deprecated_count_attractors`.
    """
    return n_eff(basin_masses(
        W_eff, n_runs=n_runs, seed=seed,
        weighted=weighted, boltzmann=boltzmann, n_warmup=n_warmup,
    ))


def deprecated_count_attractors(
    W_eff    : np.ndarray,
    *,
    n_runs   : int,
    seed     : int,
    weighted : bool = False,
    boltzmann: bool = False,
    n_warmup : Optional[int] = None,
) -> float:
    """
    Atractores distintos alcanzados en n_runs reinicios sobre W_eff.

    No satura: el conteo crece ~linealmente con n_runs en corpus chicos
    (verificado hasta n_runs=200) — es una cota inferior sesgada por n_runs,
    no un valor convergente.

    Tres modos de muestreo de sigma_0, mutuamente excluyentes:
      - uniforme (default) — P(nodo) = 1/N.
      - ponderado (weighted=True) — P(nodo) ∝ |W_eff|.sum(axis=1).
      - Boltzmann (boltzmann=True) — sigma_0 uniforme + calentamiento a β_c
        del paisaje. Los otros dos son estáticos; éste usa el campo local.

    boltzmann=True tiene precedencia sobre weighted. Los dos sesgos —n_runs y
    uniformidad sobre nodos— son independientes: ningún modo corrige el
    primero.
    """
    rng, beta, probs, n_w = _setup(W_eff, seed, weighted, boltzmann, n_warmup)
    attractors = set()
    for _ in range(n_runs):
        s0 = _muestra(rng, W_eff, probs, beta, n_w)
        attractors.add(tuple(relax(s0, W_eff).tolist()))
    return float(len(attractors))


def mean_cS(
    W_eff    : np.ndarray,
    *,
    n_runs   : int,
    seed     : int,
    weighted : bool = False,
    boltzmann: bool = False,
    n_warmup : Optional[int] = None,
) -> float:
    """
    Media de c(S) sobre las mismas muestras que count_attractors(): mismo
    seed, mismo n_runs, misma secuencia de sigma_0. Para que ambas cantidades
    describan las mismas muestras hay que pasarles los mismos valores.

    c(S) = mean(W_eff_ij · sigma_i · sigma_j) sobre pares i<j, sobre W_eff
    (= W + Δ), no sobre W sola.
    """
    rng, beta, probs, n_w = _setup(W_eff, seed, weighted, boltzmann, n_warmup)
    ii, jj = np.triu_indices(W_eff.shape[0], k=1)
    cs_values = []
    for _ in range(n_runs):
        s0    = _muestra(rng, W_eff, probs, beta, n_w)
        sigma = relax(s0, W_eff)
        cs_values.append(float(np.mean(W_eff[ii, jj] * sigma[ii] * sigma[jj])))
    return float(np.mean(cs_values))


# ── Masa de cuenca ──────────────────────────────────────────────────────────

def basin_counts(
    W_eff     : np.ndarray,
    *,
    n_runs    : int,
    seed      : int,
    weighted  : bool = False,
    boltzmann : bool = False,
    n_warmup  : Optional[int] = None,
    full_space: bool = False,
) -> tuple:
    """
    Los **conteos enteros** por órbita y el `n` del muestreo (texto 24, punto 2a).

    Devuelve `(cuentas, n)`: `cuentas` son los `c_i` ordenados de mayor a menor,
    enteros, y `n = Σ c_i`, que es `n_runs` cuando todas las muestras cayeron en
    alguna órbita (siempre: `relax_orbit` devuelve una).

    **Por qué los conteos y no sólo las masas.** El estimador insesgado de
    Simpson necesita `c_i(c_i − 1)`, y eso **no se puede reconstruir desde las
    masas** sin volver a multiplicar por `n` y redondear: una masa es un
    `float` y el estimador exige los enteros. Hasta hoy el único que los tenía
    era `basin_masses`, que los normalizaba y los tiraba —el 14.1
    (`experiments/simpson_en_las_curvas.py`) tuvo que **recomputarlos** por eso
    y lo dejó escrito en su docstring—.

    Mismo muestreo que `count_attractors` y `basin_masses`: misma seed, misma
    secuencia de sigma_0, agrupando por ÓRBITA (`relax_orbit`) y no por estado
    terminal.
    """
    cuenta = basin_orbits(W_eff, n_runs=n_runs, seed=seed, weighted=weighted,
                          boltzmann=boltzmann, n_warmup=n_warmup,
                          full_space=full_space)
    cuentas = np.array(sorted(cuenta.values(), reverse=True), dtype=np.int64)
    return cuentas, int(cuentas.sum())


def basin_orbits(
    W_eff     : np.ndarray,
    *,
    n_runs    : int,
    seed      : int,
    weighted  : bool = False,
    boltzmann : bool = False,
    n_warmup  : Optional[int] = None,
    full_space: bool = False,
) -> dict:
    """
    El mapa **órbita → conteo** del mismo sorteo que `basin_counts`.

    `basin_counts` devuelve los conteos **ordenados de mayor a menor**: ahí se
    pierde qué órbita es cada uno. Todo lo que mira la **estructura** de los
    atractores —co-presencia, clusters, presencia de nodo, coercividad— necesita
    esa identidad, y hasta hoy la recuperaba volviendo a sortear
    (`experiments/driver_neel_salamanca.py`, `periodos`), con su propia seed.

    Esta función **es** el recorrido que `basin_counts` ya hacía: misma seed,
    misma secuencia de `sigma_0`, mismo agrupamiento por órbita
    (`relax_orbit`). `basin_counts` pasó a derivarse de ella, así que **un solo
    sorteo** alimenta N_eff, Simpson, las masas y la estructura — que es la
    dirección de delamor del texto 13 (27 oct 2026), "un solo muestreo para los
    tres", aplicada también a lo que entró el 17 nov 2026.

    La clave es la órbita tal como la devuelve `relax_orbit`: un `frozenset` de
    **estados completos** en bytes. Quién la traduce a nodos activos es
    `analytics.orbit_node_weights`.

    Escrita el 17 nov 2026 (`TASK_metrics_integration_v1`, unidad 1).
    """
    rng, beta, probs, n_w = _setup(W_eff, seed, weighted, boltzmann, n_warmup)
    cuenta: dict = {}
    for _ in range(n_runs):
        s0 = _muestra(rng, W_eff, probs, beta, n_w, full_space)
        orbita = relax_orbit(s0, W_eff)[0]
        cuenta[orbita] = cuenta.get(orbita, 0) + 1
    return cuenta


def basin_masses(
    W_eff    : np.ndarray,
    *,
    n_runs   : int,
    seed     : int,
    weighted : bool = False,
    boltzmann: bool = False,
    n_warmup : Optional[int] = None,
) -> np.ndarray:
    """
    Masa de cuenca por ÓRBITA: fracción de las n_runs muestras de sigma_0 que
    cae en cada órbita (relax_orbit), ordenada de mayor a menor. Suma 1.

    Mismo muestreo que `count_attractors` (misma seed → mismas sigma_0). **Las
    dos agrupan por ÓRBITA** —una órbita de período 2 es una sola entrada
    aunque se alcance por sus dos fases—: `count_attractors` **no cuenta
    estados terminales desde el 5 oct 2026**, devuelve `n_eff(basin_masses())`
    y es esta misma función la que lo muestrea. El conteo de estados
    terminales distintos quedó en `deprecated_count_attractors`.

    Sobre la convergencia: **el conteo sí converge** —en un espacio finito
    llega al número de atractores—, pero recién cuando se tocó la cuenca más
    chica, y **no hay cota sobre W que diga cuándo**. El error de las masas lo
    fijan las cuencas grandes, y las raras entran sólo como m².
    REG_orbitas_conjuntos_invariantes_v1.

    *Corregido el 7 nov 2026 (texto 28), dos cosas en este párrafo:*
      - *decía que `count_attractors` **cuenta estados terminales**, que es lo
        que hacía hasta el 5 oct. Su propio docstring, dos funciones más
        arriba, lo dice bien desde entonces;*
      - *decía que **"los conteos no convergen con n_runs"**. Es la frase que
        el paper **reformuló en la v41** (review de GPT, P0, 5 nov): era falsa
        como estaba escrita, y lo que vale es la **velocidad**. Está así en el
        abstract, §1, §2, §4.3.1, §8.4 y la tabla de §9.1.*

    Desde el texto 24 (punto 2a) el muestreo lo hace `basin_counts` y acá sólo
    se normaliza: **un solo lugar cuenta**, y así las masas y los conteos no
    pueden divergir.

    *17 nov 2026:* ese lugar es ahora `basin_orbits`, que conserva **qué**
    órbita es cada conteo; `basin_counts` ordena y descarta la identidad, como
    siempre. Los números no cambian: es el mismo recorrido con el mismo RNG.
    """
    cuentas, n = basin_counts(W_eff, n_runs=n_runs, seed=seed,
                              weighted=weighted, boltzmann=boltzmann,
                              n_warmup=n_warmup)
    return cuentas.astype(float) / n


def n_eff(masas: np.ndarray) -> float:
    """
    Número efectivo de órbitas — inverso de Simpson, 1 / Σ m².

    Se comporta como un conteo (k órbitas de igual masa → k) pero converge
    como una masa: Σ m² lo dominan las cuencas grandes, que aparecen primero.
    Función canónica de PROPUESTA v5; equivale a exp(H₂) de Rényi.
    """
    return float(1.0 / np.square(masas).sum())


#: Las dos medidas de σ₀ bajo las que el piso del colapso tiene forma cerrada.
#: `"code"` es la banda de `sample_s0` (30–70% de nodos activos), que es la
#: operativa desde siempre; `"hypercube"` es la uniforme sobre todo
#: `{+1,−1}^N`, que es lo que sortea `sample_s0_full_space`.
COLLAPSE_FLOOR_MEASURES = ("code", "hypercube")


def collapse_floor(N: int, measure: str = "code") -> float:
    """
    **F(N, μ)** — el `N_eff` del extremo de colapso. El piso: más abajo no hay.

    En la W de `calibrate.extremo_colapso` —todos los acoplamientos iguales y
    positivos— el campo local depende de σ sólo a través de `S = Σ_j σ_j`: si
    `S ≠ 0` el primer paso lleva a todos +1 o todos −1, y si `S = 0` —que con
    N par ocurre— la órbita es de período 2. Quedan **al menos dos órbitas con
    masa**, así que `F(N, μ) ≥ 2` y `N_eff → 1` **no es alcanzable**.

    Por qué importa acá y no sólo como nota: `D_ckm = 1 − ln N_eff / ln N_eff₀`
    no puede pasar de `1 − ln F / ln N_eff₀`. Ese número es **el techo de
    `D_ckm` para esa W**, y si cae por debajo del umbral, COCO no puede
    disparar aunque el campo se degrade todo lo que puede. En el vivo del 17
    nov 2026 pasó: `N_eff₀ ≈ 2` contra `F(20) = 2,612`, techo **negativo** en
    las 106 evaluaciones (`registers/REG_iap_serie2_caso2_v1.md`).

    **De qué depende:** de `N`, de su paridad (N impar → 2 exacto, porque S
    nunca es 0), y de **la medida con la que se sortea σ₀**. **De qué no:** de
    la escala de los acoplamientos ni de la W de la que se partió.

    Medido: `F(20) = 2,612244` bajo la medida del código y `2,947019` bajo el
    hipercubo —11,4% de diferencia—; `F(21) = 2` exacto bajo las dos.

    *17 nov 2026: la forma cerrada vivía sólo en
    `experiments/piso_del_colapso.py`, que es un driver, mientras `coco.py`,
    `calibrate.py` y este módulo la nombraban en sus docstrings. Entra acá
    porque el default de COCO por W la necesita, y el driver pasa a importarla:
    un solo lugar. El driver sigue teniendo la enumeración de los 2^N estados,
    que es con lo que esta forma se verificó.*
    """
    if measure not in COLLAPSE_FLOOR_MEASURES:
        raise ValueError(
            f"measure inválida: {measure!r} — esperado {COLLAPSE_FLOOR_MEASURES}"
        )
    if N < 1:
        raise ValueError(f"N inválido: {N}")
    if N % 2 == 1:
        # Con N impar, S nunca es 0: no hay órbitas de período 2 y quedan
        # exactamente las dos de punto fijo.
        return 2.0
    if measure == "hypercube":
        p0 = comb(N, N // 2) / 2.0 ** N
        return 1.0 / ((1.0 - p0) ** 2 / 2.0 + p0 * 2.0 ** (1 - N))
    q0 = 2.5 / N
    return 1.0 / ((1.0 - q0) ** 2 / 2.0 + 2.0 * q0 ** 2 / comb(N, N // 2))


def reachable_d_ckm(n_eff_0: Optional[float], N: int,
                    measure: str = "code") -> Optional[float]:
    """
    **El techo de `D_ckm` para esta W:** `D_max = 1 − ln F(N) / ln N_eff₀`.

    `None` si `N_eff₀` no está o es ≤ 1 (ahí `ln N_eff₀` es 0 o negativo y no
    hay distancia que medir, igual que en `d_ckm`).

    **Puede ser negativo, y eso es la medición, no un borde**: quiere decir que
    `N_eff₀` ya está **por debajo del piso del colapso**, así que el campo no
    tiene hacia dónde degradarse y **ningún umbral positivo es alcanzable**.
    Quien lo use declara esa condición en vez de inventar un umbral.
    """
    if n_eff_0 is None or n_eff_0 <= 1.0:
        return None
    return 1.0 - log(collapse_floor(N, measure)) / log(n_eff_0)


def top_k_mass(masas: np.ndarray, k: int = 10) -> dict:
    """
    **C.3** — masa agregada de las `k` cuencas más grandes: `T_k = Σ_{i≤k} m_i`.

    Medida de **concentración**: alta quiere decir que la masa está en pocas
    órbitas.

    **La orientación está invertida respecto de todo lo demás del panel**, y
    por eso viaja dicha en la salida (`orientation`): **`T_k` crece cuando la
    diversidad baja**. `N_eff` y `D_ckm` no se leen así. CRITERIOS lo advierte
    —*"si se lo usa dentro de un índice construido para que más alto = más
    degradado, el signo se invierte"*— y el inventario (§6.7, punto 6) había
    recomendado por eso **no** ponerla. delamor decidió el 17 nov 2026 que
    entra igual: entra con la advertencia pegada al número.

    **Se agrega, no se toma el máximo.** El máximo estimado por muestreo tiene
    sesgo hacia arriba cuando las cuencas son parecidas (es el máximo de
    estimaciones ruidosas): 26,5% de error contra 16,0% del top-10, con el
    mismo muestreo. Agregando, el sesgo se cancela.

    `k` se declara en la salida. Si hay menos de `k` órbitas, `T_k` es 1,0 y
    `k_effective` dice cuántas había de verdad.
    """
    m = np.sort(np.asarray(masas, dtype=float))[::-1]
    k_eff = int(min(k, m.size))
    return {
        "T_k": float(m[:k_eff].sum()) if m.size else None,
        "k": int(k),
        "k_effective": k_eff,
        "n_orbitas": int(m.size),
        "orientation": "T_k crece cuando la diversidad baja — al revés que N_eff",
        "usado_para_regular": False,
    }


def n_eff_simpson(cuentas) -> tuple:
    """
    N_eff por el estimador **insesgado** de Simpson (1949), al lado del plug-in.

    `N_eff_simpson = n(n − 1) / Σ c_i(c_i − 1)`, con `n = Σ c_i`. Es el inverso
    del estimador insesgado de `Σ m²` bajo muestreo multinomial: con
    `c_i ~ Bin(n, m_i)`, `E[c_i(c_i − 1)] = n(n − 1)·m_i²`, así que
    `Σ c_i(c_i−1) / (n(n−1))` estima `Σ m²` **sin sesgo**, mientras el plug-in
    `Σ (c_i/n)²` lo sobreestima. Verificado en el 14.1
    (`experiments/simpson_en_las_curvas.py`, punto `verificacion_formulas`).

    **Devuelve `(valor, causa)`, y nunca los dos en `None`:**

    - `(float, None)` — se pudo medir;
    - `(None, "ninguna_orbita_alcanzada_dos_veces")` — todos los `c_i = 1`:
      `Σ c_i(c_i−1) = 0` y el estimador **no existe**. Es la marca de
      saturación: el plug-in ahí devuelve `n`, que parece un número y es el
      techo del muestreo;
    - `(None, "n_menor_que_2")` — con una sola muestra `n(n−1) = 0` y no hay par
      que comparar.

    **No reemplaza al plug-in**: `n_eff` sigue siendo el estimador operativo
    (texto 24: *"el plug-in sigue siendo el estimador operativo"*). Éste va **al
    lado**, en el panel, para que la saturación se vea.
    """
    c = np.asarray(cuentas, dtype=np.int64).ravel()
    n = int(c.sum())
    if n < 2:
        return None, "n_menor_que_2"
    denom = int((c * (c - 1)).sum())
    if denom == 0:
        return None, "ninguna_orbita_alcanzada_dos_veces"
    return float(n * (n - 1) / denom), None


def presente_vertical(W_eff: np.ndarray, sigmas) -> dict:
    """
    El **presente vertical** de una representación: a qué órbita cae **cada
    texto del corpus**, hoy, sobre `W_eff` (texto 24, punto 5b).

    **Función pura**: no guarda nada, no muestrea nada y no mira el reloj. Dos
    llamadas con la misma `W_eff` y los mismos `sigmas` dan lo mismo.

    `sigmas` es una secuencia de σ, **uno por texto**, en el orden del corpus.
    No se calculan acá: el σ de un texto sale del extractor con los nodos de la
    W vigente (`NodeExtractorService.evaluate`), que es de quien tiene el
    corpus. Acá entra ya calculado, y por eso esto no depende de la extracción.

    Qué devuelve:

    - `orbita_por_texto` — el identificador de la órbita de cada texto, en el
      orden de `sigmas`. El identificador es canónico y no depende de la fase:
      es el `min` de los estados de la órbita, codificados;
    - `cuentas` — cuántos textos caen en cada órbita, de mayor a menor,
      **enteros**, y `n = len(sigmas)` que es `|corpus|`;
    - `n_eff_vertical` — con el **plug-in**, el estimador operativo;
    - `n_eff_vertical_simpson` y su `causa` — el insesgado, al lado;
    - `n_orbitas`, y la masa de la mayor.

    **A diferencia de `basin_masses`, acá no hay muestreo**: la medida no es
    "cuántas σ₀ al azar caen en cada cuenca" sino "**cuántos textos del corpus**
    caen en cada órbita". `n` no es un `n_runs` que se elige: es el tamaño del
    corpus. De ahí el techo: `n_eff_vertical ≤ |corpus|`.

    ## Los sesgos, declarados (punto 5e)

    1. **El diseño tiene un objetivo**: medir el presente vertical. No es una
       cantidad que el modelo pedía; es una que se decidió mirar.
    2. **Cada texto pesa uno.** Un texto largo y uno de tres palabras cuentan
       igual. No hay ponderación por longitud, por device ni por recencia.
    3. **σ sale de la presencia de nodos**, no del significado del texto: dos
       textos con los mismos nodos activos tienen el mismo σ y caen en la misma
       órbita por construcción.
    4. **Con un corpus chico la medida es gruesa**: con `|corpus| = 40` el
       máximo posible es 40, y cada texto mueve 1/40 de la masa.
    5. **Es lo que cada texto haría hoy, no lo que pasó.** Se relaja el σ de
       cada texto contra la W de **ahora**; no se reproduce la trayectoria que
       ese texto tuvo cuando entró.
    """
    sigmas = list(sigmas)
    n = len(sigmas)
    if n == 0:
        return {"n": 0, "n_orbitas": 0, "orbita_por_texto": [],
                "cuentas": [], "n_eff_vertical": None,
                "n_eff_vertical_simpson": None,
                "n_eff_vertical_simpson_causa": "corpus_vacio",
                "masa_maxima": None}
    N = W_eff.shape[0]
    pot = (1 << np.arange(N)).astype(np.int64)
    ids, cuenta = [], {}
    for s in sigmas:
        orbita = relax_orbit(np.asarray(s, dtype=float), W_eff)[0]
        # identificador canónico: el menor de los estados de la órbita. No
        # depende de qué fase devolvió el loop.
        oid = min(int(((np.frombuffer(b, dtype=np.float64) > 0)
                       .astype(np.int64) * pot).sum()) for b in orbita)
        ids.append(oid)
        cuenta[oid] = cuenta.get(oid, 0) + 1
    cuentas = np.array(sorted(cuenta.values(), reverse=True), dtype=np.int64)
    masas = cuentas.astype(float) / n
    simpson, causa = n_eff_simpson(cuentas)
    return {
        "n": n,
        "n_orbitas": int(cuentas.size),
        "orbita_por_texto": ids,
        "cuentas": [int(c) for c in cuentas],
        "n_eff_vertical": float(n_eff(masas)),
        "n_eff_vertical_simpson": simpson,
        "n_eff_vertical_simpson_causa": causa,
        "masa_maxima": float(masas.max()),
    }


def presente_vertical_por_autor(orbita_por_texto, authors) -> dict:
    """
    El presente vertical **partido por autor** (`TASK_w_author_v1`, 14 nov 2026).

    Dado `orbita_por_texto` —la órbita en que cayó cada texto, en el orden del
    corpus— y `authors` —quién escribió cada texto, en **el mismo orden**—, dice
    en qué órbitas **del todo** caen los textos de cada autor. Es la forma
    medible de r_A, r_B, r_C de `docs/opus/COMPOSICION_de_perspectivas_10nov2026.md`
    §4.

    **Función pura y de costo cero**: agrupa lo que ya se relajó. No relaja
    nada, no muestrea nada, no mira el reloj. Dos llamadas con las mismas
    entradas dan lo mismo.

    **Las órbitas son las del todo, no las de cada autor.** No se construye
    ninguna W por autor: eso es `W_A` propia, y queda fuera (COMPOSICION §5).
    Acá cada texto ya cayó en una órbita del paisaje de todos, y lo único que se
    hace es mirar de quién era cada texto.

    Qué devuelve:

    - `n` y `n_autores`;
    - `autores` — por autor: `n` (cuántos textos suyos), `cuentas` (su masa por
      órbita, de mayor a menor), `n_orbitas`, `n_eff_vertical` (plug-in),
      `n_eff_vertical_simpson` con su `causa`, `masa_maxima`, y `orbitas` (los
      identificadores en que cae);
    - `orbitas_compartidas` — por cada par de autores, en qué órbitas caen los
      dos. **Es la arista de G** en la forma que COMPOSICION §4 le da hoy: la
      comparación entre las distribuciones de dos autores;
    - `causa` — `None` si se pudo medir; `"sin_autores"` si no llegó ninguno, y
      `"desalineado"` con los dos largos si las listas no son paralelas. **Un
      desalineado no se rellena ni se recorta acá:** el reparto por posición
      mentiría sin fallar, así que se dice y no se mide.

    ## El sesgo propio, declarado

    **Partido por autor queda más grueso, no menos.** Los cinco sesgos de
    `presente_vertical` siguen valiendo adentro de cada parte, y se les suma
    éste: con 40 textos y 4 devices son unos 10 textos por autor, y cada texto
    mueve **1/10** de la masa de su autor en lugar de 1/40 de la del todo. Con
    tan poco, **lo que se puede leer es categórico** —en qué órbitas cae cada
    autor y cuáles comparten—, no la diferencia entre dos `n_eff` parecidos
    (COMPOSICION §4).

    **No regula nada.** El panel lo dice con `usado_para_regular: False`, igual
    que el presente vertical del que sale.
    """
    ids = list(orbita_por_texto)
    autores = list(authors)
    if not autores:
        return {"n": len(ids), "n_autores": 0, "autores": {},
                "orbitas_compartidas": {}, "causa": "sin_autores"}
    if len(autores) != len(ids):
        return {"n": len(ids), "n_autores": 0, "autores": {},
                "orbitas_compartidas": {},
                "causa": f"desalineado: {len(autores)} autores, "
                         f"{len(ids)} textos"}

    por_autor: dict = {}
    for autor, oid in zip(autores, ids):
        cuenta = por_autor.setdefault(autor, {})
        cuenta[oid] = cuenta.get(oid, 0) + 1

    salida: dict = {}
    for autor in sorted(por_autor):
        cuenta = por_autor[autor]
        cuentas = np.array(sorted(cuenta.values(), reverse=True),
                           dtype=np.int64)
        n_a = int(cuentas.sum())
        masas = cuentas.astype(float) / n_a
        simpson, causa = n_eff_simpson(cuentas)
        salida[autor] = {
            "n": n_a,
            "n_orbitas": int(cuentas.size),
            "cuentas": [int(c) for c in cuentas],
            "orbitas": sorted(int(o) for o in cuenta),
            "n_eff_vertical": float(n_eff(masas)),
            "n_eff_vertical_simpson": simpson,
            "n_eff_vertical_simpson_causa": causa,
            "masa_maxima": float(masas.max()),
        }

    compartidas: dict = {}
    nombres = sorted(por_autor)
    for i, a in enumerate(nombres):
        for b in nombres[i + 1:]:
            comun = sorted(int(o) for o in (set(por_autor[a]) & set(por_autor[b])))
            compartidas[f"{a}|{b}"] = comun

    return {
        "n": len(ids),
        "n_autores": len(nombres),
        "autores": salida,
        "orbitas_compartidas": compartidas,
        "causa": None,
    }


def d_vertical(n_eff_coco: Optional[float],
               n_eff_w: Optional[float]) -> Optional[float]:
    """
    `1 − ln N_eff_vertical(W_COCO) / ln N_eff_vertical(W)` (punto 5d).

    Misma forma que `d_ckm`, y las mismas ausencias: `None` si falta alguno de
    los dos o si el de referencia es ≤ 1 —ahí `ln` es 0 o negativo y no hay
    división que valga—. **No entra a ningún umbral**: se mide y se reporta.
    """
    if n_eff_coco is None or n_eff_w is None:
        return None
    if n_eff_w <= 1.0 or n_eff_coco <= 0.0:
        return None
    return 1.0 - log(n_eff_coco) / log(n_eff_w)


# ── Distancia a la frontera de cuenca ───────────────────────────────────────

def basin_distance(
    sigma        : np.ndarray,
    W            : np.ndarray,
    *,
    k_max        : int = 4,
    k_exhaustivo : int = 2,
    n_muestras   : int = 500,
    seed         : int = 0,
) -> dict:
    """
    d(σ): mínimo número de flips que cambian la ÓRBITA a la que relaja σ —
    distancia de σ a la frontera de su cuenca (REG_hipotesis_distancia_
    contextual_v2 §4, §11).

    Se comparan órbitas, no estados: caer en la otra fase de la misma órbita
    de período 2 no es cambio de cuenca.

    Búsqueda exhaustiva para k ≤ k_exhaustivo; para k mayores, n_muestras
    subconjuntos al azar. Con muestreo, el d encontrado es cota superior.

    Returns: {"d": int | None, "exacto": bool, "evaluadas": int}
        d = None si ninguna perturbación hasta k_max cambió la órbita.
        exacto = True si d salió de la búsqueda exhaustiva (o si todo k
        hasta k_max fue exhaustivo y no hubo cambio).
    """
    from itertools import combinations
    from math import comb

    N = sigma.shape[0]
    orbita_0 = relax_orbit(sigma, W)[0]
    rng = np.random.default_rng(seed)
    evaluadas = 0

    for k in range(1, min(k_max, N) + 1):
        exhaustivo = k <= k_exhaustivo or comb(N, k) <= n_muestras
        if exhaustivo:
            conjuntos = combinations(range(N), k)
        else:
            conjuntos = (rng.choice(N, k, replace=False) for _ in range(n_muestras))
        for idx in conjuntos:
            s = sigma.copy()
            s[list(idx)] *= -1
            evaluadas += 1
            if relax_orbit(s, W)[0] != orbita_0:
                return {"d": k, "exacto": exhaustivo, "evaluadas": evaluadas}

    todo_exhaustivo = all(
        k <= k_exhaustivo or comb(N, k) <= n_muestras
        for k in range(1, min(k_max, N) + 1)
    )
    return {"d": None, "exacto": todo_exhaustivo, "evaluadas": evaluadas}


def deprecated_d_ckm(A_actual: float, A0: float) -> float:
    """
    Distancia contextual por CONTEO de atractores:

        D_ckm = (A0 − A_actual) / A0

    0 sin cambio, positivo si el paisaje perdió atractores, **negativo si
    ganó** — el signo es dirección, no déficit, y el nombre "distancia" es
    incorrecto en ese sentido. Como `count_attractors`, es un nombre que se
    conserva por regresión: los paneles históricos y los tests lo leen así.

    **PASO 1 — duplicación exacta.** El cuerpo es, caracter por caracter, la
    línea que hoy viven `monitor_service._D_ckm` (L397) y `coco.observe`
    (L249). No se corrige nada acá: el borde `A0 <= 0 -> 0.0` se conserva
    aunque diga "sin cambio" donde no hubo medición. Cambiarlo es una
    decisión aparte, declarada, y no entra en una extracción.

    A0 se anota `int`, no `Optional[int]`: el cuerpo de hoy rompe con None
    (`None > 0`). Ningún llamador pasa None — Monitor difiere antes de
    llegar acá y COCO fija A0 en la misma llamada. Aceptar None sería
    agregar comportamiento, no duplicar.

    **No es la cantidad canónica.** El conteo **converge, pero a una
    velocidad que el instrumento no controla**: crece monótono con n_runs
    (coupon-collector) y llega al número de atractores recién cuando se tocó
    la cuenca más chica, sin cota sobre W que diga cuándo. Y su signo se
    invierte cambiando sólo seed o n_runs sobre la misma W y los mismos
    textos (REG_seleccion_nodos_desempate_v1 §8). La canónica es `n_eff`
    sobre masas de cuenca, y su forma de distancia es `d_masa_cuencas`.

    *Corregido el 7 nov 2026 (texto 28): decía "el conteo **no converge**",
    que es la frase que el paper reformuló en la v41 (review de GPT, P0, 5
    nov) por ser falsa como estaba escrita. Lo que no se controla es la
    velocidad, y eso **no cambia** por qué esta cantidad quedó deprecada.*

    Quién fija A0 NO se extrae: es política de cada servicio. Monitor lo
    cuenta sobre W + Delta_r y lo resetea cuando W cambia; COCO sobre W sola
    ("baseline sin Delta") y no lo resetea.
    """
    return float((A0 - A_actual) / A0) if A0 > 0 else 0.0


# Qué forma de D_ckm calcula este engine. Va en condicion_W de cada panel: la
# clave "D_ckm" de los paneles anteriores al 5 de octubre de 2026 lleva la
# forma lineal por conteo (deprecated_d_ckm) y esos paneles NO tienen esta
# marca. Un panel sin "D_ckm_forma" es de la forma por conteo.
D_CKM_FORMA = "masa_log"   # 1 − ln N_eff / ln N_eff0


def d_ckm(A_actual: float, A0: float) -> Optional[float]:
    """
    Distancia contextual por masa de cuenca, escala logarítmica (delamor):

        D_masa = 1 − ln N_eff / ln N_eff0  =  [H₂(t0) − H₂(t)] / H₂(t0)

    0 sin cambio, negativo si el paisaje gana diversidad. Es la hipótesis de
    mayo normalizada (REG_hipotesis_distancia_contextual_v2 §2).

    **El 1 no se alcanza, y esta línea decía "1 en colapso (N_eff → 1)"**
    (divergencia declarada en el CP0b y corregida acá por el texto 25, punto
    2, 6 nov 2026). `D_masa = 1` pide `N_eff = 1`, y `N_eff = 1` pide una sola
    órbita con toda la masa. En el extremo de colapso de `calibrate` hay al
    menos dos órbitas con masa —por la simetría σ ↔ −σ—, así que el piso es
    `F(N, μ) ≥ 2` (medido: F(20) = 2,612244 bajo la medida del código) y el
    valor de ahí es `1 − ln F / ln N_eff0 < 1`. Ver `calibrate.extremo_colapso`
    y `experiments/piso_del_colapso.py`.

    Borde: N_eff0 ≤ 1 → None. Con una sola cuenca efectiva de partida
    ln N_eff0 = 0 y no hay distancia que medir. El log es sensible a los
    bordes (REG v4 §5): cerca de N_eff0 = 1 amplifica cualquier diferencia.
    
    _______DEPRECATED October 05 2026__________________________________
    
    Distancia contextual por CONTEO de atractores:

        D_ckm = (A0 − A_actual) / A0

    0 sin cambio, positivo si el paisaje perdió atractores, **negativo si
    ganó** — el signo es dirección, no déficit, y el nombre "distancia" es
    incorrecto en ese sentido. Como `count_attractors`, es un nombre que se
    conserva por regresión: los paneles históricos y los tests lo leen así.

    **PASO 1 — duplicación exacta.** El cuerpo es, caracter por caracter, la
    línea que hoy viven `monitor_service._D_ckm` (L397) y `coco.observe`
    (L249). No se corrige nada acá: el borde `A0 <= 0 -> 0.0` se conserva
    aunque diga "sin cambio" donde no hubo medición. Cambiarlo es una
    decisión aparte, declarada, y no entra en una extracción.

    A0 se anota `int`, no `Optional[int]`: el cuerpo de hoy rompe con None
    (`None > 0`). Ningún llamador pasa None — Monitor difiere antes de
    llegar acá y COCO fija A0 en la misma llamada. Aceptar None sería
    agregar comportamiento, no duplicar.

    **No es la cantidad canónica.** El conteo **converge, pero a una
    velocidad que el instrumento no controla**: crece monótono con n_runs
    (coupon-collector) y llega al número de atractores recién cuando se tocó
    la cuenca más chica, sin cota sobre W que diga cuándo. Y su signo se
    invierte cambiando sólo seed o n_runs sobre la misma W y los mismos
    textos (REG_seleccion_nodos_desempate_v1 §8). La canónica es `n_eff`
    sobre masas de cuenca, y su forma de distancia es `d_masa_cuencas`.

    *Corregido el 7 nov 2026 (texto 28): decía "el conteo **no converge**",
    que es la frase que el paper reformuló en la v41 (review de GPT, P0, 5
    nov) por ser falsa como estaba escrita. Lo que no se controla es la
    velocidad, y eso **no cambia** por qué esta cantidad quedó deprecada.*

    Quién fija A0 NO se extrae: es política de cada servicio. Monitor lo
    cuenta sobre W + Delta_r y lo resetea cuando W cambia; COCO sobre W sola
    ("baseline sin Delta") y no lo resetea.
    """
    return d_masa_cuencas(A_actual, A0)


def d_masa_cuencas(n_eff_actual: float, n_eff_0: Optional[float]) -> Optional[float]:
    """
    Distancia contextual por masa de cuenca, escala logarítmica (delamor):

        D_masa = 1 − ln N_eff / ln N_eff0  =  [H₂(t0) − H₂(t)] / H₂(t0)

    0 sin cambio, negativo si el paisaje gana diversidad. Es la hipótesis de
    mayo normalizada (REG_hipotesis_distancia_contextual_v2 §2).

    **El 1 no se alcanza, y esta línea decía "1 en colapso (N_eff → 1)"**
    (divergencia declarada en el CP0b y corregida acá por el texto 25, punto
    2, 6 nov 2026). `D_masa = 1` pide `N_eff = 1`, y `N_eff = 1` pide una sola
    órbita con toda la masa. En el extremo de colapso de `calibrate` hay al
    menos dos órbitas con masa —por la simetría σ ↔ −σ—, así que el piso es
    `F(N, μ) ≥ 2` (medido: F(20) = 2,612244 bajo la medida del código) y el
    valor de ahí es `1 − ln F / ln N_eff0 < 1`. Ver `calibrate.extremo_colapso`
    y `experiments/piso_del_colapso.py`.

    Borde: N_eff0 ≤ 1 → None. Con una sola cuenca efectiva de partida
    ln N_eff0 = 0 y no hay distancia que medir. El log es sensible a los
    bordes (REG v4 §5): cerca de N_eff0 = 1 amplifica cualquier diferencia.
    """
    if n_eff_0 is None or n_eff_0 <= 1.0 or n_eff_actual <= 0:
        return None
    return 1.0 - np.log(n_eff_actual) / np.log(n_eff_0)
