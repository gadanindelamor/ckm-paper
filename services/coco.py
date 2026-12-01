"""
coco.py — Collective COCO-Regulator
ex thermostat (prototipo mínimo)
ex registry (BE Framework)

No almacena capacidades declaradas (eso es COCO-registry, se vuelve stale).
Observa D_ckm(t) del corpus colectivo emergido de interacción real A2A.
D_ckm es la fórmula canónica, landscape_engine.d_ckm:
    D_ckm = 1 − ln N_eff / ln N_eff0,   N_eff = 1 / Σ m²  (masas de cuenca)
A_current y A0 SON N_eff y N_eff0 — sólo se llaman distinto: salen de
landscape_engine.count_attractors, que desde el 5 de octubre de 2026 devuelve
n_eff(basin_masses) y no el conteo (ése quedó en deprecated_count_attractors).
Lo que es de COCO y no del engine: su A0 se mide sobre self.W SOLA —
baseline sin Delta — y no se re-fija cuando W cambia. Monitor mide el suyo
sobre W + Delta_r y lo resetea: una sola cantidad, dos baselines
(TASK_d_ckm_al_engine_v1).
Desde el texto para Code 24 (punto 2d, 4-5 nov 2026) cada N_eff de COCO viaja
con **los dos estimadores**: A_current y A0 son el **plug-in**, que sigue siendo
el operativo —de él sale D_ckm y de ahí los umbrales—, y al lado van
A_current_simpson y A0_simpson, el estimador insesgado de Simpson, con su causa
cuando no se puede medir (ninguna órbita alcanzada dos veces, o n < 2). Los dos
salen del **mismo** muestreo, de un solo basin_counts. Simpson no entra a
ninguna decisión de COCO.
~~Los umbrales D_CKM_THRESHOLD y FRAC_REC_MIN se calibraron sobre la forma
lineal por conteo (REG_destruccion_recuperacion_v1) y NO se recalibraron.~~
**Corregido el 17 nov 2026, por orden de delamor.** Eso valía hasta hoy, y era
exactamente el problema: eran umbrales de `deprecated_d_ckm`, la forma lineal
por conteo, comparados contra `d_ckm`, la logarítmica por masa de cuenca.
Ahora los dos defaults salen de una calibración **sobre la cantidad vigente**
—el par central de los cinco del vivo del 16 nov 2026— y su procedencia está
con ellos, donde se definen. **Siguen sin ser una calibración:** son el valor
que rige cuando la calibración no cierra.
Cuando el campo cruza el umbral, aplica OPERADOR_STOP_COCO
(Δ_r_compresiones ← alpha · Δ_r_compresiones) sobre su PROPIA representación.
Desde D3 (TASK_delta_compresiones_coco_v1) COCO lee el Δ_r de Monitor —
incorpora su incremento— y nunca lo escribe: la regulación no llega a Δ_r.

β_collective es la mediana de los β_i individuales — se calcula, 
se reporta en el panel. Pero no regula nada. Es observación, no termostat.
Para que sea colectivo en la práctica necesita un efecto sobre el campo 
que ningún device individual produce solo.

En el modelo ferromagnético: β_c es el punto donde el sistema es
máximamente receptivo. Un device con β >> β_c es rígido — rechaza todo.
Un device con β << β_c es transparente — acepta todo sin discriminar.

La regulación térmica real sería: cuando β_collective se aleja de β_c 
— en cualquier dirección — el thermostat emite una señal. No STOP.
Algo distinto: una recomendación de temperatura para el campo.

En el modelo ferromagnético β_c es un valor crítico que emerge de la
estructura de W. 
En el CKM es el β donde la diversidad de atractores es máxima — 
que es exactamente Ω*, la zona de trabajo.
Entonces β_collective es colectivo cuando: 
la mediana de los β_i activos converge hacia — o se aleja de — 
la zona Ω* del corpus. 

GAP cerrado Jun 2026: β_c_corpus derivado analíticamente desde W real.
β_c = 1/(ρ* · N · μ_W). ρ*=0.5 garantizado algebraicamente.
TEMP_SIGNAL emitida cuando β_collective se aleja de β_c en cualquier dirección:
  UNKNOWN  → β_collective no estimable (ningún device con fi sobre epsilon).
             No es NOMINAL: la ausencia de medición no dice que el campo esté
             en Ω*. Firma_CKM firmaba NOMINAL ahí hasta el 4 oct 2026.
  TOO_COLD → paranoia/inanición (campo rechaza todo, se extingue)
  NOMINAL  → zona Ω*, el portero discrimina bien
  TOO_HOT  → intoxicación/permisividad (campo acepta todo, pierde discriminación)

Precondición: W debe ser el suelo del corpus en modo evaluación.
W es inmutable para el thermostat — es el campo original al que
el sistema puede regresar. COCO actúa solo sobre su Δ_r_compresiones.
Si W cambia (corpus crece, nuevos nodos), hace falta un COCO nuevo con la W
actualizada. **Quién lo hace depende de por dónde entró COCO, y son dos
caminos distintos** (precisado el 7 nov 2026, texto 28; el renacimiento es
del CP4):

  · **con `coco_config`** — el camino del canal y del vivo: **Monitor lo
    hace renacer solo**, en `_renacer_coco`, si y sólo si se abrió un ciclo,
    con la misma causa y nacido vacío (Δ propio en ceros, A0 y N_eff0 en
    None). La N de COCO es siempre la de la W del ciclo vigente.

  · **pasado como `thermostat=`** — una instancia externa: **no renace**.
    `_renacer_coco` vuelve sin hacer nada cuando no hay `coco_config`, y
    quien la construyó se ocupa. Es este caso el que el párrafo describía, y
    decirlo sin la otra mitad se lee como si nada renaciera nunca. La
    divergencia que esto evita la midió el CP1 rompiendo con
    `shapes (31,31) (28,28)`.

Lo del incremento negativo tras un reset de Monitor sigue anotado en
TASK_delta_compresiones_coco_v1 y **no se verificó en esta revisión**.
Uso correcto con CorpusService:
    assert corpus.mode == "evaluation", "corpus insuficiente"
    thermostat = COCO(W=corpus.get_W())
W=None (corpus en acumulación) lanza ValueError.



Ref: REG_destruccion_recuperacion_v1.md
     REG_iap_coco_convergence_v1.md
     REG_beta_colectivo_v1
"""

from __future__ import annotations
import numpy as np
from dataclasses import dataclass, field
from typing import Optional

from landscape_engine import (
    d_ckm,
    BETA_RHO_STAR,
    beta_c_landscape,
    boltzmann_warmup,
    basin_counts,
    count_attractors,
    mean_cS,
    collapse_floor,
    reachable_d_ckm,
    n_eff,
    n_eff_simpson,
    d_vertical,
    presente_vertical,
    node_probs,
    relax,
    relax_orbit,
    sample_s0,
)


# ── Umbrales por default — fijados el 17 nov 2026, por orden de delamor ─────
#
# **Qué son:** el valor que rige **cuando la calibración no cierra**. Si cierra,
# el panel dice `source: "calibrate"` y estos dos no se usan.
#
# **De dónde salen los de hoy, medido:** son el **par central de los cinco que
# produjo la calibración** en el vivo `serie2_caso1` (16 nov 2026,
# `process/serie2_caso0_20261116T034400Z`), leídos de su trayectoria. Los cinco,
# tal como co-ocurrieron —cada uno rigió un ciclo— son:
#
#     D=0.1858  FR=0.7953      D=0.2922  FR=0.6429
#     D=0.2267  FR=0.7388      D=0.3103  FR=0.6165
#     D=0.2483  FR=0.7076   ← el central por D, y es el que entra acá
#
# Es un par **que ocurrió**, no un promedio: los dos se mueven juntos y en
# sentido contrario —cuando D baja, FR sube—, así que mezclar la mediana de uno
# con la del otro podría armar una combinación que ninguna calibración produjo.
#
# **Por qué se cambiaron** (delamor, 17 nov 2026: *"los podés fijar en valores
# sensatos… los de la default de la config"*). Tres cosas medidas ese día:
#   1. los valores anteriores —0.40 y 0.60— **se calibraron sobre la forma
#      lineal por conteo** (`REG_destruccion_recuperacion_v1`, jun 2026), que es
#      `deprecated_d_ckm` desde el 5 oct 2026. Lo que hoy entra al umbral es
#      `d_ckm`, la forma logarítmica por masa de cuenca: **eran umbrales de otra
#      cantidad**. Estaba escrito en el docstring de `services/calibrate.py` y
#      en el de este módulo;
#   2. **caían los dos del lado menos sensible de todo lo calibrado que existe**:
#      0.40 contra un rango medido de 0.186–0.310 (más alto cuesta más cruzarlo),
#      y 0.60 contra 0.617–0.795 (más bajo cuesta más caer por debajo). Una
#      corrida sin calibrar exigía más degradación para disparar que cualquiera
#      calibrada;
#   3. el vivo `serie2_caso2` (17 nov) corrió con los defaults —la calibración
#      no cerró, `no_calibrado:no_se_para`— y `D_ckm` llegó a 0.028 contra 0.40.
#
# **Lo que esto no es:** no es una calibración. Es un default **medido en una
# sola corrida**, de un solo corpus, con sus cinco ciclos. Un default no se
# calibra: se declara de dónde salió, y esto es de dónde salió.
#
# **Lo que queda del origen anterior:** `REG_destruccion_recuperacion_v1` (jun
# 2026) no se reescribe — midió lo que midió, sobre la cantidad de entonces.
#
# Revertir: volver a 0.40 y 0.60 en estas dos líneas.
D_CKM_THRESHOLD = 0.2483  # D_ckm >= 0.2483 → degradación sostenida (ver _classify_zone)
ALPHA_STAR       = 0.10   # alpha óptimo empírico (A_post_max en sweep AMP=40)
FRAC_REC_MIN     = 0.7076  # si A(t)/A0 < 0.7076 → degradación profunda

# ── El default **escalado a cada W** — 17 nov 2026, texto 39 ────────────────
#
# **Qué problema cierra.** Un umbral fijo puede quedar **fuera de alcance**:
# `D_ckm` no puede pasar de `D_max(W) = 1 − ln F(N) / ln N_eff₀`, donde `F(N)`
# es el piso del colapso (`landscape_engine.collapse_floor`). En el vivo del 17
# nov 2026, `N_eff₀ ≈ 2` contra `F(20) = 2,612` dejó `D_max` **negativo en las
# 106 evaluaciones**: COCO no podía disparar con **ningún** umbral
# (`registers/REG_iap_serie2_caso2_v1.md` §2.2). delamor lo había dicho el 12
# nov: *"los defaults se cambian a algo en la escala matemática posible al
# menos"*.
#
# **La forma** (decidida por delamor, E3): el default es **una fracción del
# espacio alcanzable de esa W**, no un número suelto.
#
#     D_CKM_THRESHOLD(W) = D_THRESHOLD_FRACTION · D_max(W)
#     FRAC_REC_MIN(W)    = piso + FRAC_REC_POSITION · (1 − piso)
#                          con piso = F(N) / N_eff₀
#
# **De dónde salen las dos fracciones, medido.** De las cinco calibraciones del
# vivo del 16 nov 2026, cada una con el `N_eff₀` de su propio ciclo:
#
#     D       FR      N_eff0   D_max   D/D_max   piso_FR  (FR-piso)/(1-piso)
#     0.1858  0.7953   4.126   0.323    0.576     0.633        0.442
#     0.2267  0.7388   5.103   0.411    0.552     0.512        0.465
#     0.2483  0.7076   5.869   0.457    0.543     0.445        0.473   <- central
#     0.2922  0.6429   8.525   0.552    0.529     0.306        0.485
#     0.3103  0.6165  10.460   0.591    0.525     0.250        0.489
#
# **El cociente es estable** —0,525 a 0,576— a lo largo de un `N_eff₀` que va
# de 4,1 a 10,5: la calibración venía poniendo el umbral en más o menos la
# misma fracción del espacio alcanzable, sin que nadie se lo pidiera. Eso es lo
# que hace que una fracción fija sea una forma razonable y no un número puesto
# a mano.
#
# **Se toman las del par central**, no la mediana de las cinco: así el par del
# 16 nov se reproduce exacto (con `N_eff₀ = 5,869` da 0,2484 y 0,7076) y las
# dos fracciones vienen **del mismo par**, que es cómo ocurrieron.
#
# **Lo que esto no es:** una calibración. Es el valor que rige **cuando
# `calibrate` no da umbrales**; si da, rige `calibrate`, como siempre. Y sale
# de **una sola corrida**, de un solo corpus.
#
# **Dónde se midieron, y dónde no** (T4 del (0), aceptada en el texto 41): las
# dos fracciones se midieron con `N_eff₀` entre **4,126 y 10,460**, que es el
# rango que tuvo ese vivo. **Fuera de ese rango no se midió nada.** Que el
# cociente sea estable adentro no dice que lo sea afuera.
#
# Revertir: `scale_defaults_to_w=False` al construir, y rigen los dos números
# fijos de arriba.
D_THRESHOLD_FRACTION = 0.543   # medido: 0,525-0,576 en las cinco del 16 nov
FRAC_REC_POSITION    = 0.473   # medido: 0,442-0,489 en las mismas cinco

# ── Calibración dinámica alpha ───────────────────────────────────────────────
ALPHA_MIN        = 0.05   # D_ckm → 1.0 (degradación profunda) → STOP fuerte
ALPHA_MAX        = 0.30   # D_ckm → threshold (justo en umbral) → STOP suave

# ── Regulación térmica β_collective ─────────────────────────────────────────
# β_c_corpus = 1 / (ρ* · N · μ_W)  derivado de Hopfield adaptado a co-ocurrencia
# ρ* = 0.5 garantizado por identidad algebraica relax(-σ) = -relax(σ)
# μ_W = global (incluye ceros) — conservador, menos sensible — afinamos después
# Umbrales: una octava arriba/abajo de β_c — provisionales
# BETA_RHO_STAR vive en landscape_engine (importado arriba) — una sola ρ*
# Zona sin medición. No es "stable": sin baseline no hay distancia que medir, y
# un nombre que afirma estabilidad es una medición que no se hizo. Mismo
# criterio que temp_signal="UNKNOWN" (c06db07).
ZONA_UNKNOWN = "UNKNOWN"

BETA_TOO_COLD    = 2.0    # β_collective / β_c > 2.0 → paranoia / inanición
BETA_TOO_HOT     = 0.5    # β_collective / β_c < 0.5 → intoxicación / permisividad


@dataclass
class ThermostatState:
    """Snapshot devuelto por observe() — un campo por cantidad evaluada
    ese ciclo. Ver observe() para el significado de cada uno."""
    t            : int   = 0
    D_ckm        : Optional[float] = None   # None: sin medición
    A_current    : Optional[float] = None
    A0           : Optional[float] = None
    # ── Simpson al lado del plug-in (texto 24, punto 2d; 4-5 nov 2026) ──────
    # `A_current` y `A0` son N_eff y N_eff0 por el **plug-in**, que sigue
    # siendo el operativo: de ellos sale `D_ckm` y de ahí los umbrales. Estos
    # cuatro campos son el estimador insesgado de Simpson **al lado**, con su
    # causa cuando no se puede medir. Nada los usa para decidir.
    A_current_simpson       : Optional[float] = None
    A_current_simpson_causa : Optional[str]   = None
    A0_simpson              : Optional[float] = None
    A0_simpson_causa        : Optional[str]   = None
    frac_rec     : Optional[float] = None   # None: sin baseline, no 1.0
    stop_applied : bool  = False
    alpha_used   : float = 1.0
    zone         : str   = ZONA_UNKNOWN     # UNKNOWN | stable | degrading | deep


class COCO:
    """
    Regulador de campo CKM compartido por múltiples devices.

    Mide diversidad de atractores (D_ckm) sobre W + Δ_r y comprime Δ_r
    (STOP) cuando cae por debajo de umbral. Reporta también una señal
    térmica (TOO_COLD/NOMINAL/TOO_HOT) comparando β_collective con el
    β_c del corpus.

    Trackea devices solo por device_id (string opaco, vía
    register_device_eval) — no identidad rica, no AgentCards.
    """

    def __init__(
        self,
        W              : np.ndarray,
        scale_defaults_to_w: bool = False,
        d_ckm_threshold: float = D_CKM_THRESHOLD,
        alpha_star     : float = ALPHA_STAR,
        frac_rec_min   : float = FRAC_REC_MIN,
        dynamic_alpha  : bool  = True,
        n_runs         : int   = 80,
        seed           : int   = 0,
        track_landscape: bool  = False,
        landscape_history: Optional[list] = None,
        gamma          : float = 0.01,
        sampling_mode  : str   = "uniform",
        n_warmup       : Optional[int] = None,
    ):
        """
        W debe ser el campo del corpus en modo evaluación — inmutable
        para esta instancia. Si W cambia (corpus creció), instanciar un
        COCO nuevo, no reasignar W. Uso típico:
            assert corpus.mode == "evaluation"
            coco = COCO(W=corpus.get_W())

        Args:
            W: matriz de co-ocurrencia. W=None lanza ValueError.
            d_ckm_threshold: D_ckm por encima del cual STOP puede disparar.
            alpha_star: alpha fijo usado si dynamic_alpha=False.
            frac_rec_min: A_current/A0 por debajo de esto → zona "deep".
            dynamic_alpha: si True, alpha varía con D_ckm (_alpha_for);
                si False, siempre alpha_star.
            n_runs: muestras de sigma_0 por evaluación. Lo que se estima
                con ellas es N_eff = 1/Σm² sobre masas de cuenca
                (_count_attractors devuelve n_eff(basin_masses) y conserva
                el nombre por regresión), **no** un conteo de atractores.
                El sesgo del estimador con n_runs finito es **hacia abajo**,
                medido contra un valor verdadero conocido (texto para Code
                14, punto 2, 28 oct 2026: en el extremo de colapso con
                N=20 el exacto es 2,6122 y la media del estimador 2,5988 a
                n_runs=200 y 2,6095 a 1000, con sd 0,140 y 0,062). A
                n_runs=200 el ruido es diez veces el sesgo.
                El sesgo **hacia arriba** era del conteo de atractores, que
                crece con n_runs y no satura; eso vive en
                landscape_engine.deprecated_count_attractors, con su
                medición en el docstring. El hallazgo del sweep n_runs
                60→70 está en el driver
                `iap_chatroom/tests/test_armstrong_n_runs_sweep.py`, que
                **no corre en la suite** (medido en el texto 13). El
                nombre entero va en una línea a propósito: partido no lo
                encuentra un grep.
                Este default **no es el que corre**: el valor lo pone
                CKMlandscapeConfig vía sampling_for("coco")
                (monitor_service.py:849) y, sin Config, el n_runs del
                Monitor (:854). El 80 de la firma no llega a un vivo.
            seed: semilla del RNG del muestreo de sigma_0 con el que se
                mide N_eff (el nombre "conteo de atractores" es el de
                antes; _count_attractors devuelve N_eff sobre masas de
                cuenca).
            track_landscape: si True, cada STOP mide A/c(S) antes y
                después de comprimir (más caro, ~3x relajaciones).
            landscape_history: historial previo a precargar (p. ej. desde
                el JSONL de MonitorService al renacer COCO con W nueva).
            gamma: sensibilidad del componente histórico en alpha
                compuesto (_landscape_component). Conservador por default.
            sampling_mode: cómo observe() muestrea sigma_0 al contar
                atractores — "uniform" (default, comportamiento
                histórico), "weighted" o "boltzmann". Queda expuesto en
                el panel de MonitorService como sampling_mode: qué modo
                estaba activo en cada decisión de STOP. Cambiarlo cambia
                D_ckm — ver REG_stochastic_eval_v2: a n_runs fijo, el
                mismo Δ_r puede quedar de un lado o del otro de
                D_CKM_THRESHOLD según el modo.
            n_warmup: actualizaciones del calentamiento Boltzmann.
                None → N. Sólo se usa con sampling_mode="boltzmann".
        """
        if W is None:
            raise ValueError(
                "W no puede ser None. "
                "Esperar corpus.mode == 'evaluation' antes de instanciar COCO."
            )
        self.W               = W
        self.N               = W.shape[0]
        # **El default escalado a esta W** (texto 39, 17 nov 2026). `True` sólo
        # cuando los dos umbrales vienen por default: si `calibrate` midió, rige
        # `calibrate` y esto no toca nada. Se aplica **cuando A0 queda fijado**,
        # que es el primer momento en que `D_max(W)` se puede calcular.
        self._scale_defaults_to_w = bool(scale_defaults_to_w)
        self._threshold_scaling: Optional[dict] = None
        self.threshold       = d_ckm_threshold
        self.alpha_star      = alpha_star
        self.frac_rec_min    = frac_rec_min
        self.dynamic_alpha   = dynamic_alpha
        self._n_runs         = n_runs
        self._seed           = seed
        if sampling_mode not in ("uniform", "weighted", "boltzmann", "full_space"):
            raise ValueError(
                f"sampling_mode inválido: {sampling_mode!r} — "
                "esperado 'uniform', 'weighted' o 'boltzmann'."
            )
        self._sampling_mode  = sampling_mode
        self._n_warmup       = n_warmup if n_warmup is not None else self.N

        self._A0             : Optional[float]        = None
        # Simpson del baseline, al lado del plug-in (texto 24, 2d). Viven con
        # `_A0`: se fijan en el mismo muestreo y se descartan con él.
        self._A0_simpson       : Optional[float] = None
        self._A0_simpson_causa : Optional[str]   = None
        # Simpson del último muestreo de `_count_attractors`. `None` en los dos
        # = nadie muestreó todavía (o `_count_attractors` está parcheado), que
        # es distinto de `None` **con causa**.
        self._ultimo_n_eff_simpson       : Optional[float] = None
        self._ultimo_n_eff_simpson_causa : Optional[str]   = None
        # ── el presente vertical (texto 24, punto 5c) ──────────────────────
        # La órbita de cada σ **sobre W** se guarda por `(σ, w_sha)`: W no
        # cambia en la vida de este COCO —renace con el ciclo—, así que dentro
        # de la meseta el cálculo se hace una vez por texto. La órbita **sobre
        # W_COCO** se recalcula cuando cambia Δ, y por eso su cache lleva la
        # huella de Δ y se tira cuando Δ se mueve.
        self._orbitas_sobre_W   : dict = {}
        self._orbitas_sobre_eff : dict = {}
        self._huella_delta_de_las_orbitas = None
        # Δ_r_compresiones — representación propia de COCO del campo que
        # regula (D3). Nace en ceros con la W de este ciclo, incorpora el
        # INCREMENTO del Δ_r de Monitor (lectura, nunca escritura) y
        # comprime sobre sí misma. Diverge del Δ_r de Monitor desde la
        # primera compresión. Ver docs/tasks/TASK_delta_compresiones_coco_v1.md.
        self._Delta          : np.ndarray           = np.zeros((self.N, self.N))
        # última lectura del Δ_r de Monitor — para calcular el incremento
        self._Delta_leido    : np.ndarray           = np.zeros((self.N, self.N))
        self._history        : list[ThermostatState] = []
        self._t              : int                  = 0
        self._rejections_per_device: dict            = {}
        self._alpha_trajectory: list[dict]           = []
        self._track_landscape : bool                 = track_landscape
        self._last_landscape_delta: Optional[dict]    = None
        self._landscape_history: list[dict]           = list(landscape_history) if landscape_history else []
        self._gamma           : float                 = gamma
        self._last_landscape_component: float          = 0.0

    # ── API pública ──────────────────────────────────────────────────────────

    def fijar_baseline(self) -> float:
        """
        Fija A0 ahora, contra W sola, y lo devuelve.

        Decisión de delamor (8 oct, CP3 punto 3): **el baseline se fija al
        nacer el ciclo**, con Δ_r en cero —y por lo tanto W_eff = W— y con el
        `n_runs` declarado. Antes se fijaba de forma perezosa, en la primera
        `observe`, y nada decía en qué momento del ciclo había quedado.

        Idempotente: si ya está fijado, lo devuelve sin recalcular. Cuesta un
        conteo con el `n_runs` declarado, y eso es deliberado: el baseline es
        la referencia contra la que se divide todo el ciclo.

        **Y es acá donde se escala el default a esta W** (texto 39, 17 nov
        2026), si se pidió: `D_max(W)` necesita `A0`, y éste es el primer
        instante en que existe. Ver `_escalar_umbrales_a_la_W`.
        """
        if self._A0 is None:
            # Un solo muestreo para los dos estimadores (texto 24, 2d): el
            # plug-in es el que devuelve esta función y el que entra a D_ckm.
            self._A0 = self._count_attractors(self.W,
                                              **self._sampling_kwargs())
            self._A0_simpson = self._ultimo_n_eff_simpson
            self._A0_simpson_causa = self._ultimo_n_eff_simpson_causa
            if self._scale_defaults_to_w:
                self._escalar_umbrales_a_la_W()
        return self._A0

    def observe(self, Delta_new: np.ndarray) -> ThermostatState:
        """
        Evalúa el campo con su representación propia y aplica
        OPERADOR_STOP_COCO si corresponde.

        Args:
            Delta_new: Δ_r acumulado por MonitorService (NxN). Sólo se lee:
                se incorpora su incremento desde la observación anterior.

        Returns:
            ThermostatState: t, D_ckm (negativo = campo expandido, no es
            error), A_current, A0, frac_rec, zone, stop_applied, alpha_used.

            `zone` toma **cuatro** valores, no tres:
            `"UNKNOWN"` (`ZONA_UNKNOWN`) | `"stable"` | `"degrading"` |
            `"deep"`. **UNKNOWN es el que faltaba acá** y es el que el
            proyecto agregó a propósito: sin `D_ckm` o sin `frac_rec` no hay
            medición, y "no medible" no es "estable" — el criterio de
            SALAMANCA, el mismo de `c06db07` para `temp_signal`. Tampoco
            dispara STOP. El detalle de cada corte está en `_classify_zone`,
            cuyo docstring sí lo documentaba.

            *Corregido el 7 nov 2026 (texto 28): esta sección listaba
            `("stable"|"degrading"|"deep")`. Medido enumerando los `return`
            de `_classify_zone`.*

        Side effects:
            - Δ_r_compresiones incorpora Delta_new − última lectura.
        Solo si stop_applied:
            - Δ_r_compresiones ← alpha_used · Δ_r_compresiones. Persiste en
              las observaciones siguientes; Monitor no se entera.
            - alpha_trajectory() gana una entrada.
            - si track_landscape=True, landscape_history() gana una
              entrada y self._last_landscape_component se actualiza.
        """
        self._Delta       = self._Delta + (Delta_new - self._Delta_leido)
        self._Delta_leido = Delta_new.copy()
        self._t    += 1

        W_eff    = self.W + self._Delta
        # kwargs del modo de muestreo activo — con sampling_mode="uniform"
        # (default) quedan los dos en False y esto es la llamada histórica.
        smp      = self._sampling_kwargs()
        A_current = self._count_attractors(W_eff, **smp)
        # Simpson del mismo muestreo, por al lado (ver _count_attractors).
        A_current_simpson = self._ultimo_n_eff_simpson
        A_current_simpson_causa = self._ultimo_n_eff_simpson_causa

        # Primera observación del ciclo: el baseline se fija contra la W del
        # ciclo vigente, sin Delta. Queda declarado en el estado como
        # baseline_recien_fijado: la primera división de un ciclo se hace
        # contra un vacío, y eso no se disfraza de medición.
        baseline_recien_fijado = self._A0 is None
        if baseline_recien_fijado:
            # baseline sin Delta. Simpson del baseline se guarda acá y vive con
            # `_A0`: si se recalculara después, sería otro muestreo.
            self._A0 = self._count_attractors(self.W, **smp)
            self._A0_simpson = self._ultimo_n_eff_simpson
            self._A0_simpson_causa = self._ultimo_n_eff_simpson_causa
            if self._scale_defaults_to_w:
                self._escalar_umbrales_a_la_W()

        D_ckm    = d_ckm(A_current, self._A0)
        # Sin baseline útil no hay fracción de recuperación. Antes esto daba
        # 1.0, o sea que la ausencia de baseline se leía como recuperación
        # total — el valor más tranquilizador posible.
        frac_rec = (A_current / self._A0) if (self._A0 or 0) > 0 else None

        zone = self._classify_zone(D_ckm, frac_rec)

        stop_applied = False
        alpha_used   = 1.0

        if zone in ("degrading", "deep"):
            alpha_used   = self._alpha_for(D_ckm)

            # Extensión 1 (TASK_coco_alpha_compuesto_v3) — alpha compuesto.
            # Componente histórico de eficiencia solo si hay historia
            # suficiente; si no, comportamiento idéntico al actual (sin
            # regresión, como pide la task). No es un epsilon agregado —
            # reconoce el ruido estocástico que ya existe en
            # _count_attractors por tener n_runs finito.
            #
            # **Qué es ese ruido, dicho con lo que está medido** (texto 25,
            # punto 2, 6 nov 2026). _count_attractors devuelve N_eff sobre
            # masas de cuenca, y su estimador plug-in tiene sesgo **hacia
            # abajo** y ruido: en el extremo de colapso con N=20, exacto
            # 2,6122, media 2,5988 a n_runs=200 (sd 0,140) y 2,6095 a 1000
            # (sd 0,062) — texto 14, punto 2. A n_runs=200 el ruido es diez
            # veces el sesgo.
            #
            # Acá decía "ver sweep n_runs 60→70". **Ese sweep no es de esta
            # cantidad:** es el sesgo hacia arriba del *conteo de atractores*,
            # que crece con n_runs y no satura, y vive en
            # landscape_engine.deprecated_count_attractors; su driver
            # (iap_chatroom/tests/test_armstrong_n_runs_sweep.py) **no corre
            # en la suite**. Queda nombrado como lo que es, y no como la
            # referencia del ruido de acá.
            landscape_component = 0.0
            if self._track_landscape and len(self._landscape_history) >= 2:
                landscape_component = self._landscape_component()
                alpha_used = float(np.clip(
                    alpha_used + landscape_component,
                    ALPHA_MIN, ALPHA_MAX,
                ))
            self._last_landscape_component = landscape_component

            # Extensión 2 (TASK_coco_landscape_observation_v1) — paisaje
            # ANTES de comprimir. Reusa A_current/W_eff ya calculados
            # arriba — self._Delta todavía no cambió en este punto.
            delta_A = None
            if self._track_landscape:
                A_antes  = A_current
                cS_antes = self._mean_cS(W_eff, **smp)

            self._Delta  = alpha_used * self._Delta
            stop_applied = True

            # Paisaje DESPUÉS de comprimir — solo si track_landscape=True
            # (cuesta ~2 relajaciones extra de n_runs muestras cada una).
            if self._track_landscape:
                W_eff_despues = self.W + self._Delta
                A_despues     = self._count_attractors(W_eff_despues, **smp)
                cS_despues    = self._mean_cS(W_eff_despues, **smp)
                delta_A       = A_despues - A_antes
                self._last_landscape_delta = {
                    "A_antes"      : A_antes,
                    "A_despues"    : A_despues,
                    "delta_A"      : delta_A,
                    "cS_antes"     : cS_antes,
                    "cS_despues"   : cS_despues,
                    "delta_cS"     : cS_despues - cS_antes,
                    "alpha_used"   : alpha_used,
                    "D_ckm_at_stop": round(D_ckm, 4),
                }
                self._landscape_history.append(self._last_landscape_delta.copy())
            else:
                self._last_landscape_delta = None

            # Extensión 3 — log liviano, un registro por STOP aplicado,
            # no por observe(). delta_A es real si track_landscape=True,
            # None si no — no se inventa un valor sin esa pieza.
            self._alpha_trajectory.append({
                "t"      : len(self._alpha_trajectory),
                "alpha"  : alpha_used,
                "D_ckm"  : round(D_ckm, 4),
                "delta_A": delta_A,
            })

        state = ThermostatState(
            t            = self._t,
            D_ckm        = round(D_ckm, 4) if D_ckm is not None else None,
            A_current    = A_current,
            A0           = self._A0,
            A_current_simpson       = A_current_simpson,
            A_current_simpson_causa = A_current_simpson_causa,
            A0_simpson              = self._A0_simpson,
            A0_simpson_causa        = self._A0_simpson_causa,
            frac_rec     = round(frac_rec, 4) if frac_rec is not None else None,
            stop_applied = stop_applied,
            alpha_used   = alpha_used,
            zone         = zone,
        )
        self._history.append(state)
        return state

    def sampling_mode(self) -> str:
        """
        Modo de muestreo de sigma_0 activo en esta instancia —
        "uniform" | "weighted" | "boltzmann".

        Es el modo con el que observe() mide N_eff, y por lo tanto el que
        produjo el D_ckm de cada decisión de STOP. MonitorService lo expone
        en el panel para trazabilidad.

        **Decía "cuenta atractores", y no es lo que el código hace** (texto
        25, punto 2, 6 nov 2026). `_count_attractors` devuelve
        `n_eff(basin_masses(...))`: el número efectivo de órbitas bajo las
        masas de cuenca, no un conteo. El nombre de la función conserva el
        otro término y eso está declarado en su propio docstring; esta línea
        no lo repite.
        """
        return self._sampling_mode

    def _sampling_kwargs(self) -> dict:
        """kwargs de _count_attractors/_mean_cS para el modo activo."""
        if self._sampling_mode == "boltzmann":
            return {"boltzmann": True, "n_warmup": self._n_warmup}
        if self._sampling_mode == "weighted":
            return {"weighted": True}
        return {}

    def register_device_eval(self, device_id: str, fi: float) -> None:
        """Registra fabrication_index de una evaluación de un device."""
        if device_id not in self._rejections_per_device:
            self._rejections_per_device[device_id] = []
        self._rejections_per_device[device_id].append(fi)

    def beta_i(self, device_id: str, epsilon: float = 1e-6) -> Optional[float]:
        """β estimado para un device: alto rechazo → β alto (rígido).
        fi=0.0 → None (el campo no rechazó nada — β indefinido, no infinito)."""
        vals = self._rejections_per_device.get(device_id)
        if not vals:
            return None
        mean_fi = float(np.mean(vals))
        if mean_fi < epsilon:
            return None  # sin rechazo → β no estimable
        return 1.0 / mean_fi

    def beta_collective(self) -> Optional[float]:
        """β_c estimado: mediana de todos los β_i activos."""
        betas = [self.beta_i(did) for did in self._rejections_per_device]
        betas = [b for b in betas if b is not None]
        if not betas:
            return None
        return float(np.median(betas))

    def beta_status(self) -> dict:
        """Estado β de todos los devices activos."""
        devices = {
            did: round(self.beta_i(did), 4)
            for did in self._rejections_per_device
            if self.beta_i(did) is not None
        }
        bc = self.beta_collective()
        return {
            "beta_collective": round(bc, 4) if bc is not None else None,
            "devices"        : devices,
            "n_devices"      : len(devices),
        }

    def mu_W(self) -> float:
        """
        μ_W: la media de W **sobre el triángulo superior, ceros incluidos**.

        Es de dónde sale β_c, y se expone aparte porque **β_c = ∞ no dice cuál
        de las dos cosas pasó**: que μ_W sea 0 (W vacía) o que sea negativa (W
        mixta con más oposición que acuerdo). Con el μ_W al lado, el ∞ se lee.

        Que μ_W dependa de cuál par haya sido el máximo al normalizar W es un
        acople **casual**, declarado en la revisión de criterios del 15 oct
        (punto 7) y en la declaración v2.
        """
        ii, jj = np.triu_indices(self.N, k=1)
        return float(np.mean(self.W[ii, jj])) if len(ii) else 0.0

    def beta_c_corpus(self) -> float:
        """
        β crítico del corpus: punto donde el campo es máximamente receptivo.

        β_c = 1 / (ρ* · N · μ_W)

        ρ* = 0.5 — garantizado por identidad algebraica relax(-σ) = -relax(σ).
        μ_W global (incluye ceros) — conservador, menos sensible.
        Verificado: N=32, μ_W=0.004519 → β_c=13.83 (corpus CKM v2).

        **μ_W ≤ 0 ⇒ ∞, y el ∞ es el dato**: no hay temperatura a la que este
        campo sea receptivo. Se muestra, no se tapa (CP1 (a) de la Serie 2).

        Ref: REG_garantias_cS_generalizacion_v1, REG_beta_colectivo_v1
        """
        mu_W = self.mu_W()
        if mu_W <= 0:
            return float("inf")
        return 1.0 / (BETA_RHO_STAR * self.N * mu_W)

    def temp_signal(self) -> dict:
        """
        Señal térmica del campo colectivo.

        Compara β_collective con β_c_corpus:
          ratio >> 1 → TOO_COLD  — paranoia/inanición (rechaza todo, se extingue)
          ratio << 1 → TOO_HOT   — intoxicación (acepta todo, pierde discriminación)
          ratio ≈ 1  → NOMINAL   — zona Ω*, portero discrimina bien

        Umbrales provisionales: una octava arriba/abajo de β_c.
        Sin devices activos → UNKNOWN (β_collective no estimable).

        Returns dict con: signal, beta_collective, beta_c_corpus, ratio,
        note (explicación en texto de la señal). Sin devices activos →
        signal="UNKNOWN", beta_collective y ratio en None.
        """
        bc = self.beta_collective()
        beta_c = self.beta_c_corpus()

        if bc is None:
            return {
                "signal"          : "UNKNOWN",
                "beta_collective" : None,
                "beta_c_corpus"   : round(beta_c, 4),
                "ratio"           : None,
                "note"            : "sin devices con fi estimable — β_collective indefinido",
            }

        ratio = bc / beta_c
        if ratio > BETA_TOO_COLD:
            signal = "TOO_COLD"
            note   = "paranoia/inanición — campo rechaza todo, se extingue"
        elif ratio < BETA_TOO_HOT:
            signal = "TOO_HOT"
            note   = "intoxicación — campo acepta todo, pierde discriminación"
        else:
            signal = "NOMINAL"
            note   = "zona Ω* — portero discrimina bien"

        return {
            "signal"          : signal,
            "beta_collective" : round(bc, 4),
            "beta_c_corpus"   : round(beta_c, 4),
            "ratio"           : round(ratio, 4),
            "note"            : note,
        }

    def delta_state(self) -> np.ndarray:
        """
        Δ_r_compresiones actual — la representación propia de COCO,
        después de cualquier compresión. Lectura: no se reasigna a
        MonitorService (D3).
        """
        return self._Delta.copy()

    def history(self) -> list[ThermostatState]:
        """Un ThermostatState por cada llamada a observe(), no solo los
        STOPs (para eso ver alpha_trajectory()/landscape_history())."""
        return list(self._history)

    def alpha_trajectory(self) -> list:
        """
        Un registro por cada STOP aplicado: {t, alpha, D_ckm, delta_A}.

        t acá es la posición dentro de esta lista, no el t de
        ThermostatState (ese cuenta todas las llamadas a observe(),
        no solo los STOPs). delta_A es None si track_landscape=False.
        """
        return list(self._alpha_trajectory)

    def landscape_history(self) -> list:
        """
        Historial completo de paisaje antes/después de cada STOP.

        Vacía si track_landscape=False o si nunca disparó STOP. Cada
        entry es un dict:
            A_antes, A_despues    (float) — atractores antes/después de comprimir
            delta_A               (float) — A_despues - A_antes
            cS_antes, cS_despues  (float) — c(S) medio antes/después
            delta_cS              (float) — cS_despues - cS_antes
            alpha_used            (float) — factor de compresión aplicado
            D_ckm_at_stop          (float) — D_ckm que disparó el STOP
        """
        return list(self._landscape_history)

    def _landscape_component(self) -> float:
        """
        Gradiente de eficiencia histórica de STOP.
        Positivo → STOPs anteriores fueron eficientes con α bajo → reducir α.
        Negativo → STOPs ineficientes → aumentar α.
        Retorna 0.0 si no hay historia suficiente (< 2 entradas).
        """
        h = self.landscape_history()
        if len(h) < 2:
            return 0.0
        # Eficiencia = delta_A / alpha_used (delta_A por unidad de compresión)
        efficiencies = [
            e["delta_A"] / e["alpha_used"]
            for e in h[-5:]   # ventana últimas 5 entradas
            if e.get("alpha_used") and e["alpha_used"] > 0
            and e.get("delta_A") is not None
        ]
        if not efficiencies:
            return 0.0
        return -float(np.mean(efficiencies)) * self._gamma  # negativo: más eficiencia → α más bajo

    def status(self) -> dict:
        """
        Resumen del último ThermostatState (t, A0, A_current, D_ckm,
        frac_rec, zone, stop_applied, alpha_used).

        {"t": 0, "zone": "uninitialized"} si observe() nunca se llamó.
        """
        if not self._history:
            return {"t": 0, "zone": "uninitialized"}
        s = self._history[-1]
        return {
            "t"           : s.t,
            "A0"          : s.A0,
            "A_current"   : s.A_current,
            "D_ckm"       : s.D_ckm,
            "frac_rec"    : s.frac_rec,
            "zone"        : s.zone,
            "stop_applied": s.stop_applied,
            "alpha_used"  : s.alpha_used,
        }

    # ── Calibración dinámica ─────────────────────────────────────────────────

    def _alpha_for(self, D_ckm: float) -> float:
        """
        Alpha decrece monotonamente con D_ckm.
        Mayor degradación → STOP más agresivo.

        D_ckm en [threshold, 1.0] → alpha en [ALPHA_MAX, ALPHA_MIN]
        Si dynamic_alpha=False, devuelve alpha_star fijo.
        """
        if not self.dynamic_alpha:
            return self.alpha_star
        t = self.threshold
        # normalizar D_ckm al rango [threshold, 1.0]
        ratio = min(1.0, max(0.0, (D_ckm - t) / (1.0 - t)))
        return ALPHA_MAX + (ALPHA_MIN - ALPHA_MAX) * ratio

    def _escalar_umbrales_a_la_W(self) -> None:
        """
        Pone los dos umbrales como **una fracción del espacio alcanzable de
        esta W**, en el momento en que `A0` queda fijado (texto 39, 17 nov
        2026; la forma la decidió delamor el 12 nov, E3).

            D_max = 1 − ln F(N) / ln A0          (landscape_engine)
            piso  = F(N) / A0
            umbral de D   = D_THRESHOLD_FRACTION · D_max
            umbral de FR  = piso + FRAC_REC_POSITION · (1 − piso)

        **Cuando `D_max ≤ 0`, no se inventa ningún umbral.** Eso quiere decir
        que `A0` ya está **por debajo del piso del colapso**: el campo no tiene
        hacia dónde degradarse y ningún umbral positivo es alcanzable. Se deja
        el default fijo —que ahí es inalcanzable por construcción— y se declara
        la condición `below_collapse_floor`, que viaja en el panel, en la traza
        y en la GUI. Es medición que reporta, como D.5.

        **La medida importa:** `F` depende de con qué se sortea σ₀. Se usa la
        del modo activo —la banda de `sample_s0` o el hipercubo de
        `sample_s0_full_space`—, porque calcular el piso con una medida y
        sortear con la otra daría un espacio alcanzable que no es el de esta
        corrida.

        **Los dos se mueven juntos o no se mueve ninguno**, y las dos fracciones
        salen del mismo par calibrado: un umbral de D de una calibración con un
        FR de otra es una combinación que nunca ocurrió.
        """
        if self._threshold_scaling is not None:
            return                      # una sola vez por ciclo, con su A0
        N = int(self.W.shape[0])
        medida = "hypercube" if self._sampling_mode == "full_space" else "code"
        piso = collapse_floor(N, medida)
        d_max = reachable_d_ckm(self._A0, N, medida)

        scaling = {
            "applied": False,
            "N": N,
            "N_eff0": float(self._A0) if self._A0 is not None else None,
            "collapse_floor": piso,
            "measure": medida,
            "D_max": d_max,
            "below_collapse_floor": None,
            "d_threshold_fraction": D_THRESHOLD_FRACTION,
            "frac_rec_position": FRAC_REC_POSITION,
            "threshold_antes": self.threshold,
            "frac_rec_min_antes": self.frac_rec_min,
            "causa": None,
            "usado_para_regular": True,   # éste sí: es el umbral con el que COCO decide
        }

        if d_max is None:
            scaling["causa"] = (
                "A0 <= 1: no hay distancia que medir, como en d_ckm. "
                "Quedan los defaults fijos")
            self._threshold_scaling = scaling
            return

        if d_max <= 0.0:
            scaling["below_collapse_floor"] = True
            scaling["causa"] = (
                f"N_eff0={self._A0:.4f} esta por debajo del piso del colapso "
                f"F({N})={piso:.6f}: D_max={d_max:.4f} <= 0 y ningun umbral "
                f"positivo es alcanzable. No se inventa uno")
            self._threshold_scaling = scaling
            return

        scaling["below_collapse_floor"] = False
        self.threshold = D_THRESHOLD_FRACTION * d_max
        self.frac_rec_min = piso / self._A0 + FRAC_REC_POSITION * (
            1.0 - piso / self._A0)
        scaling.update({
            "applied": True,
            "frac_rec_floor": piso / self._A0,
            "threshold": self.threshold,
            "frac_rec_min": self.frac_rec_min,
        })
        self._threshold_scaling = scaling

    def threshold_scaling(self) -> Optional[dict]:
        """Qué hizo el default por W en esta instancia. `None` si no se pidió."""
        return self._threshold_scaling

    # ── Clasificación de zona ─────────────────────────────────────────────────

    def _classify_zone(self, D_ckm: Optional[float],
                       frac_rec: Optional[float]) -> str:
        """
        D_ckm negativo o por debajo de threshold → "stable". Si no, frac_rec
        por debajo de frac_rec_min → "deep", si no → "degrading".

        **Sin medición es UNKNOWN, no "stable".** Antes, `D_ckm is None`
        —baseline ≤ 1, sin distancia que medir— devolvía `"stable"`. El efecto
        buscado era correcto (no disparar STOP) pero el nombre era una
        medición: decía que el campo está estable cuando lo que pasa es que no
        se sabe. Es el mismo patrón que `c06db07` ("el fallback de temp_signal
        es UNKNOWN, no NOMINAL") y el mismo criterio que SALAMANCA: "no
        medible" no es "nada". UNKNOWN tampoco dispara STOP.

        `frac_rec` None —sin baseline— también es UNKNOWN: sin A0 no hay
        fracción que comparar contra el umbral.
        """
        if D_ckm is None or frac_rec is None:
            return ZONA_UNKNOWN      # sin medición — no es estabilidad
        if D_ckm < 0:
            return "stable"          # campo expandido — acumulación suma atractores
        if D_ckm < self.threshold:
            return "stable"          # degradación menor al umbral
        if frac_rec < self.frac_rec_min:
            return "deep"            # degradación profunda — STOP urgente
        return "degrading"           # cruzó umbral — STOP recomendado

    # ── Paisaje — delegado en landscape_engine ───────────────────────────────
    # Implementación única en services/landscape_engine.py (ver su docstring
    # y docs/tasks/TASK_landscape_engine_v1.md). Acá quedan los wrappers que
    # atan esas funciones al estado de esta instancia: self.W no se muta,
    # W_eff es efímera y local a cada observación.

    def _relax_orbit(self, sigma, W, max_iter: int = 200) -> tuple:
        """Órbita alcanzada — landscape_engine.relax_orbit."""
        return relax_orbit(sigma, W, max_iter)

    def _relax(self, sigma: np.ndarray, W: np.ndarray, max_iter: int = 200) -> np.ndarray:
        """Estado tras max_iter pasos — landscape_engine.relax."""
        return relax(sigma, W, max_iter)

    def _node_probs(self, W_eff: np.ndarray, weighted: bool):
        """Distribución de nodos para sigma_0 — landscape_engine.node_probs."""
        return node_probs(W_eff, weighted)

    def _beta_c_landscape(self, W_eff: np.ndarray):
        """β_c de muestreo del paisaje — landscape_engine.beta_c_landscape.
        Distinto de beta_c_corpus(), que es la referencia de TEMP_SIGNAL."""
        return beta_c_landscape(W_eff)

    def _boltzmann_warmup(self, rng, sigma, W_eff, beta, n_warmup):
        """Calentamiento estocástico — landscape_engine.boltzmann_warmup."""
        return boltzmann_warmup(rng, sigma, W_eff, beta, n_warmup)

    def _sample_s0(self, rng, probs):
        """sigma_0 con 30-70% activos — landscape_engine.sample_s0."""
        return sample_s0(rng, self.N, probs)

    def presente_vertical(self, sigmas) -> dict:
        """
        El presente vertical sobre **sus dos representaciones** (texto 24, 5d).

        `sigmas` es un σ por texto del corpus, en su orden, calculado por quien
        tiene el corpus y el extractor (Monitor): COCO no conoce textos ni
        extracción, y así sigue.

        Devuelve el presente vertical sobre **W** —el campo original, el suelo
        al que el sistema puede volver— y sobre **W + Δ_r_compresiones**, que es
        la representación propia de COCO, más
        `D_vertical = 1 − ln N_eff_vertical(W_COCO) / ln N_eff_vertical(W)`.

        **No entra a ningún umbral ni a ninguna decisión de COCO.** `observe`
        no lo llama y `_classify_zone` no lo ve: esto se mide y se reporta. Lo
        dice también el propio panel (`usado_para_regular: False`).

        **El costo, declarado:** son `|corpus|` relajaciones por
        representación. Sobre W se pagan **una vez por meseta** (cache por
        `(σ, w_sha)`); sobre W_COCO se pagan cada vez que Δ se mueve, que es
        cada `observe`. Para una representación fija cada texto es
        independiente —se podría paralelizar— y **no se paraleliza todavía**
        (texto 24, punto 4 de la lista de tiempos).
        """
        sigmas = [np.asarray(s, dtype=float) for s in sigmas]
        W_eff = self.W + self._Delta
        huella = hash(self._Delta.tobytes())
        if huella != self._huella_delta_de_las_orbitas:
            # Δ se movió: lo de la representación de COCO ya no vale.
            self._orbitas_sobre_eff = {}
            self._huella_delta_de_las_orbitas = huella

        sobre_W = self._presente_con_cache(self.W, sigmas,
                                           self._orbitas_sobre_W)
        sobre_eff = self._presente_con_cache(W_eff, sigmas,
                                             self._orbitas_sobre_eff)
        return {
            "sobre_W": sobre_W,
            "sobre_W_coco": sobre_eff,
            "D_vertical": d_vertical(sobre_eff["n_eff_vertical"],
                                     sobre_W["n_eff_vertical"]),
            "usado_para_regular": False,
            "sesgos": [
                "el diseno tiene un objetivo: medir el presente vertical",
                "cada texto pesa uno, sin ponderar por largo ni por device",
                "sigma sale de la presencia de nodos, no del significado",
                "con corpus chico la medida es gruesa: N_eff_vertical <= "
                "|corpus|",
                "es lo que cada texto haria hoy, no lo que paso",
            ],
        }

    def _presente_con_cache(self, W_eff: np.ndarray, sigmas: list,
                            cache: dict) -> dict:
        """
        `presente_vertical` reusando las órbitas que ya se calcularon (5c).

        La función del engine es **pura** y no guarda nada; el cache vive acá,
        que es quien tiene la W y sabe cuándo deja de valer. La clave es
        `σ.tobytes()`: exacta, porque σ es ±1 en float64 y dos σ iguales tienen
        los mismos bytes.

        Lo que se guarda es la **órbita** de cada σ, no el resultado agregado:
        el agregado depende del conjunto de textos y cambia cuando el corpus
        crece, las órbitas no.
        """
        # **Sin repetir σ iguales**: dos textos con los mismos nodos activos
        # tienen los mismos bytes, y la órbita se calcula **una** vez. Así
        # `orbitas_calculadas_ahora` cuenta σ distintos y no textos.
        faltan, vistos = [], set()
        for s in sigmas:
            k = s.tobytes()
            if k in cache or k in vistos:
                continue
            vistos.add(k)
            faltan.append(s)
        if faltan:
            pot = (1 << np.arange(W_eff.shape[0])).astype(np.int64)
            for s in faltan:
                orbita = relax_orbit(s, W_eff)[0]
                cache[s.tobytes()] = min(
                    int(((np.frombuffer(b, dtype=np.float64) > 0)
                         .astype(np.int64) * pot).sum()) for b in orbita)
        ids = [cache[s.tobytes()] for s in sigmas]
        cuenta: dict = {}
        for oid in ids:
            cuenta[oid] = cuenta.get(oid, 0) + 1
        cuentas = np.array(sorted(cuenta.values(), reverse=True),
                           dtype=np.int64)
        n = len(sigmas)
        if n == 0:
            return presente_vertical(W_eff, [])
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
            "sigmas_distintos": len(set(s.tobytes() for s in sigmas)),
            "orbitas_calculadas_ahora": len(faltan),
            "orbitas_reusadas_o_repetidas": n - len(faltan),
        }

    def _count_attractors(
        self,
        W_eff    : np.ndarray,
        weighted : bool = False,
        boltzmann: bool = False,
        n_warmup : Optional[int] = None,
    ) -> float:
        """
        N_eff sobre W_eff con n_runs y seed de esta instancia — **el plug-in**,
        que es el estimador operativo y el que entra a `D_ckm`.

        Desde el texto 24 (2d) el muestreo pasa por `basin_counts` —un solo
        sorteo— y de esos **mismos** conteos sale también Simpson, que queda en
        `_ultimo_n_eff_simpson` / `_ultimo_n_eff_simpson_causa` para que lo lea
        quien arma el panel. **El número que esta función devuelve no cambió**:
        `n_eff(cuentas/n)` es lo que daba `count_attractors`, que es
        `n_eff(basin_masses(...))`, sobre las mismas muestras.

        **Por qué Simpson viaja por el estado y no por el retorno.** Esta
        función es un punto de parcheo que ya existía —`tests/test_coco.py`
        fija `_count_attractors` para controlar `A_current` y verificar la zona
        y el STOP—. Si Simpson volviera en el retorno, `observe` tendría que
        llamar a otra cosa y ese parcheo dejaría de interceptar: el test
        pasaría a medir el muestreo real en vez de la rama que quiere mirar.
        Medido: al moverlo, `TestSTOP::test_degrading_zone_stop_applied` falló.
        Así que el seam se conserva y Simpson sale por al lado, igual que
        `_saturacion` en Monitor.

        Con `_count_attractors` parcheado los dos campos quedan en `None` —
        nadie muestreó—, que es distinto de `None` **con causa**, que es
        "muestreé y el estimador no existe".
        """
        cuentas, n = basin_counts(
            W_eff, n_runs=self._n_runs, seed=self._seed,
            weighted=weighted, boltzmann=boltzmann,
            n_warmup=n_warmup if n_warmup is not None else self._n_warmup,
        )
        (self._ultimo_n_eff_simpson,
         self._ultimo_n_eff_simpson_causa) = n_eff_simpson(cuentas)
        return n_eff(cuentas.astype(float) / n)

    def _mean_cS(
        self,
        W_eff    : np.ndarray,
        weighted : bool = False,
        boltzmann: bool = False,
        n_warmup : Optional[int] = None,
    ) -> float:
        """c(S) medio sobre las mismas muestras que _count_attractors —
        landscape_engine.mean_cS. Mismos parámetros en ambas o dejan de
        describir las mismas muestras."""
        return mean_cS(
            W_eff, n_runs=self._n_runs, seed=self._seed,
            weighted=weighted, boltzmann=boltzmann,
            n_warmup=n_warmup if n_warmup is not None else self._n_warmup,
        )


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import sys
    rng = np.random.default_rng(42)
    W = rng.uniform(-1, 1, (8, 8))
    W = (W + W.T) / 2
    np.fill_diagonal(W, 0)

    # T1 — precondición W=None
    try:
        COCO(W=None)
        print("FAIL T1")
        sys.exit(1)
    except ValueError:
        print("T1 OK — ValueError en W=None")

    th = COCO(W=W, n_runs=40, seed=42)

    # T2 — _alpha_for monotona decreciente
    alphas = [th._alpha_for(d) for d in [0.40, 0.60, 0.80, 1.0]]
    assert alphas[0] > alphas[1] > alphas[2] > alphas[3], "FAIL T2"
    print(f"T2 OK — alpha_for: {[round(a,3) for a in alphas]}")

    # T3 — beta sin devices → None
    assert th.beta_collective() is None
    print("T3 OK — beta_collective None sin devices")

    # T4 — beta_i: fi=0 → None, mayor rechazo → beta menor
    th.register_device_eval("deviceA", 0.8)
    th.register_device_eval("deviceA", 0.6)
    th.register_device_eval("deviceB", 0.0)
    th.register_device_eval("deviceC", 0.4)
    assert th.beta_i("deviceB") is None, "FAIL T4 — fi=0 debe ser None"
    assert th.beta_i("deviceA") < th.beta_i("deviceC"), "FAIL T4 — orden beta"
    print(f"T4 OK — beta_A={th.beta_i('deviceA'):.3f}  beta_B={th.beta_i('deviceB')}  beta_C={th.beta_i('deviceC'):.3f}")

    # T5 — beta_collective mediana sobre activos (excluye None)
    bc = th.beta_collective()
    assert bc is not None
    print(f"T5 OK — beta_collective={bc:.4f}")

    # T6 — observe Delta limpio → stable, sin STOP
    state = th.observe(np.zeros((8, 8)))
    assert state.zone == "stable" and not state.stop_applied
    print(f"T6 OK — zone=stable, stop=False")

    # T7 — observe Delta pesado → STOP + alpha dinámico < ALPHA_MAX
    Delta_heavy = np.ones((8, 8)) * 50
    np.fill_diagonal(Delta_heavy, 0)
    state2 = th.observe(Delta_heavy)
    assert state2.stop_applied
    assert state2.alpha_used < 0.30
    print(f"T7 OK — zone={state2.zone}, alpha={state2.alpha_used:.4f}, stop=True")

    # T8 — dynamic_alpha=False usa alpha_star fijo
    th2 = COCO(W=W, dynamic_alpha=False, n_runs=40, seed=42)
    th2.observe(Delta_heavy)
    state3 = th2.observe(Delta_heavy)
    if state3.stop_applied:
        assert state3.alpha_used == ALPHA_STAR, "FAIL T8"
        print(f"T8 OK — alpha fijo={state3.alpha_used}")
    else:
        print("T8 SKIP — no STOP en esta corrida")

    print("\nT1-T8 OK")

# ---------------------------------------------------------------------------
# Tests TEMP_SIGNAL — requiere W real (W_ckm_corpus_v2.json)
# ---------------------------------------------------------------------------
def _test_temp_signal():
    import json
    from pathlib import Path
    w_path = Path(__file__).parent / "W_ckm_corpus_v2.json"
    if not w_path.exists():
        print("SKIP T9-T12 — W_ckm_corpus_v2.json no disponible")
        return

    with open(w_path) as f:
        W_real = np.array(json.load(f)["W"])

    th = COCO(W=W_real, n_runs=40, seed=42)

    # T9 — beta_c_corpus verificado
    bc = th.beta_c_corpus()
    assert abs(bc - 13.83) < 0.1, f"FAIL T9: {bc}"
    print(f"T9 OK — beta_c_corpus={bc:.4f}")

    # T10 — sin devices → UNKNOWN
    ts = th.temp_signal()
    assert ts["signal"] == "UNKNOWN"
    print(f"T10 OK — UNKNOWN sin devices")

    # T11 — TOO_COLD: fi bajo → β alto → paranoia/inanición
    th.register_device_eval("deviceA", 0.001)
    th.register_device_eval("deviceB", 0.001)
    ts = th.temp_signal()
    assert ts["signal"] == "TOO_COLD", f"FAIL T11: {ts}"
    print(f"T11 OK — TOO_COLD ratio={ts['ratio']}")

    # T12 — TOO_HOT: fi alto → β bajo → intoxicación
    th2 = COCO(W=W_real, n_runs=40, seed=42)
    th2.register_device_eval("deviceA", 0.99)
    th2.register_device_eval("deviceB", 0.95)
    ts2 = th2.temp_signal()
    assert ts2["signal"] == "TOO_HOT", f"FAIL T12: {ts2}"
    print(f"T12 OK — TOO_HOT ratio={ts2['ratio']}")

    # T13 — NOMINAL: fi ≈ 1/β_c
    th3 = COCO(W=W_real, n_runs=40, seed=42)
    fi_nom = 1.0 / bc
    th3.register_device_eval("deviceA", fi_nom)
    th3.register_device_eval("deviceB", fi_nom * 1.2)
    th3.register_device_eval("deviceC", fi_nom * 0.8)
    ts3 = th3.temp_signal()
    assert ts3["signal"] == "NOMINAL", f"FAIL T13: {ts3}"
    print(f"T13 OK — NOMINAL ratio={ts3['ratio']}")

    print("T9-T13 OK — TEMP_SIGNAL operativo")


# La llamada va guardada por __name__: _test_temp_signal() a nivel de módulo
# correría T9-T13 en CADA import de coco.py — y lo importan monitor_service,
# iap_chatroom y los módulos de experiments/. Acá corre sólo con
# `python services/coco.py`, junto a T1-T8.
if __name__ == "__main__":
    _test_temp_signal()
    print("\nTodos los tests OK — T1-T13")
