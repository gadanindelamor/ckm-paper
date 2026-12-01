"""
monitor_service.py — Collective MonitorService

Stateful. Evalúa prompts contra el corpus acumulado.
Mide fabricación: lo que σ_prompt declaró y el campo no sostuvo.

Δ_r acumula la metabolización del campo: pares (i,j) que σ_prompt declaró
activos y **la órbita entera** no sostuvo. Quedan adentro, como deformación
en W_eff — no salen del campo. DEFS v12 §9, PROPUESTA v5 D4.

  **Cuáles son, exactamente** (decisión de delamor, 8 oct 2026, CP3 punto
  1(a)): los **expulsados** de `landscape_engine.pares_por_orbita`, los que
  caen en **todas** las fases de la órbita. Un par cae en una fase si alguno
  de sus dos nodos quedó en −1 en esa fase. Por cada par expulsado,
  `Δ_r[i,j] += 1` y `Δ_r[j,i] += 1` — simétrico, y por evaluación.

  **Lo que ya NO entra** es `_rejected_pairs`, que mira **una sola** fase:
  la que cayó en `max_iter`. Se sigue calculando porque el panel lo reporta
  como `rechazados` y es la traza comparable con los 80 paneles históricos,
  pero no toca Δ_r. En un punto fijo las dos cosas coinciden (hay una sola
  fase); con período > 1, no. Los nombres `_rejected_pairs` y
  `panel["rechazados"]` se conservan: son claves de JSONLs históricos.

  **Hay un segundo acumulador:** `Δ_r_torsion`, con los pares de **torsión**
  —los que caen en algunas fases y no en otras, que es la marca del período
  2—. Monitor es el único escritor de los dos, y **la torsión no entra a
  W_eff**: `_combine_W_Delta` recibe `Δ_r`, nunca `Δ_r_torsion`.

  *Corregido el 7 nov 2026 (texto 28). Este párrafo describía la regla
  anterior al CP3 —"la relajación no sostuvo", que es `_rejected_pairs`— y
  no nombraba `Δ_r_torsion`. El código estaba bien desde el 8 oct y sus
  comentarios al día desde el texto 25; el que no se había movido era este
  docstring.*

σ_prompt sale del mismo analizador que construye W (NodeExtractor, una sola
rama — 7bf485b), y desde el 18 oct del **mismo objeto**: Monitor usa
`corpus.extractor` en vez de construir uno con los defaults. Δ_r y A0 se
descartan en cualquier reconstrucción de W (D2).

Rango de W (heredado de CorpusService): W ∈ [−1, +1]. `_rebuild()` calcula
(pos_counts − neg_counts) / max|·|, y rutea a neg_counts los textos con
marcador de oposición. c(S) es informativo cuando hay tensión estructural,
que es justamente lo que codifican los pesos negativos.

COCO (thermostat) es opcional — `thermostat=None` por defecto. Sin él no
hay compresión de Δ_r, ni β, ni temp_signal, y `panel["thermostat"]` es
None; el resto del panel se emite igual. Con él, COCO lee Δ_r y comprime
su propia representación (Δ_r_compresiones); Δ_r no recibe nada de COCO
(D3, ver evaluate()).

**De dónde sale la vara de COCO** (D4 de `TASK_calibrate_en_el_build_v2`, 27 oct
2026). Monitor **no guarda** umbrales propios: los deriva en cada nacimiento del
lugar de la calibración en el estado (`CKMlandscapeConfig.calibracion`), con
`_vara_del_coco`, y cada uno sale como `Threshold` de `ckm_trust_rule` —
`MEASURED` si el registro es de **esta** W y dio número, `DECLARED` con el
default de `coco.py` y su causa si no—. Nunca los números de otra W. Antes
vivían acá, en `_coco_thresholds`, y un registro que no separaba no los
limpiaba: el panel decía `calibrate` con los números de la W vieja.

**Lo que cada evaluación deja escrito** es la línea de `_persist` en
`monitor_trajectory.jsonl`, y desde el 7 nov 2026 (texto 27, punto 2) además
del panel lleva **cuánto tardó**: `evaluation_seconds` para la evaluación
entera y `coco_seconds` para los tramos de COCO. COCO no tiene archivo
propio: lo suyo siempre vivió en esta línea. El detalle de qué mide cada
clave, con qué reloj y por qué se llaman así, está en `_persist`.

Este docstring describe lo que el código no dice de sí mismo. La firma del
constructor, el cuerpo de evaluate() y la escala de _combine_W_Delta viven
en el código, y ahí se leen — copiarlos acá crea una rama que se congela
sin señal de estar desactualizada.
"""

from __future__ import annotations
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

import numpy as np

from node_extractor import NodeExtractorService
from corpus_service  import CorpusService
from coco import (COCO, ThermostatState, BETA_RHO_STAR,
                  D_CKM_THRESHOLD, FRAC_REC_MIN)
from calibrate import CALIBRADO
from ckm_trust_rule import DECLARED, MEASURED, Threshold
from ckm_landscape_config import (CAUSA_BOOTSTRAP, CKMlandscapeConfig,
                                  ESTIMADOR_N_EFF_DEFAULT,
                                  N_RUNS_DEFAULT, SEED_DEFAULT)
from landscape_engine import (
    fases_de_orbita,
    pares_por_orbita,
    d_ckm,
    D_CKM_FORMA,
    beta_c_landscape,
    boltzmann_warmup,
    basin_counts,
    basin_masses,
    basin_distance,
    basin_orbits,
    count_attractors,
    d_masa_cuencas,
    n_eff,
    n_eff_simpson,
    node_probs,
    presente_vertical_por_autor,
    relax,
    relax_orbit,
    sample_s0,
    top_k_mass,
)
# ── las métricas que entran el 17 nov 2026 (TASK_metrics_integration_v1) ──
# Todas **reportan** y ninguna regula: viajan con `usado_para_regular: False`.
from analytics import attractor_stats, orbit_node_weights, perfect_oppositions
from cluster_frontier_density import (
    copresence_cluster_coercivity,
    spectral_cut_coercivity,
)
from trace_ip import trace_ip
from field_diagnostics import (
    exactness_diagnostics,
    frustration_index,
    marginal_cv,
    negative_weight_fraction,
    spectrum,
)

try:
    from behavior_graph import BehaviorGraph as _BehaviorGraph
    _HAS_G = True
except ImportError:
    _HAS_G = False


def _origen_del_umbral(medidos: int, scaling: Optional[dict]) -> str:
    """
    De dónde salió el umbral con el que COCO decide, en una palabra.

    Lo pide el texto 41 (17 nov 2026): las constantes de `coco.py` quedan como
    valor de arranque **siempre que la traza diga, en cada evaluación, de dónde
    salió el umbral**. Sin eso, tres orígenes distintos se leerían como el
    mismo número.
    """
    if medidos == 2:
        return "calibrate"
    if scaling and scaling.get("applied"):
        return "default_por_W"
    return "valor_de_arranque"


class MonitorService:

    def __init__(
        self,
        corpus          : CorpusService,
        storage_path    : str = "monitor_trajectory.jsonl",
        n_runs_attractors: Optional[int] = None,
        thermostat      : Optional[COCO] = None,
        coco_config     : Optional[dict] = None,
        behavior_graph  : Optional[object] = None,   # BehaviorGraph | None
        count_seed      : Optional[int] = None,
        sampling_mode   : str = "uniform",
        n_warmup        : Optional[int] = None,
        landscape_config: Optional[CKMlandscapeConfig] = None,
    ):
        """
        count_seed / sampling_mode / n_warmup gobiernan el muestreo de
        sigma_0 en _count_attractors(). Ver TASK_monitor_service_
        unificar_rutinas_v1.md: la equivalencia con COCO(seed=0) fue
        verificada exacta antes de unificar.

        **n_runs_attractors y count_seed: `None` por default, y `None` quiere
        decir "lo lee de la Config"** (27 oct 2026, texto 13 1b/1c). Son el
        mismo concepto que el `n_runs` y la `seed` de COCO y de la copia de W de
        `calibrate` —el mismo argumento de la misma función,
        `landscape_engine.count_attractors`—, así que hay **un solo lugar**
        donde viven: `CKMlandscapeConfig`, leída por `sampling_for("monitor")`.
        Dejaron de tener default de función: ya no coinciden con los otros dos
        por casualidad de valor.

        Pasarlos explícitos sigue siendo posible y es **la excepción de 1c**: un
        valor propio de este caso. Entonces Monitor lo **declara en la Config**
        —con el sitio de construcción como `declared_by`— y queda a la vista en
        `panel()` y en la traza. Sin Config no hay dónde declararlo, y el valor
        cae en `N_RUNS_DEFAULT` / `SEED_DEFAULT`, que son los mismos del lugar
        único: no se agrega ningún default nuevo.

        Qué muestrea: `n_runs_attractors` son las muestras de sigma_0 para
        contar atractores (D_ckm) y masas de cuenca (N_eff). **El valor del
        lugar único es `N_RUNS_DEFAULT = 200`** (decisión de delamor, texto 13
        punto 1), y es el que rige salvo valor propio declarado. El conteo de
        A no satura con ningún n_runs. El panel lleva "saturacion" para cuando
        N_eff tampoco converge. TASK_n_runs_panel_saturacion_v1.

        *Corregido el 7 nov 2026 (texto 28): acá decía "el 1000 del lugar
        único". El lugar único dice 200 desde el texto 13. La medición que
        acompañaba al 1000 —en casos IAP N_eff converge ahí, ±2% de 5000, y
        con 50 quedaba 5–20% bajo— sigue siendo una medición cierta de
        entonces, pero no describe el default de hoy, así que se cita como lo
        que es y no como el valor vigente.*

        landscape_config: config del instrumento, ya construida por quien
        arma el run — Monitor no decide calibración. Es la config del
        contador de Monitor, no la de COCO.

        **Monitor abre los ciclos (D4).** Cuando W cambia,
        _invalidar_si_W_cambio llama a config.abrir_ciclo con la misma causa
        que devuelve, en el mismo bloque donde descarta Δ_r y A0. Ningún otro
        servicio lo llama, y Monitor ya no detecta el cambio de ciclo por su
        cuenta: lo detecta una vez y lo escribe en la config (I2).

        El único otro `abrir_ciclo` del repo es el de la propia Config
        abriendo el ciclo `bootstrap` en su fábrica
        (`CKMlandscapeConfig.create`), que no es otro servicio sino su
        construcción. Verificado por grep el 7 nov 2026.

        *Se cita el **nombre** y no el número de línea: la primera versión de
        esta nota decía `ckm_landscape_config.py:619`, y ese mismo día una
        corrección de docstring en ese módulo corrió las líneas y la dejó
        apuntando a una en blanco. Una referencia por línea se pudre sin que
        nada avise — y esta misma revisión las pudre.*

        Esto cierra el gap D7: la config ya no se queda atrás tras un
        rebuild, porque gana un ciclo en vez de quedar vieja. El panel lleva
        config.panel() —identidad, declarado y ciclo vigente, sin la
        historia (I7)—, no la config completa.

        Ver docs/tasks/TASK_CKMlandscapeConfig_v3.md y
        docs/tasks/TASK_landscape_config_en_runs_v1.md.
        """
        self.corpus    = corpus
        self._storage  = Path(storage_path)
        # **El extractor es el del corpus, no uno propio** (CP1 (c) de la
        # Serie 2). Acá había `NodeExtractorService()` con los defaults: σ y W
        # coincidían **por default**, no por construcción, y el canal vivo
        # llegó a construir el corpus con `top_k=32` mientras esto evaluaba
        # con 20. Con el mismo objeto, no hay dos tokenizaciones posibles.
        self._extractor = corpus.extractor
        # ── COCO: configuración, no instancia (D4 + §1 de
        # TASK_monitor_coco_ciclo_orbita_v2) ─────────────────────────────────
        # Monitor y COCO son aspectos de lo mismo: nacen, viven y mueren
        # juntos. El reloj es el ciclo vigente de la Config, que Monitor abre.
        # Por eso Monitor recibe CÓMO construir a COCO y lo construye él, en
        # el mismo bloque donde abre el ciclo.
        #
        # `thermostat=COCO(...)` sigue aceptado **sólo en transición**: una
        # instancia externa NO renace, y eso se declara en el panel como
        # coco_externo=True. Es el camino de los tests Armstrong, que son
        # traza y no se modifican.
        self._coco_config = dict(coco_config) if coco_config else None
        if thermostat is not None and coco_config is not None:
            raise ValueError(
                "thermostat y coco_config son excluyentes: o se pasa una "
                "instancia externa (que no renace) o se pasa cómo construirla"
            )
        if coco_config is not None and landscape_config is None:
            # Una sola existencia necesita un solo reloj, y el reloj es el
            # ciclo vigente de la Config. Sin Config no se abre ningún ciclo,
            # así que COCO nacería una vez y no volvería a renacer: en el
            # primer rebuild que cambie N, observe() rompería con
            # ValueError de shapes — es lo que el CP1 midió. No se acepta una
            # configuración cuya falla está garantizada.
            raise ValueError(
                "coco_config requiere landscape_config: COCO renace con el "
                "ciclo, y sin Config no hay ciclo que abrir. Para un COCO que "
                "no renace, pasarlo como thermostat= y queda declarado como "
                "instancia externa."
            )
        self._coco_externo = thermostat is not None
        self._thermostat = thermostat
        self._g         = behavior_graph

        if sampling_mode not in ("uniform", "weighted", "boltzmann", "full_space"):
            raise ValueError(
                f"sampling_mode invalido: {sampling_mode!r} — "
                "esperado 'uniform', 'weighted' o 'boltzmann'."
            )
        self._sampling_mode = sampling_mode
        self._n_warmup      = n_warmup
        if landscape_config is not None and landscape_config.sampling_mode != sampling_mode:
            raise ValueError(
                f"landscape_config.sampling_mode={landscape_config.sampling_mode!r} "
                f"no coincide con sampling_mode={sampling_mode!r} de este Monitor — "
                "el panel llevaría una config que no describe cómo contó."
            )
        self._landscape_config = landscape_config

        # ── lo que el sorteo de `_N_eff` deja disponible (17 nov 2026) ──────
        # El mapa órbita → conteo, sus masas y la W_eff sobre la que se midió.
        # Las métricas que entraron con `TASK_metrics_integration_v1` leen de
        # acá y **no vuelven a sortear**. `None` hasta la primera evaluación.
        self._basin_orbits: Optional[dict] = None
        self._masas_cuencas: Optional[np.ndarray] = None
        self._W_eff_medida: Optional[np.ndarray] = None
        self._field_metrics_seconds: dict = {}
        #: Cuántas veces se armó el bloque de métricas en este Monitor. Es el
        #: reloj de `BASIN_DISTANCE_CADA`, y no se lee del archivo: contar las
        #: líneas de la trayectoria costaría el archivo entero por evaluación.
        self._n_evaluaciones = 0
        # Las cuatro candidatas de `trace_ip`, en memoria y en orden de
        # evaluación. Se acumulan acá y no se releen del archivo: el punto de
        # cambio necesita la serie, y releer la trayectoria entera en cada
        # evaluación costaría todo el archivo cada vez.
        self._trace_ip_series: dict = {
            "D_ckm": [], "N_eff": [], "zone": [], "temp_signal": [],
        }

        # ── el muestreo sale de un solo lugar (texto 13, 1b y 1c) ───────────
        # `None` en los dos argumentos es "nadie declaró nada para este caso":
        # Monitor lee de la Config el mismo valor que leen COCO y la copia de W.
        # Explícitos son la excepción de 1c, y entonces se **declaran** ahí, con
        # el sitio de construcción como firma, para que la traza muestre qué
        # caso tiene un valor propio y quién lo pidió.
        quien = sys._getframe(1)
        self._sitio_construccion = (
            f"{quien.f_code.co_filename}:{quien.f_lineno}"
        )
        propios = {}
        if n_runs_attractors is not None:
            propios["n_runs"] = n_runs_attractors
        if count_seed is not None:
            propios["seed"] = count_seed
        if propios and landscape_config is not None:
            landscape_config.declare_sampling_override(
                "monitor",
                declared_by=f"MonitorService() en {self._sitio_construccion}",
                **propios,
            )
        if landscape_config is not None:
            smp = landscape_config.sampling_for("monitor")
            self._n_runs     = smp["n_runs"]
            self._count_seed = smp["seed"]
            # Con qué estimador se mide N_eff (texto 24, 2d). Sale del mismo
            # lugar y por el mismo camino que `n_runs` y `seed`: el nombre de
            # la cantidad no se escribe a mano en el panel.
            self._estimador_n_eff = smp["estimador_n_eff"]
        else:
            # Sin Config no hay lugar donde declarar nada. **No se inventa un
            # default nuevo**: se cae en el mismo del que leen los tres.
            self._n_runs     = (n_runs_attractors if n_runs_attractors is not None
                                else N_RUNS_DEFAULT)
            self._count_seed = (count_seed if count_seed is not None
                                else SEED_DEFAULT)
            self._estimador_n_eff = ESTIMADOR_N_EFF_DEFAULT

        self._Delta_r : Optional[np.ndarray] = None
        # Δ_r_torsion — los pares que caen en una sola fase de la órbita.
        # Lo escribe sólo Monitor y **no entra a W_eff** (CP3 punto 1(a)).
        self._Delta_r_torsion : Optional[np.ndarray] = None
        self._A0    : Optional[float]        = None
        self._N_eff0: Optional[float]      = None   # baseline de N_eff, vive con A0
        # ── Simpson al lado del plug-in (texto 24, 2d) ──────────────────────
        # El plug-in sigue siendo el operativo: de `N_eff` sale
        # `D_masa_cuencas` y de `_D_ckm` sale `D_ckm`. Estos cuatro son el
        # estimador insesgado y su causa, para el panel. Nada decide con ellos.
        # Los del baseline viven con `_N_eff0`: se fijan en su mismo muestreo.
        self._n_eff_simpson        : Optional[float] = None
        self._n_eff_simpson_causa  : Optional[str]   = None
        self._N_eff0_simpson       : Optional[float] = None
        self._N_eff0_simpson_causa : Optional[str]   = None
        # versión de W bajo la que se acumuló Δ_r — ver _invalidar_si_W_cambio
        self._w_sha   : Optional[str]       = None
        self._w_nodes : Optional[list]      = None
        # traza del renacimiento de COCO — se expone en el panel
        self._coco_renacio     : bool          = False
        self._coco_generacion  : int           = 0
        self._coco_id_anterior : Optional[int] = None
        # w_version_id del ciclo al que pertenece el COCO vigente
        self._coco_sha         : Optional[str] = None
        # ── lo que hace falta para que la conexión de COCO sea COMPROBABLE
        # (CP1 (a) de TASK_iap_serie2_caso0_v1). Hasta hoy COCO estaba
        # conectado **de hecho** —Monitor lo construye y le pasa cada Δ_r— y
        # el canal publicaba un solo string suyo (`temp_signal`). Que esté
        # conectado y que se pueda comprobar que lo está son dos cosas.
        self._coco_last_eval  : Optional[str] = None   # UTC ISO, de la última observe()
        self._coco_n_evaluations: int          = 0
        # ── la vara de COCO ya no se guarda acá (D4, 27 oct 2026) ──────────
        # Antes vivían `_coco_thresholds` y `_coco_calibration`, y de ahí venía
        # el caso 1: una calibración que no separaba reemplazaba el registro y
        # **no limpiaba los números**, así que el panel decía `calibrate` con
        # los números de la W vieja y el `w_sha` de la W que falló. Nada ataba
        # los números a su W.
        #
        # Ahora el registro vive en **su lugar del estado**
        # (`CKMlandscapeConfig.calibracion`, D3), con su `w_sha`, y la vara se
        # **deriva** de ahí en cada nacimiento (`_vara_del_coco`). Monitor no
        # guarda nada propio de la calibración: es la visión de delamor —*"cada
        # uno guarda lo suyo, con su atribución, en **su lugar**"*—.
        #
        # La vara del COCO vigente se conserva sólo para el panel, y se escribe
        # en el mismo bloque donde COCO nace.
        self._coco_vara : Optional[dict] = None
        # El último ThermostatState, que es donde COCO deja su N_eff. None
        # hasta la primera observe().
        self._coco_ultimo_estado = None
        # ── el σ de cada texto, para el presente vertical (texto 24, 5c) ───
        # Clave: `(texto, tuple(nodos))`. **Vale dentro de la meseta**: σ sale
        # del extractor con los nodos de la W vigente, así que cuando los nodos
        # cambian la clave cambia y se recalcula. El cache lo tiene Monitor
        # porque es quien tiene el extractor; COCO no conoce textos.
        self._sigma_por_texto : dict = {}

    # ------------------------------------------------------------------
    # API pública
    # ------------------------------------------------------------------

    def evaluate(
        self,
        text: str,
        device_id: Optional[str] = None,
        clock: Optional[dict] = None,
    ) -> Optional[dict]:
        """
        Evalúa un prompt. Devuelve **siempre un dict**, nunca `None`.

        Con el corpus en **acumulación** devuelve
        `{"mode": "accumulation", "message": ...}` y no persiste línea; con el
        corpus en evaluación devuelve el panel y persiste. Quien discrimina
        mira `panel.get("mode")`, no `panel is None`.

        *Corregido el 7 nov 2026 (texto 28): acá decía "devuelve panel o
        **None** si corpus en acumulación". **Medido**: con `min_texts=99` y
        dos textos, `evaluate` devuelve el dict de acumulación. Un llamador
        que hiciera `if panel is None` no entraría nunca en esa rama. La
        anotación `-> Optional[dict]` quedó como está —es código, y un dict
        la cumple—, pero hoy el `None` no lo produce ninguna rama.*

        `clock`: el CLOCK del canal, tal como lo devuelve
        `ChatChannel.get_clock()` — `{"tick": int, "reloj": str, ...}`. Monitor
        lo **anota** en la Config (`registrar_tick`) y lo deja en el panel.

        **Monitor registra; no genera.** El tick lo genera el canal con su
        propio reloj, y Monitor sólo lo trae: Monitor lee el canal, el canal no
        lee la Config (decisión de delamor, 8 oct, E3). Sin `clock` —los runs
        de `experiments/` y los tests, que no tienen canal— el tick queda en
        None, que es UNKNOWN y no 0.
        `evaluation_seconds`: ver `_persist`. Se arranca el reloj acá, en la
        primera línea del cuerpo, para que el intervalo incluya la evaluación
        entera y no el pedazo que a uno le interese.
        """
        t0 = time.monotonic()
        # Los tramos de COCO de esta evaluación, cada uno con su nombre. Ver
        # `_persist`. Queda `{}` si COCO no está o si no llegó a correr.
        coco_seconds: dict = {}
        if clock is not None and self._landscape_config is not None:
            self._landscape_config.registrar_tick(
                clock["tick"], clock.get("reloj", "desconocido")
            )
        if self.corpus.mode == "accumulation":
            # No se persiste línea, así que no hay dónde poner el tiempo. Una
            # evaluación que no ocurrió no tiene duración.
            return {"mode": "accumulation", "message": "corpus insuficiente — guardando traza"}

        W     = self.corpus.get_W()
        nodes = self.corpus.get_nodes()
        N     = len(nodes)

        reset_cause = self._invalidar_si_W_cambio(nodes)

        if self._Delta_r is None or self._Delta_r.shape != (N, N):
            self._Delta_r = np.zeros((N, N))

        # σ declarado por el prompt
        sigma_prompt = self._extractor.evaluate(text, nodes)

        # σ que el campo acepta
        W_eff_prompt = self._combine_W_Delta(W, self._Delta_r)
        # La órbita es el objeto (§1). Se mide sobre todas sus fases, y
        # sigma_relaxed sigue siendo la fase que cae en max_iter.
        #
        # **Acá decía "qué entra a Δ_r NO cambia todavía — eso es el CP3 y es
        # de delamor", y ya había cambiado** (divergencia anotada por Code en
        # el texto 24, corregida en el texto 25, punto 2, 6 nov 2026). La
        # decisión de delamor del 8 oct (CP3, punto 1(a)) **está
        # implementada** 20 líneas más abajo: a Δ_r entran **sólo los
        # expulsados** —los pares que caen en todas las fases de la órbita— y
        # `rejected` ya no es lo que entra, aunque se siga calculando para el
        # panel. Lo que esta línea anunciaba como pendiente es lo que el
        # bloque de abajo hace.
        orbita, periodo, cola, sigma_relaxed = self._relax_orbit(
            sigma_prompt.copy(), W_eff_prompt
        )
        aceptados, expulsados, torsion = pares_por_orbita(
            sigma_prompt, fases_de_orbita(orbita, N)
        )

        # ── qué entra a Δ_r: decisión de delamor (8 oct, CP3 punto 1(a)) ──
        # A Δ_r —y por lo tanto a W_eff— entran **sólo los expulsados**: los
        # pares que caen en TODAS las fases de la órbita. La torsión, que es
        # la marca del período 2, va a un objeto propio que **no entra a
        # W_eff**. Monitor es el único escritor de los dos.
        #
        # `rejected` (los pares de la fase que cayó en max_iter) se sigue
        # calculando porque el panel lo reporta como `rechazados` y es la
        # traza comparable con los 80 paneles históricos. Ya no es lo que
        # entra a Δ_r.
        rejected = self._rejected_pairs(sigma_prompt, sigma_relaxed)
        for i, j in expulsados:
            self._Delta_r[i, j] += 1
            self._Delta_r[j, i] += 1
        if self._Delta_r_torsion is None or self._Delta_r_torsion.shape != (N, N):
            self._Delta_r_torsion = np.zeros((N, N))
        for i, j in torsion:
            self._Delta_r_torsion[i, j] += 1
            self._Delta_r_torsion[j, i] += 1

        # métricas
        c_s   = self._cS(sigma_relaxed, W)
        fi    = self._fabrication_index(sigma_prompt, sigma_relaxed)
        D_ckm = self._D_ckm(W)
        N_eff = self._N_eff(W)

        # G_state — paralelo a {W, Δ_W}, no retroactivo
        g_state_panel = None
        if self._g is not None:
            self._g.ingest([text])
            g_state_panel = self._g.g_state()
            g_state_panel["active_behavior"] = self._g.active_nodes(text)

        panel = {
            "c_S"              : round(c_s,  6),
            "fabrication_index": round(fi,   4),
            "D_ckm"            : round(D_ckm, 4) if D_ckm is not None else None,
            # N_eff = 1/Σm² sobre masas de cuenca por órbita, misma W_eff y
            # mismas muestras que D_ckm. N_eff0 es su baseline (se fija y se
            # resetea como A0). D_masa_cuencas en escala log (delamor):
            # 1 − ln N_eff / ln N_eff0; None si N_eff0 ≤ 1.
            "N_eff"            : round(N_eff, 4),
            "N_eff0"           : round(self._N_eff0, 4) if self._N_eff0 is not None else None,
            # ── los dos estimadores (texto 24, 2d) ──────────────────────────
            # `N_eff` y `N_eff0` son el **plug-in**, el operativo, y de ellos
            # sale `D_masa_cuencas`. Al lado va Simpson, el insesgado, con su
            # causa cuando no se puede medir. Mismo patrón que `D_ckm_forma`:
            # el nombre de la cantidad viaja con el número. `None` en Simpson
            # **con causa** `ninguna_orbita_alcanzada_dos_veces` es la marca de
            # saturación: ahí el plug-in devuelve `n_runs`, que parece una
            # medición. Ningún umbral los usa.
            "N_eff_estimador"  : self._estimador_n_eff,
            "N_eff_simpson"    : (round(self._n_eff_simpson, 4)
                                  if self._n_eff_simpson is not None else None),
            "N_eff_simpson_causa"  : self._n_eff_simpson_causa,
            "N_eff0_simpson"   : (round(self._N_eff0_simpson, 4)
                                  if self._N_eff0_simpson is not None else None),
            "N_eff0_simpson_causa" : self._N_eff0_simpson_causa,
            "D_masa_cuencas"   : (lambda d: round(d, 4) if d is not None else None)(
                                     d_masa_cuencas(N_eff, self._N_eff0)),
            "saturacion"       : self._saturacion,
            # ── las métricas que entraron el 17 nov 2026 ───────────────────
            # D.1–D.5 de CRITERIOS y la cadena de co-presencia **pesada por
            # masa**, sobre el mismo sorteo que N_eff. Todo reporta y nada
            # regula (`usado_para_regular: False`), y su costo por evaluación
            # viaja en `field_metrics["seconds"]`.
            # TASK_metrics_integration_v1.
            "field_metrics"    : self._field_metrics(W, nodes, sigma_relaxed),
            # ── la otra medida, al lado de la operativa (delamor, 16 nov) ──
            # La banda y todo el espacio se miden las dos; la operativa sigue
            # siendo la banda con el plug-in. No regula: reporta.
            "second_measure"   : self._second_measure(self._W_eff_medida),
            # Condiciones de la medición — no se excluye nada, se declara.
            # Un aislado (fila de W en cero) duplica cada atractor acoplado;
            # Δ_r puede acoplarlo en W_eff durante el run (REG v3 §4).
            # REG_hipotesis_distancia_contextual_v4.
            "condicion_W"      : self._condicion_W(W, nodes),
            # ── el contexto de calibrate (texto 24, punto 3d) ───────────────
            # La calibración **de la W que Monitor está midiendo**, leída del
            # segmento del estado. Es **contexto de la observación y no entra a
            # ninguna cantidad de este panel**: ninguna de las de arriba
            # cambia por lo que diga esto, y hay un test que lo verifica
            # comparando el panel con y sin segmento.
            "contexto_calibrate": self._contexto_calibrate(),
            "n_rejected_pairs" : len(rejected),
            "Delta_r_sum"        : float(np.sum(self._Delta_r)),
            # La torsión acumulada, aparte. No entra a W_eff (CP3 1(a)).
            "Delta_r_torsion_sum": float(np.sum(self._Delta_r_torsion)),
            "activos_prompt"   : [nodes[i] for i, s in enumerate(sigma_prompt)   if s > 0],
            "activos_relajado" : [nodes[i] for i, s in enumerate(sigma_relaxed)  if s > 0],
            "rechazados"       : [(nodes[i], nodes[j]) for i, j in rejected],
            # modo con el que ESTE servicio conto atractores para D_ckm.
            # Distinto del de panel["thermostat"]["sampling_mode"], que es
            # el de COCO: son dos contadores independientes.
            "sampling_mode"    : self._sampling_mode,
            "thermostat"       : None,
            "G_state"          : g_state_panel,
            # None si Δ_r siguió acumulando; "N" | "nodos" | "pesos" si esta
            # evaluación empezó con Δ_r y A0 en cero por reconstrucción de W.
            # La órbita completa, no la fase que cayó en max_iter (§1).
            # `rechazados` y `n_rejected_pairs` siguen saliendo de la fase, que
            # es lo que hoy entra a Δ_r; estas tres clases se registran al lado
            # y no se promedian: la torsión es la marca del período 2, y el
            # coseno la llevaría a 0. Qué entra a Δ_r es el CP3.
            "periodo_orbita"   : periodo,
            "cola_orbita"      : cola,
            "n_aceptados"      : len(aceptados),
            "n_expulsados"     : len(expulsados),
            "n_torsion"        : len(torsion),
            "pares_torsion"    : [(nodes[i], nodes[j]) for i, j in sorted(torsion)],
            "Delta_r_reset"    : reset_cause,
            # COCO renace con el ciclo, en el mismo bloque y con la misma
            # causa que Delta_r_reset (§1). True sólo en la evaluación del
            # renacimiento. coco_externo=True: instancia pasada desde afuera,
            # que NO renace — aceptada sólo en transición.
            "coco_renace"      : self._coco_renacio,
            "coco_generacion"  : self._coco_generacion,
            "coco_externo"     : self._coco_externo,
            # Admisión (node-level, C1) y metabolización (pair-level, Δ_r)
            # son objetos distintos. Nadie evalúa C1 todavía: None dice que
            # esta Δ_r se acumuló sin admisión previa. Cuando alguien lo
            # conecte, esta clave lleva al menos el θ_W usado.
            # Ver docs/tasks/TASK_traza_gatekeeper_c1_v1.md.
            "gatekeeper_c1"    : None,
            # I7: identidad + declarado + ciclo vigente. La historia de
            # ciclos vive en la config, no viaja en cada panel.
            "landscape_config" : (
                self._landscape_config.panel()
                if self._landscape_config is not None else None
            ),
        }

        self._coco_renacio = False      # se consumió en este panel

        # COCO lee Δ_r y regula su propia representación (D3). La
        # regulación no llega a Δ_r: Monitor es su único escritor.
        if self._thermostat is not None:
            if device_id is not None:
                self._thermostat.register_device_eval(device_id, fi)
            _t_observe = time.monotonic()
            ts = self._thermostat.observe(self._Delta_r)
            coco_seconds["observe"] = round(time.monotonic() - _t_observe, 6)
            # El último estado de COCO, para su panel: `A_current` y `A0` son
            # su N_eff y su N_eff0 (coco.py:9-12), y desde el texto 24 (2d)
            # traen Simpson al lado.
            self._coco_ultimo_estado = ts
            self._coco_last_eval = datetime.now(timezone.utc).isoformat()
            self._coco_n_evaluations += 1
            panel["thermostat"] = {
                "zone"        : ts.zone,
                "D_ckm"       : ts.D_ckm,
                "frac_rec"    : ts.frac_rec,
                "stop_applied": ts.stop_applied,
                "alpha_used"  : ts.alpha_used,
                "beta"        : self._thermostat.beta_status(),
                "temp_signal" : self._thermostat.temp_signal(),
                "landscape_delta": getattr(self._thermostat, "_last_landscape_delta", None),
                "landscape_component": (
                    self._thermostat._last_landscape_component
                    if getattr(self._thermostat, "_track_landscape", False)
                    else None
                ),
                "gamma"  : getattr(self._thermostat, "_gamma", None),
                "n_runs" : getattr(self._thermostat, "_n_runs", None),
                # modo de muestreo de sigma_0 que produjo este D_ckm —
                # uniform | weighted | boltzmann. Trazabilidad: el mismo
                # Δ_r puede caer de un lado u otro de D_CKM_THRESHOLD
                # según el modo (REG_stochastic_eval_v2).
                "sampling_mode": getattr(self._thermostat, "_sampling_mode", None),
                "n_warmup": (
                    getattr(self._thermostat, "_n_warmup", None)
                    if getattr(self._thermostat, "_sampling_mode", None) == "boltzmann"
                    else None
                ),
            }

        _t_panel = time.monotonic()
        panel["coco"] = self._coco_panel(W)
        coco_seconds["panel"] = round(time.monotonic() - _t_panel, 6)
        # ── el presente vertical (texto 24, punto 5d) ───────────────────────
        # Va dentro del panel de COCO, que es quien lo calcula, y **no entra a
        # ninguna decisión**: ningún umbral lo lee, ni acá ni en COCO.
        if panel["coco"].get("connected"):
            _t_vert = time.monotonic()
            panel["coco"]["presente_vertical"] = (
                self._panel_presente_vertical(nodes)
            )
            coco_seconds["presente_vertical"] = round(
                time.monotonic() - _t_vert, 6)

        # ── trace_ip: las cuatro candidatas, ninguna elegida ───────────────
        # El punto de cambio de régimen **no existe dentro de una evaluación**:
        # es una propiedad de la serie. Por eso se acumula acá y se mide sobre
        # lo que va de la corrida. Las cuatro se reportan; cuál es *el*
        # `trace_ip` lo decide delamor (inventario, ficha 27).
        _t_ip = time.perf_counter()
        th = panel.get("thermostat") or {}
        self._trace_ip_series["D_ckm"].append(panel.get("D_ckm"))
        self._trace_ip_series["N_eff"].append(panel.get("N_eff"))
        self._trace_ip_series["zone"].append(th.get("zone"))
        self._trace_ip_series["temp_signal"].append(
            (th.get("temp_signal") or {}).get("signal")
            if isinstance(th.get("temp_signal"), dict) else th.get("temp_signal")
        )
        panel["trace_ip"] = trace_ip(self._trace_ip_series)
        self._field_metrics_seconds["trace_ip"] = round(
            time.perf_counter() - _t_ip, 6)

        self._persist(text, panel, device_id,
                      evaluation_seconds=round(time.monotonic() - t0, 6),
                      coco_seconds=coco_seconds,
                      field_metrics_seconds=self._field_metrics_seconds)
        return panel

    @property
    def thermostat(self):
        """
        El COCO del ciclo vigente, o None si este Monitor no tiene.

        Lectura, no escritura: lo construye y lo recrea Monitor
        (`_renacer_coco`). Es de dónde lo pide quien antes leía
        `corpus.coco`, que quedó deprecada en el CP4.
        """
        return self._thermostat

    def _sigmas_del_corpus(self, nodes: list) -> list:
        """
        El σ de **cada texto del corpus**, con los nodos de la W vigente
        (texto 24, punto 5c).

        Sale del **mismo** extractor que construye W (`corpus.extractor`, una
        sola rama) y de `corpus.get_texts()`, que es de sólo lectura: el corpus
        sigue siendo el único escritor.

        Se guarda por `(texto, nodos)` y **vale dentro de la meseta**: si los
        nodos cambian, la clave cambia y σ se recalcula. El cache se limpia
        cuando se pasa de meseta, en el mismo lugar donde se descarta Δ_r.
        """
        clave_nodos = tuple(nodes)
        out = []
        for texto in self.corpus.get_texts():
            clave = (texto, clave_nodos)
            sigma = self._sigma_por_texto.get(clave)
            if sigma is None:
                sigma = self._extractor.evaluate(texto, nodes)
                self._sigma_por_texto[clave] = sigma
            out.append(sigma)
        return out

    def _panel_presente_vertical(self, nodes: list) -> dict:
        """
        El presente vertical de COCO, para su panel (punto 5d).

        Monitor arma los σ —tiene el corpus y el extractor— y **COCO lo
        calcula** sobre sus dos representaciones. Lo que viaja acá es lo que
        COCO devolvió, sin promediar ni recortar nada.

        ### `por_autor` (14 nov 2026, `TASK_w_author_v1`)

        Al lado de lo que devolvió COCO va el mismo presente vertical **partido
        por autor**, sobre las dos representaciones
        (`landscape_engine.presente_vertical_por_autor`). Las órbitas son **las
        del todo**: no se construye ninguna W por autor. Es agrupar lo que ya se
        relajó, así que **no agrega ninguna relajación ni ningún muestreo**.

        Los autores salen de `corpus.get_authors()`, paralelo a `get_texts()`,
        que es de donde salen los σ: por eso el reparto por posición vale. Un
        texto cuyo autor nadie declaró es `UNKNOWN`, que **no es un autor**.

        Lleva **`usado_para_regular: False`** y su propio sesgo declarado
        (partido por autor cada parte es más gruesa). No entra a ninguna
        decisión: como el presente vertical del que sale, se mide y se reporta.

        **Sin COCO devuelve `{"hay": False, "causa": "sin_coco"}`**, no
        `None`: quien lee mira `["hay"]`. Con COCO, `{"hay": True,
        "sigmas_en_cache": …}` más lo que COCO devolvió.

        Si el corpus quedó sin textos, el presente vertical lo dice con su
        propia causa —`n_eff_vertical_simpson_causa = "corpus_vacio"`, que
        pone **`landscape_engine.presente_vertical`** (`:618`) cuando no hay
        σ que relajar— y `n_eff_vertical` queda en `None`, **no en cero**.

        *Corregido el 7 nov 2026 (texto 28): decía "`None` si no hay COCO".
        **Medido** con `thermostat=None`: devuelve el dict.*

        *Y corregido otra vez el mismo día: en la primera versión de esta
        corrección atribuí `corpus_vacio` a `n_eff_simpson`, y es de
        `presente_vertical`. **Medido**: `n_eff_simpson([])` devuelve
        `(None, "n_menor_que_2")` — esa función sólo da dos causas, y
        `corpus_vacio` no es ninguna de las dos. El valor que se ve en el
        panel era correcto; mal estaba de dónde dije que venía.*
        """
        th = self._thermostat
        if th is None:
            return {"hay": False, "causa": "sin_coco"}
        sigmas = self._sigmas_del_corpus(nodes)
        pv = th.presente_vertical(sigmas)
        autores = self.corpus.get_authors()
        por_autor = {
            "usado_para_regular": False,
            "sobre_W": presente_vertical_por_autor(
                pv["sobre_W"]["orbita_por_texto"], autores),
            "sobre_W_coco": presente_vertical_por_autor(
                pv["sobre_W_coco"]["orbita_por_texto"], autores),
            "sesgo_propio": (
                "partido por autor cada parte es mas gruesa: con 40 textos y "
                "4 devices, unos 10 por autor, y cada texto mueve 1/10 de la "
                "masa de su autor. Lo legible con poco es categorico: en que "
                "orbitas cae cada autor y cuales comparten"
            ),
        }
        return {"hay": True, "sigmas_en_cache": len(self._sigma_por_texto),
                **pv, "por_autor": por_autor}

    def _panel_n_eff_de_coco(self) -> dict:
        """
        El N_eff de COCO y su Simpson, para el panel de la conexión (2d).

        Sale del último `ThermostatState`: es el muestreo con el que COCO
        **decidió** en esa evaluación, no uno nuevo —medirlo otra vez acá daría
        otro sorteo y el panel describiría algo que no ocurrió—.

        El nombre del estimador sale de la Config, del caso `"coco"`: si un
        driver declaró uno propio para COCO, acá se ve distinto del de Monitor.
        """
        ts = self._coco_ultimo_estado
        estimador = (
            self._landscape_config.sampling_for("coco")["estimador_n_eff"]
            if self._landscape_config is not None else ESTIMADOR_N_EFF_DEFAULT
        )
        r = (lambda x: round(x, 4) if x is not None else None)
        return {
            "N_eff": r(getattr(ts, "A_current", None)),
            "N_eff0": r(getattr(ts, "A0", None)),
            "N_eff_estimador": estimador,
            "N_eff_simpson": r(getattr(ts, "A_current_simpson", None)),
            "N_eff_simpson_causa": getattr(ts, "A_current_simpson_causa", None),
            "N_eff0_simpson": r(getattr(ts, "A0_simpson", None)),
            "N_eff0_simpson_causa": getattr(ts, "A0_simpson_causa", None),
        }

    def _coco_panel(self, W: Optional[np.ndarray]) -> dict:
        """
        **La conexión de COCO, comprobable desde afuera** (CP1 (a) de
        `TASK_iap_serie2_caso0_v1`).

        delamor, 15 oct: *"Conectado = existe, está unido al canal vivo y
        recibe cada evaluación"*, y tiene que **poder verse durante el caso**.
        Hasta hoy el único rastro de COCO fuera de Monitor era
        `panel["thermostat"]["temp_signal"]`: con eso no se puede decir si
        recibió algo, cuándo, ni sobre qué W.

        **Por qué es un bloque aparte de `thermostat` y no lo reemplaza.**
        `thermostat` es **la medición del ciclo** (zona, D_ckm, α, β) y lo leen
        el canal y los tests; esto es **la conexión** (quién es, qué W ve,
        cuándo recibió, con qué umbrales). Son dos preguntas distintas. El
        nombre `thermostat` quedó de antes —COCO es un regulador, no un
        termostato— y **no se renombra acá**: eso movería el panel entero y no
        es de este CP.

        **`w_eff` es el agregado 3 de delamor (18 oct):** cuál W_eff usa cada
        uno se **declara en cada panel**, en vez de quedar implícito
        (*"Monitor y COCO no se separan ni se unifican"*).

        *Corregido el 7 nov 2026 (texto 28): este párrafo decía que Monitor y
        COCO miden **"sobre dos W_eff distintas"**. Lo decía bien el 18 oct, y
        **al día siguiente** delamor decidió, tras el CP1b, que la combinación
        es `W + Δ_r` cruda en los dos. Hoy es **una sola W_eff** —ver
        `_combine_W_Delta`, que sí lo explica—, así que lo que el panel declara
        no es una diferencia sino **cuál es**. Lo que sigue sin unificarse es
        el **baseline**, y eso está en `_D_ckm`. Ésta era la tercera copia de
        la misma afirmación vieja; las otras dos, en el header de
        `landscape_engine` y en el comentario del bloque de paisaje de acá.*
        """
        th = self._thermostat
        if th is None:
            return {
                "connected": False,
                "reason": ("este Monitor no tiene COCO: ni coco_config ni "
                           "thermostat="),
            }
        mu_W = th.mu_W()
        beta_c = th.beta_c_corpus()
        return {
            "connected": True,
            # `id()` del objeto vivo. Dos paneles con el mismo id son el mismo
            # COCO; si cambia sin que `generacion` suba, alguien lo reemplazó
            # por afuera.
            "instance_id": id(th),
            "generation": self._coco_generacion,
            "instances": 1,
            "external": self._coco_externo,
            # Qué W ve COCO, y si es la de Monitor. `coincide=False` es la
            # divergencia que el CP1 del renacimiento rompió con
            # `shapes (31,31) (28,28)`: no se infiere, se mira.
            "w_version_id": self._coco_sha,
            "w_version_id_monitor": self.corpus.w_sha(),
            "w_matches": self._coco_sha == self.corpus.w_sha(),
            "N": int(th.N),
            # β_c y de dónde sale. μ_W ≤ 0 ⇒ β_c = ∞, y se muestra así: el
            # infinito es el dato (revisión de criterios, punto 7).
            "mu_W": round(mu_W, 8),
            "beta_c": ("inf" if beta_c == float("inf") else round(beta_c, 6)),
            "beta_c_infinite": beta_c == float("inf"),
            # La representación propia de COCO, que Monitor no ve de otro modo.
            "Delta_r_compressions_norm": round(
                float(np.linalg.norm(th.delta_state())), 6
            ),
            # ── el N_eff de COCO, con los dos estimadores (texto 24, 2d) ──
            # Hasta hoy el panel de la conexión no publicaba ningún N_eff:
            # `A_current` y `A0` —que **son** N_eff y N_eff0 de COCO, sobre su
            # propia W_eff— vivían sólo en el `ThermostatState`. Van acá, con el
            # estimador que los midió y con Simpson al lado. El plug-in sigue
            # siendo el que entra a `D_ckm` y a los umbrales; Simpson no entra
            # a ninguna decisión. `None` en todo el bloque = COCO todavía no
            # observó.
            **self._panel_n_eff_de_coco(),
            "last_evaluation_utc": self._coco_last_eval,
            "n_evaluations_received": self._coco_n_evaluations,
            # Disparos: cuántas veces aplicó OPERADOR_STOP_COCO. **0 es un
            # valor**, no una falta: la Serie 2 no le exige disparar.
            "triggers": len(th.alpha_trajectory()),
            "thresholds": self._panel_de_la_vara(th),
            # El registro de la calibración, leído de **su lugar del estado**
            # (D3). Monitor no guarda una copia.
            "calibration": (
                self._landscape_config.calibracion
                if self._landscape_config is not None else None
            ),
            # Con qué se declaró que corre `calibrate`, y qué quedó sin
            # declarar (D6'). Un default que se usa se ve acá.
            "calibrate_declarado": (
                self._landscape_config.calibrate_declarado
                if self._landscape_config is not None else None
            ),
            # Agregado 3 de delamor: de que W_eff mide cada uno. Desde el
            # 19 oct es **una sola** (decision de delamor tras el CP1b: Delta_r
            # no se normaliza). Lo que sigue siendo distinto es el baseline
            # -- y el Delta, en cuanto COCO comprima.
            "w_eff": {
                "coco": "W + Delta_r crudo (coco.observe)",
                "monitor": "W + Delta_r crudo (_combine_W_Delta)",
                "same": True,
                "baseline_coco": "W sola, fijado al nacer el ciclo, no se resetea",
                "baseline_monitor": ("W_eff de Monitor, fijado en la primera "
                                     "evaluacion con corpus establecido, se "
                                     "resetea cuando W cambia"),
            },
        }

    def _panel_de_la_vara(self, th) -> dict:
        """
        El bloque `thresholds` del panel, con **el origen de cada umbral**.

        Las dos claves históricas (`D_CKM_THRESHOLD`, `FRAC_REC_MIN`) siguen
        con el número que COCO está usando, que es lo que los paneles viejos
        llevan. Lo que se agrega es de dónde salió **cada uno**:

        - `source`: `"calibrate"` si los dos se midieron, `"default"` si
          ninguno, `"mixed"` si uno y uno — que es el caso real de `calibrate`
          separando en `D_ckm` y no en `frac_rec`. Antes era `bool`, y un
          "mixto" se publicaba como si fuera todo calibrado.
        - `origen`: el `Threshold` de cada uno, con `provenance` y `source`.
        - `w_sha_match`: **si el registro del lugar es de la W que COCO juzga**.
          Es el campo que faltaba: nada ataba los números a su W, y por eso el
          caso 1 no se veía.
        """
        vara = self._coco_vara or {}
        d = vara.get("d_ckm_threshold")
        f = vara.get("frac_rec_min")
        medidos = sum(1 for t in (d, f)
                      if t is not None and t.provenance == MEASURED)
        return {
            "D_CKM_THRESHOLD": th.threshold,
            "FRAC_REC_MIN": th.frac_rec_min,
            "source": ("calibrate" if medidos == 2
                       else "default" if medidos == 0 else "mixed"),
            "calibrated": medidos == 2,
            "origen": {
                "d_ckm_threshold": d.to_dict() if d is not None else None,
                "frac_rec_min": f.to_dict() if f is not None else None,
            },
            # ── el default escalado a esta W (texto 39, 17 nov 2026) ──────
            # `None` si COCO no lo hizo (umbrales calibrados, o COCO externo).
            # Cuando lo hizo, trae `N_eff0`, `F(N)`, `D_max`, la medida con la
            # que se calculó el piso y las dos fracciones. `below_collapse_floor`
            # es la condición: `N_eff0` por debajo del piso, ningún umbral
            # positivo alcanzable. Es medición que reporta, como D.5.
            # **De dónde salió el umbral de ESTA evaluación**, en una sola
            # palabra (texto 41, condición de delamor para aceptar las
            # constantes como valor de arranque). Tres valores y nada más:
            #   "calibrate"        — `calibrate` midió los dos sobre esta W;
            #   "default_por_W"    — la fracción del rango alcanzable de esta W;
            #   "valor_de_arranque"— las constantes de `coco.py`, porque el
            #                        escalado no se pudo aplicar (bajo el piso,
            #                        o sin baseline útil) o no se pidió.
            "threshold_origin": _origen_del_umbral(
                medidos, th.threshold_scaling()
                if hasattr(th, "threshold_scaling") else None),
            "scaling": (th.threshold_scaling()
                        if hasattr(th, "threshold_scaling") else None),
            "below_collapse_floor": (
                (th.threshold_scaling() or {}).get("below_collapse_floor")
                if hasattr(th, "threshold_scaling") else None),
            # `None` es "no hay vara registrada todavía" (COCO externo).
            "causa": vara.get("causa"),
            "w_sha_match": vara.get("coincide"),
            "w_sha_del_registro": vara.get("w_sha_del_registro"),
        }

    def _vara_del_coco(self, sha_W: Optional[str]) -> dict:
        """
        **Los dos umbrales con los que nace el COCO de esta W, cada uno con su
        origen** (D4 de `TASK_calibrate_en_el_build_v2`, 27 oct 2026).

        Se derivan del **lugar de la calibración en el estado**
        (`CKMlandscapeConfig.calibracion`), no de nada que Monitor guarde. Cada
        uno sale como `Threshold` de `services/ckm_trust_rule.py`, que es el
        vocabulario que el repo ya tenía para esto y cuyo propio docstring
        nombra a `calibrate` como el caso `MEASURED`:

        - **`MEASURED`** si el registro es de **esta** W y dio un número, con
          `source` = la calibración y su `w_sha`;
        - **`DECLARED`** si no, con el **default de `coco.py`** como valor y la
          **causa** en `source`. Así *"caer en un default"* queda visible, que es
          lo que delamor pidió: *"ahora se puede ver cuando se CAE en un default
          de Config… lo importante es haber llegado aquí"*.

        **Nunca los números de otra W** (D4). Si el registro es de otra, la
        causa lo dice con su sha: no se hereda la vara.

        **Los dos se deciden por separado**, y eso es más fino que lo de antes:
        `calibrate` puede separar en `D_ckm` y no en `frac_rec` —y entonces
        devuelve `FRAC_REC_MIN = "UNKNOWN"`—, así que uno queda `MEASURED` y el
        otro `DECLARED`. Antes era todo o nada.
        """
        cfg = self._landscape_config
        registro = cfg.calibracion if cfg is not None else None

        def _declarada(causa: str) -> dict:
            fuente = f"default de coco.py — {causa}"
            return {
                "d_ckm_threshold": Threshold(
                    value=D_CKM_THRESHOLD, produced_by_order="coco.py",
                    provenance=DECLARED, source=fuente),
                "frac_rec_min": Threshold(
                    value=FRAC_REC_MIN, produced_by_order="coco.py",
                    provenance=DECLARED, source=fuente),
                "causa": causa,
                "w_sha_del_registro": (registro or {}).get("w_sha"),
                "w_sha_de_la_W": sha_W,
                "coincide": False,
            }

        if registro is None:
            return _declarada("sin_registro_de_calibracion")
        sha_reg = registro.get("w_sha")
        if sha_reg != sha_W:
            # **El caso 1, cerrado.** La vara de otra W no se usa: se declara
            # el default y se dice de qué W era el registro.
            corto = (sha_reg or "None")[:12]
            return _declarada(f"calibracion_de_otra_W:{corto}")

        estado = registro.get("estado")
        if estado != CALIBRADO:
            causa_reg = (registro.get("condiciones") or {}).get("causa")
            return _declarada(f"{estado}:{causa_reg}" if causa_reg else str(estado))

        valores = registro.get("valores") or {}
        fuente_medida = f"calibrate w_sha={(sha_reg or '')[:12]}"
        out = {"causa": None, "w_sha_del_registro": sha_reg,
               "w_sha_de_la_W": sha_W, "coincide": True}
        for clave, en_registro, default in (
            ("d_ckm_threshold", "D_CKM_THRESHOLD", D_CKM_THRESHOLD),
            ("frac_rec_min", "FRAC_REC_MIN", FRAC_REC_MIN),
        ):
            v = valores.get(en_registro)
            if isinstance(v, (int, float)):
                out[clave] = Threshold(
                    value=float(v), produced_by_order="calibrate",
                    provenance=MEASURED, source=fuente_medida)
            else:
                # `"UNKNOWN"` es un valor declarado de `calibrate`: separó en
                # una y no en la otra. No es un número y no entra como medido.
                out[clave] = Threshold(
                    value=default, produced_by_order="coco.py",
                    provenance=DECLARED,
                    source=f"default de coco.py — {en_registro}={v!r}")
        return out

    def _invalidar_si_W_cambio(self, nodes: list) -> Optional[str]:
        """
        Δ_r y A0 se descartan en cualquier reconstrucción de W (D2), y la
        config abre un ciclo nuevo (D4).

        Aunque los índices sean los mismos, los pesos que produjeron esa Δ_r
        ya no son los vigentes; y A0 sería el baseline de otro campo. La
        señal es w_version_id. Devuelve la causa —"N" | "nodos" | "pesos"—
        o None si W no cambió. COCO queda fuera de alcance: sigue operando
        con la W de su construcción.

        **Monitor es el único que abre ciclos (D4).** Lo hace acá, en el
        mismo bloque donde descarta Δ_r: la detección del cambio de W ocurre
        una sola vez y queda escrita en la config, así que ningún consumidor
        tiene que detectarla por su cuenta (I2). La causa que viaja al ciclo
        es la misma que devuelve este método — el vocabulario de causas de
        Monitor ("N" | "nodos" | "pesos") es más fino que el de la TASK v2
        ("rebuild" | "estructural" | "volumen"), y `Ciclo.causa` es str
        libre, así que entra sin traducirse.

        En la **primera** evaluación Δ_r no se descarta —no hay nada que
        descartar— pero la config igual puede estar atrás: se construyó con
        una W y W pudo cambiar antes de la primera llamada. Ahí también se
        abre ciclo. Si la W es la misma, `abrir_ciclo` devuelve False y no
        pasa nada (I5).

        Ver docs/tasks/TASK_invalidacion_delta_r_v1.md y
        docs/tasks/TASK_CKMlandscapeConfig_v3.md.
        """
        sha_actual = self.corpus.w_sha()

        if self._w_sha is None:                       # primera evaluación
            self._w_sha, self._w_nodes = sha_actual, list(nodes)
            self._abrir_ciclo_si_cambio(sha_actual)
            return None

        if sha_actual == self._w_sha:
            return None

        causa = self._causa_cambio(self._w_sha, self._w_nodes)

        self._Delta_r = np.zeros((len(nodes), len(nodes)))
        self._Delta_r_torsion = np.zeros((len(nodes), len(nodes)))
        self._A0      = None
        self._N_eff0  = None
        # σ se calculó con los nodos de la meseta anterior: la clave ya no
        # coincidiría, y además no hace falta guardarlo (texto 24, 5c).
        self._sigma_por_texto = {}
        self._w_sha, self._w_nodes = sha_actual, list(nodes)
        self._abrir_ciclo_si_cambio(sha_actual, causa)
        return causa

    def _causa_cambio(self, sha_viejo: str, nodes_viejos: Optional[list]) -> str:
        """Por qué cambió W: "N" si cambió el tamaño, "nodos" si las
        etiquetas, "pesos" si sólo los valores."""
        cambio = self.corpus.w_change_since(sha_viejo, nodes_viejos)
        if cambio["N_old"] != cambio["N_new"]:
            return "N"
        if cambio["nodes_changed"]:
            return "nodos"
        return "pesos"

    def _abrir_ciclo_si_cambio(
        self, sha_actual: str, causa: Optional[str] = None
    ) -> bool:
        """
        Le pide a la config un ciclo nuevo para la W vigente (D4).

        Sin config no hay nada que abrir. Si la config ya está en este
        w_version_id, `abrir_ciclo` devuelve False por I5 y no se agrega
        nada. Cuando `causa` es None —primera evaluación— se calcula contra
        el ciclo vigente de la config, no contra el sha de Monitor, porque
        lo que quedó atrás es la config.

        No pasa `t_senal`: la señal de rebuild existe (`should_rebuild` en
        ckm_monitor.py) pero no llega hasta acá, así que la deriva queda
        nula —no cero— que es lo que I6 pide cuando nadie señaló.

        **La causa contra la config no siempre es derivable.** Cuando hay
        que calcularla contra el ciclo vigente —primera evaluación— sólo se
        puede distinguir "N", porque el ciclo guarda N pero no las
        etiquetas: `nodes` quedó fuera de lo medido (P5, porque no es
        función de W) y `CorpusService.w_change_since` las necesita del que
        consulta, ya que no se persisten por versión. Con N igual no se
        puede decir si cambiaron las etiquetas o sólo los pesos, y la causa
        es **"W_distinta"**: el sha es otro, y con lo que el ciclo guarda no
        se puede decir más. No se inventa una causa más precisa.
        """
        abrio = self._abrir_ciclo(sha_actual, causa)
        self._sincronizar_coco_con_el_ciclo()
        return abrio

    def _sincronizar_coco_con_el_ciclo(self) -> None:
        """
        Una existencia de COCO por ciclo. Renace cuando el ciclo cambia.

        La §1 dice "COCO renace si y solo si se abrió un ciclo nuevo". Se
        implementa comparando el `w_version_id` del ciclo vigente contra el del
        COCO que hay, en vez de mirar si `abrir_ciclo` devolvió True. Son
        equivalentes mientras Monitor sea el único que abre ciclos (I2), y la
        comparación cubre además el caso que el evento no cubre: una Config
        construida con `create()` **ya trae su ciclo bootstrap abierto** antes
        de que Monitor exista, así que no se abre ninguno y COCO no tendría
        nacimiento. Lo encontró un test del CP2b.

        El invariante queda más fuerte: el COCO vigente es siempre el del ciclo
        vigente, sin importar quién abrió el ciclo ni cuándo.
        """
        if self._coco_config is None:
            return
        cfg = self._landscape_config
        if cfg is None or not cfg.ciclos:
            return
        sha = cfg.ciclo_vigente.w_version_id
        if sha != self._coco_sha:
            self._renacer_coco()
            self._coco_sha = sha

    def _renacer_coco(self) -> None:
        """
        COCO nace de nuevo con el ciclo. Una sola existencia (§1).

        Renace **si y solo si** se abrió un ciclo, en el mismo bloque y con la
        misma causa. Nace vacío: Δ propio en ceros, A0 y N_eff0 en None, igual
        que Δ_r y A0 de Monitor. La primera división del ciclo nuevo se hace
        contra ese vacío, y el vacío se declara — no se lee como estabilidad
        (CP2c).

        Sin `coco_config` no hay nada que renacer: o no hay COCO, o es una
        instancia externa que se declaró como tal y **no renace**. Ésa es la
        divergencia que el CP1 midió rompiendo con
        `ValueError: shapes (31,31) (28,28)`: COCO se quedaba con la N de su W
        y Monitor crecía. Con el renacimiento, la N de COCO es siempre la de la
        W del ciclo vigente.

        `n_runs`, `seed` y `sampling_mode` **salen de la Config** (declarado,
        P9; `sampling_for("coco")` desde el 27 oct 2026): no son defaults de
        COCO, y son el **mismo** valor que lee Monitor y que lee la copia de W
        de `calibrate`, salvo que un driver declare uno propio (1c). Lo demás —`track_landscape`, `n_warmup`,
        `gamma`, umbrales— viene de `coco_config`.
        """
        if self._coco_config is None:
            return
        cfg = self._landscape_config
        kw = dict(self._coco_config)
        if cfg is not None:
            # 1c: un `n_runs` o una `seed` dentro de `coco_config` es un valor
            # **propio de este caso**, declarado por quien armó la corrida. Se
            # registra como tal y después se lee del lugar único, así que el
            # valor que llega a COCO y el que muestra la traza son el mismo.
            propios = {k: kw[k] for k in ("n_runs", "seed") if k in kw}
            if propios:
                cfg.declare_sampling_override(
                    "coco",
                    declared_by=(f"coco_config de MonitorService() en "
                                 f"{self._sitio_construccion}"),
                    **propios,
                )
            smp = cfg.sampling_for("coco")
            kw["n_runs"] = smp["n_runs"]
            kw["seed"]   = smp["seed"]
            kw.setdefault("sampling_mode", cfg.sampling_mode)
        else:
            kw.setdefault("n_runs", self._n_runs)
            kw.setdefault("seed", self._count_seed)
            kw.setdefault("sampling_mode", self._sampling_mode)
        # CP3 punto 2(b), delamor: el COCO nuevo **empieza con
        # landscape_history vacío**. No hereda la del ciclo anterior porque se
        # midió sobre otra W y no es comparable; el pasado queda en la traza
        # (el JSONL), así que no se pierde nada. Si coco_config la traía, se
        # descarta acá y se declara.
        kw.pop("landscape_history", None)
        # ── D4: la vara sale del lugar del estado, no de acá ───────────────
        # **Se pasan siempre los dos**, también cuando son el default de
        # `coco.py`: así el constructor de COCO **nunca los completa en
        # silencio** (delamor: *"nunca lo completa en silencio el argumento de
        # una función" EXACTO*). El `Threshold` dice si el número es `MEASURED`
        # o `DECLARED` y con qué causa, y eso va al panel.
        #
        # Si `coco_config` trajera un umbral, **gana la vara del estado**, que es
        # el único lugar donde la calibración vive (D3/D4). Hoy nadie lo pasa
        # —verificado—, y queda dicho para que no sea un descarte silencioso.
        vara = self._vara_del_coco(self.corpus.w_sha())
        kw["d_ckm_threshold"] = vara["d_ckm_threshold"].value
        kw["frac_rec_min"] = vara["frac_rec_min"].value
        # ── el default escalado a esta W (texto 39, 17 nov 2026) ───────────
        # Sólo cuando **los dos** vienen por default. Si `calibrate` midió uno,
        # rige `calibrate`; y en el caso mixto —uno medido y el otro no— no se
        # escala ninguno: un umbral de D de una calibración con un FR escalado
        # sería un par que nunca ocurrió, que es la misma razón por la que las
        # dos fracciones salen del mismo par calibrado.
        por_default = sum(
            1 for t in (vara["d_ckm_threshold"], vara["frac_rec_min"])
            if t is not None and t.provenance == DECLARED
        )
        kw["scale_defaults_to_w"] = por_default == 2
        self._coco_vara = vara
        anterior = self._thermostat
        self._thermostat = COCO(W=self.corpus.get_W(), **kw)
        # CP3 punto 3: el baseline se fija al nacer el ciclo, con Δ_r en cero
        # y por lo tanto W_eff = W.
        self._thermostat.fijar_baseline()
        self._coco_renacio = True
        self._coco_generacion += 1
        self._coco_id_anterior = id(anterior) if anterior is not None else None

    def _abrir_ciclo(
        self, sha_actual: str, causa: Optional[str] = None
    ) -> bool:
        cfg = self._landscape_config
        if cfg is None:
            return False

        if not cfg.ciclos:
            # Config construida antes de que W existiera — es el caso del
            # canal: el corpus arranca en acumulación y W aparece recién al
            # cruzar min_texts. El primer ciclo lo abre Monitor acá, con
            # causa "bootstrap": el primer rebuild no es degradación, es el
            # origen (PROPUESTA v5).
            return cfg.abrir_ciclo(
                self.corpus.get_W(), CAUSA_BOOTSTRAP, time.time()
            )

        vigente = cfg.ciclo_vigente
        if vigente.w_version_id == sha_actual:
            return False
        if causa is None:
            causa = "N" if vigente.N != len(self.corpus.get_nodes()) else "W_distinta"
        return cfg.abrir_ciclo(self.corpus.get_W(), causa, time.time())

    def trajectory(self) -> list:
        if not self._storage.exists():
            return []
        with open(self._storage) as f:
            return [json.loads(l) for l in f if l.strip()]

    def stop_signal(self, window: int = 5) -> dict:
        traj = self.trajectory()
        if len(traj) < 2:
            return {"signal": False, "reason": "trayectoria insuficiente"}

        recent   = traj[-window:]
        fi_vals  = [r["panel"]["fabrication_index"] for r in recent]
        D_vals   = [r["panel"]["D_ckm"]             for r in recent]
        fi_trend = fi_vals[-1] - fi_vals[0]
        # D_ckm None (baseline ≤ 1) en un extremo de la ventana: no hay
        # tendencia que medir y no hay señal.
        D_trend  = (D_vals[-1] - D_vals[0]
                    if D_vals[-1] is not None and D_vals[0] is not None else None)
        signal   = fi_trend > 0.05 and D_trend is not None and D_trend > 0.02

        return {
            "signal"   : signal,
            "fi_trend" : round(fi_trend, 4),
            "D_trend"  : round(D_trend,  4) if D_trend is not None else None,
            "direction": "CONVERGING" if fi_trend < -0.05 else "DIVERGING" if signal else "STABLE",
        }

    # ------------------------------------------------------------------
    # Operaciones internas
    # ------------------------------------------------------------------

    def _relax_orbit(self, sigma, W, max_iter: int = 200) -> tuple:
        """Órbita alcanzada — landscape_engine.relax_orbit."""
        return relax_orbit(sigma, W, max_iter)

    def _relax(self, sigma: np.ndarray, W: np.ndarray, max_iter: int = 200) -> np.ndarray:
        """
        Estado alcanzado tras max_iter pasos de relajación síncrona —
        landscape_engine.relax.

        max_iter 100 y 200 son ambos PARES: una órbita de periodo 2 devuelve
        la misma fase en los dos, y el test que separa los casos es 100
        contra 101. Medido así: en caso09_run2 natural, 136 de 200 runs NO
        llegan a punto fijo; en WARMUP_TEXTS, 141 de 200; en
        W_ckm_corpus_v2 (N=32), 3 de 200.
        """
        return relax(sigma, W, max_iter)


    def _combine_W_Delta(self, W: np.ndarray, Delta: np.ndarray) -> np.ndarray:
        """
        **W_eff = W + Δ_r, crudo.** Sin dividir por `max Δ_r` y sin ningún
        factor de W.

        **Decisión de delamor, 19 oct, después del CP1b:** *"dividir por el
        máximo re-escala, y lo único que cancela es la acumulación"*. Es la
        misma combinación que usa COCO (`coco.observe`), así que con la misma W
        y los mismos rechazos **es una sola W_eff**.

        **Lo que había antes y por qué se fue.** Hasta el 19 oct esto era
        `W + (Δ_r/max Δ_r) · media(W > 0)`: normalizaba Δ_r por su máximo y lo
        escalaba por la media de los pesos positivos de W. El propio docstring
        decía que la escala *"es una elección, no una consecuencia del rango de
        W"*. El CP1b lo midió sobre la W del CP1 y una secuencia fija de
        rechazos: con Δ_r acumulando sobre los mismos pares, la forma vieja
        **cicla** entre +0,017 y +0,039 y vuelve —el rechazo nuevo no suma,
        porque al crecer `max Δ_r` se re-escala todo— mientras la cruda llega a
        −1,63. Lo que la normalización cancelaba era la **acumulación**.
        **No queda compatibilidad hacia atrás:** lo medido bajo la forma vieja
        se reproduce desde su copia congelada en `process/`, no desde acá.

        W ∈ [−1, +1] (normalizado por CorpusService: (pos − neg)/max|·|) y
        Δ_r ∈ [0, ∞) son **conteos enteros**, así que con pocos rechazos Δ_r
        domina el orden de magnitud de W. **Eso ahora es la cantidad, no un
        efecto a corregir.**

        Con Δ en cero devuelve W, igual que antes. **Devuelve el mismo array,
        no una copia** (medido el 7 nov 2026, texto 28: `r is W` da True con
        Δ en cero y False con Δ ≠ 0). Quien mute el resultado en esa rama
        estaría mutando la W del corpus. Hoy nadie lo hace; queda dicho
        porque las dos ramas no devuelven la misma clase de objeto.
        """
        if Delta.max() == 0:
            return W
        return W + Delta

    def _rejected_pairs(self, sigma_p: np.ndarray, sigma_r: np.ndarray):
        """Pares que sigma_prompt declaró activos pero relax expulsó."""
        declared = np.where(sigma_p > 0)[0]
        rejected_nodes = set(np.where(sigma_r < 0)[0])
        pairs = []
        for i in range(len(declared)):
            for j in range(i + 1, len(declared)):
                ni, nj = declared[i], declared[j]
                if ni in rejected_nodes or nj in rejected_nodes:
                    pairs.append((int(ni), int(nj)))
        return pairs

    def _cS(self, sigma: np.ndarray, W: np.ndarray) -> float:
        ii, jj = np.triu_indices(len(sigma), k=1)
        return float(np.mean(W[ii, jj] * sigma[ii] * sigma[jj]))

    def _fabrication_index(self, sigma_p: np.ndarray, sigma_r: np.ndarray) -> float:
        """Fracción de nodos declarados activos que fueron rechazados."""
        declared = (sigma_p > 0).sum()
        if declared == 0:
            return 0.0
        rejected = ((sigma_p > 0) & (sigma_r < 0)).sum()
        return float(rejected / declared)

    def _D_ckm(self, W: np.ndarray) -> Optional[float]:
        """D_ckm es la formula canonica, landscape_engine.d_ckm:
        1 - ln N_eff / ln N_eff0. A_actual y A0 SON N_eff y N_eff0 — solo se
        llaman distinto: _count_attractors devuelve n_eff(basin_masses). Por
        eso el panel lleva el mismo numero en "D_ckm" y en "D_masa_cuencas".
        None si el baseline es <= 1. Aca vive lo que NO se unifica: de donde
        sale A0.

        A0 se fija en la primera llamada con corpus establecido (mode !=
        accumulation), se cuenta sobre _combine_W_Delta(W, Delta_r) — desde el
        19 oct, W + Delta_r **crudo**, la misma combinacion que COCO — y se
        resetea cuando W cambia. COCO fija el suyo sobre W sola y no lo
        resetea.

        **Lo que queda sin unificar, y es lo unico:** de donde sale el
        baseline. La W_eff ya es una sola (decision de delamor, 19 oct, tras
        el CP1b); el Delta tambien, mientras COCO no comprima. El baseline, no.
        """
        Delta    = self._Delta_r if self._Delta_r is not None else np.zeros_like(W)
        W_eff    = self._combine_W_Delta(W, Delta)
        A_actual = self._count_attractors(W_eff)
        if self._A0 is None:
            if A_actual == 0:
                return 0.0   # corpus vacío — diferir A0
            self._A0 = A_actual
        return d_ckm(A_actual, self._A0)

    def _condicion_W(self, W: np.ndarray, nodes: list) -> dict:
        """Bajo qué W y con qué muestreo se midió este panel."""
        W_eff = self._combine_W_Delta(W, self._Delta_r)
        return {
            "w_sha"         : self.corpus.w_sha(),
            "N"             : len(nodes),
            "n_runs"        : self._n_runs,
            "count_seed"    : self._count_seed,
            # qué cantidad hay bajo "D_ckm" — ausente en paneles históricos,
            # que llevan la forma por conteo. Ver landscape_engine.D_CKM_FORMA.
            # Clave **heredada** (no nació en el CP1): queda en castellano,
            # como el resto de `condicion_W`, hasta que se toque este panel.
            "D_ckm_forma"   : D_CKM_FORMA,
            "aislados_W"    : [nodes[i] for i in np.where(~W.any(axis=1))[0]],
            "aislados_W_eff": [nodes[i] for i in np.where(~W_eff.any(axis=1))[0]],
        }

    def _contexto_calibrate(self) -> dict:
        """
        La calibración **de esta W**, como contexto (texto 24, punto 3d).

        Monitor no regula nada con esto: lo lee del segmento del estado
        (`CKMlandscapeConfig.calibracion_de`) y lo deja en su panel para que
        una observación se pueda leer sabiendo si la W que se está midiendo
        estaba calibrada y con qué margen. **Quien usa la calibración para
        decidir es COCO**, por `_vara_del_coco`, igual que antes.

        **La ausencia se declara, no se rellena.** Si no hay calibración para
        esta W, `hay` es `False` con su causa y con cuántas entradas tiene el
        segmento: "no hay para esta W" y "no hay ninguna" son distintas.

        `margen_se_para` se lee **con los dos nombres**: desde el texto 24
        (punto 1) `calibrate` escribe `margen_se_para`, y un `state_dir` de
        antes puede traer `margen_separacion`. No se reescribe nada.
        """
        if self._landscape_config is None:
            return {"hay": False, "causa": "sin_landscape_config"}
        sha = self.corpus.w_sha()
        reg = self._landscape_config.calibracion_de(sha)
        n_en_el_segmento = len(self._landscape_config.calibraciones)
        if reg is None:
            return {
                "hay": False,
                "causa": ("segmento_vacio" if n_en_el_segmento == 0
                          else "sin_calibracion_para_esta_W"),
                "w_sha": sha,
                "cuantas_en_el_segmento": n_en_el_segmento,
            }
        cond = reg.get("condiciones") or {}
        curva = cond.get("curva") or []
        por_lambda = {float(p["lambda"]): p.get("n_eff") for p in curva}
        return {
            "hay": True,
            "w_sha": sha,
            "estado": reg.get("estado"),
            "causa": cond.get("causa"),
            "n_eff_lambda_0": por_lambda.get(0.0),
            "n_eff_lambda_1": por_lambda.get(1.0),
            "margen_se_para": cond.get("margen_se_para",
                                       cond.get("margen_separacion")),
            "n_runs": cond.get("n_runs"),
            "seed": cond.get("seed"),
            "cuantas_en_el_segmento": n_en_el_segmento,
            # Lo que Monitor hace con esto: nada. Queda escrito en el panel
            # para que no haga falta leer el código para saberlo.
            "usado_para_regular": False,
        }

    def _N_eff(self, W: np.ndarray) -> float:
        """
        N_eff sobre la misma W_eff que _D_ckm. Fija N_eff0 en la primera
        llamada del ciclo de W (como A0).

        **Devuelve el plug-in, que es el estimador operativo** y el que entra a
        `D_masa_cuencas`. Desde el texto 24 (2d) el muestreo pasa por
        `basin_counts` —un solo sorteo— y de esos mismos conteos sale también
        Simpson, que queda guardado para el panel con su causa. El número que
        esta función devuelve **no cambió**: `n_eff(cuentas/n)` es
        `n_eff(basin_masses(...))` sobre las mismas muestras, y `basin_masses`
        es hoy exactamente esa división.
        """
        Delta = self._Delta_r if self._Delta_r is not None else np.zeros_like(W)
        W_eff = self._combine_W_Delta(W, Delta)
        # Un solo sorteo, y ahora también para la estructura (17 nov 2026):
        # `basin_orbits` es el mismo recorrido que `basin_counts` hacía y
        # conserva **qué** órbita es cada conteo. De acá salen N_eff, Simpson,
        # las masas y la cadena de co-presencia del panel, sin una relajación
        # de más.
        orbitas = basin_orbits(
            W_eff, n_runs=self._n_runs, seed=self._count_seed,
            weighted=self._sampling_mode == "weighted",
            boltzmann=self._sampling_mode == "boltzmann",
            n_warmup=self._n_warmup,
            full_space=self._sampling_mode == "full_space",
        )
        self._basin_orbits = orbitas
        self._W_eff_medida = W_eff
        cuentas = np.array(sorted(orbitas.values(), reverse=True), dtype=np.int64)
        n_muestras = int(cuentas.sum())
        masas = cuentas.astype(float) / n_muestras
        self._masas_cuencas = masas
        valor = n_eff(masas)
        self._n_eff_simpson, self._n_eff_simpson_causa = n_eff_simpson(cuentas)
        # señal de saturación — continua, sin umbral: cerca de 1, N_eff es del
        # muestreo y no del paisaje. TASK_n_runs_panel_saturacion_v1.
        self._saturacion = {
            "N_eff_sobre_n_runs" : round(valor / self._n_runs, 4),
            "orbitas_unicas_frac": round(float(np.mean(masas * self._n_runs < 1.5)), 4),
        }
        if self._N_eff0 is None:
            self._N_eff0 = valor
            # El baseline de Simpson se fija en el **mismo** muestreo que el
            # del plug-in. Recalcularlo después sería otro sorteo.
            self._N_eff0_simpson = self._n_eff_simpson
            self._N_eff0_simpson_causa = self._n_eff_simpson_causa
        return valor



    def _second_measure(self, W_eff: Optional[np.ndarray]) -> dict:
        """
        **La otra medida**, al lado de la operativa. Reporta; no regula.

        delamor, 16 nov 2026: *"el plug-in puede usar antes, como sorteo de
        estados iniciales, la banda o todo el espacio. El criterio es el mismo
        que plug-in vs Simpson: VAN los dos"*.

        Son **dos elecciones en serie**: primero la **medida** —qué masas se
        miden: la banda de 30–70% (`sample_s0`) o la uniforme sobre todo
        `{+1,−1}^N` (`sample_s0_full_space`), que da el volumen geométrico—, y
        después el **estimador** sobre esas masas: plug-in o Simpson. El panel
        ya llevaba los dos estimadores desde el 23 oct; esto agrega la segunda
        medida.

        **La operativa no cambia:** sigue siendo la banda con el plug-in, como
        desde el 28 oct 2026. Este bloque mide **la otra**, la que el panel no
        usa, con la misma `seed` y el mismo `n_runs`, y la deja al lado. Qué
        combinación es la operativa se mueve con el switch
        (`sampling_mode="full_space"`), y **no se movió acá**.

        **Cuesta un sorteo entero**: son `n_runs` relajaciones más por
        evaluación. El costo va medido en `field_metrics_seconds`, y es el
        número con el que se decide si hace falta bajarle la frecuencia.
        """
        if W_eff is None:
            return {"causa": "todavía no hubo sorteo en esta evaluación",
                    "usado_para_regular": False}
        operativa = self._sampling_mode
        otra = "uniform" if operativa == "full_space" else "full_space"
        t = time.perf_counter()
        cuentas, n = basin_counts(
            W_eff, n_runs=self._n_runs, seed=self._count_seed,
            weighted=otra == "weighted",
            boltzmann=otra == "boltzmann",
            n_warmup=self._n_warmup,
            full_space=otra == "full_space",
        )
        self._field_metrics_seconds["second_measure"] = round(
            time.perf_counter() - t, 6)
        masas = cuentas.astype(float) / n
        simpson, causa = n_eff_simpson(cuentas)
        return {
            "measure": otra,
            "measure_operativa": operativa,
            "que_es": ("todo el espacio: cada nodo ±1 con p=½"
                       if otra == "full_space"
                       else "la banda: 30–70% de nodos activos"),
            "N_eff": round(float(n_eff(masas)), 4),
            "N_eff_simpson": round(simpson, 4) if simpson is not None else None,
            "N_eff_simpson_causa": causa,
            "n_orbitas": int(cuentas.size),
            "n_runs": self._n_runs,
            "seed": self._count_seed,
            "usado_para_regular": False,
        }

    #: Cada cuántas evaluaciones se mide `basin_distance`. **1 sería cada una.**
    #: Medido en el vivo del 17 nov 2026: 66,9 ms de mediana y 235 ms de pico,
    #: el 95% del bloque de métricas. Con 5, baja a ~13 ms por evaluación y la
    #: serie sigue teniendo un punto cada ~2,5 minutos de corrida.
    BASIN_DISTANCE_CADA = 5

    # ── las métricas que entraron el 17 nov 2026 ─────────────────────────────

    def _field_metrics(
        self,
        W: np.ndarray,
        nodes: list,
        sigma_relaxed: Optional[np.ndarray] = None,
    ) -> dict:
        """
        El bloque de las métricas que **reportan y no regulan**.

        `TASK_metrics_integration_v1` (17 nov 2026), con la decisión de
        delamor del mismo día: *"las quiero a todas en el instrumento… se
        calcula correctamente, se reporta, funciona"*. Nada de lo que sale de
        acá entra a COCO, a `calibrate`, al gate de los vivos ni a la línea
        del campo que lee un device: **todo lleva `usado_para_regular: False`**
        y hay un test que lo verifica para cada cantidad.

        Dos partes:

        - **`w_only`** — los criterios D.1–D.5 de CRITERIOS: dependen sólo de
          W, no muestrean y no arrastran ninguna condición de la sección C.
          D.5 usa como muestras las **órbitas que ya se sortearon**, no unas
          nuevas.
        - **`basin_structure`** — la cadena de co-presencia pesada por masa,
          sobre el mapa órbita → conteo que `_N_eff` dejó: `attractor_stats`
          con `node_presence` pesada (C.4), las **dos** coercividades (la `D4`
          de septiembre, con dos nombres), las oposiciones con su umbral
          declarado (C.5) y `T_k` con su orientación dicha (C.3).

        **El costo se mide acá mismo** —la regla de la TASK es que el vivo
        tenga que seguir corriendo— **y no va en el panel**: va en la línea de
        la trayectoria, como `field_metrics_seconds`, al lado de
        `evaluation_seconds` y `coco_seconds`. La razón la encontró un test:
        un reloj adentro del panel lo vuelve **distinto en cada corrida**, y
        `test_monitor_no_cambia_ninguna_cantidad_suya_al_leer_el_contexto`
        compara el panel consigo mismo. En este repo los relojes ya vivían al
        nivel del registro; lo que faltaba era que yo lo mirara antes.

        Si el bloque no se puede armar —no hubo sorteo todavía—, devuelve
        `causa` y no un cero.
        """
        t_total = time.perf_counter()
        seconds: dict = {}
        self._n_evaluaciones += 1

        W = np.asarray(W, dtype=float)
        sigmas = None
        if self._basin_orbits:
            # Las σ que D.5 mira son los estados de las órbitas alcanzadas: ya
            # están, y mirarlas no cuesta ninguna relajación nueva.
            sigmas = [
                np.frombuffer(estado, dtype=np.float64)
                for orbita in self._basin_orbits
                for estado in sorted(orbita)
            ]

        t = time.perf_counter()
        w_only = {
            "frustration_index": frustration_index(W),
            "negative_weight_fraction": negative_weight_fraction(W),
            "spectrum": spectrum(W),
            "marginal_cv": marginal_cv(W),
            "exactness": exactness_diagnostics(W, sigmas),
        }
        seconds["w_only"] = round(time.perf_counter() - t, 6)

        salida = {
            "w_only": w_only,
            "basin_structure": None,
            "usado_para_regular": False,
            "causa": None,
        }

        if not self._basin_orbits:
            salida["causa"] = "todavía no hubo sorteo de cuencas en esta evaluación"
            seconds["total"] = round(time.perf_counter() - t_total, 6)
            self._field_metrics_seconds = seconds
            return salida

        t = time.perf_counter()
        claves = orbit_node_weights(self._basin_orbits)
        seconds["orbit_node_weights"] = round(time.perf_counter() - t, 6)

        N = len(nodes)
        t = time.perf_counter()
        stats = attractor_stats(claves, N)
        seconds["attractor_stats"] = round(time.perf_counter() - t, 6)

        t = time.perf_counter()
        por_clusters = copresence_cluster_coercivity(claves, list(nodes), W)
        seconds["copresence_cluster_coercivity"] = round(time.perf_counter() - t, 6)

        t = time.perf_counter()
        por_corte = spectral_cut_coercivity(W, list(nodes))
        seconds["spectral_cut_coercivity"] = round(time.perf_counter() - t, 6)

        t = time.perf_counter()
        oposiciones = perfect_oppositions(claves, list(nodes))
        seconds["perfect_oppositions"] = round(time.perf_counter() - t, 6)

        t_k = (top_k_mass(self._masas_cuencas)
               if self._masas_cuencas is not None else None)

        # ── d(σ): cada cuántas evaluaciones, y por qué ─────────────────────
        # `TASK_metrics_integration_v1`, punto 3: *"declará cada cuántas
        # evaluaciones se calcula, si su costo lo pide"*. **Su costo lo pidió,
        # medido en el vivo del 17 nov 2026**: mediana **66,9 ms** y pico
        # **235 ms**, el 95% del bloque entero y la mitad de la evaluación.
        #
        # Lo que lo hizo visible es que la medición previa (17 nov, sobre una
        # W de prueba) dio **0,17 ms**: ahí σ caía pegado a la frontera y
        # `basin_distance` cortaba en el primer flip. Con una σ adentro de su
        # cuenca busca hasta `k_max`, y eso es otro orden.
        #
        # Se calcula **una de cada `BASIN_DISTANCE_CADA`**. La cantidad no
        # cambia: cambia cada cuánto se mide, y el panel lo dice en vez de
        # dejar un hueco. Reversible poniendo la constante en 1.
        distancia = None
        if (sigma_relaxed is not None and self._W_eff_medida is not None
                and self._n_evaluaciones % self.BASIN_DISTANCE_CADA == 0):
            t = time.perf_counter()
            d = basin_distance(np.asarray(sigma_relaxed, dtype=float),
                               self._W_eff_medida)
            # "d de N": la distancia no se normaliza, y viaja con el N y el
            # k_max contra los que se la lee (CRITERIOS, y el punto 3 de la
            # TASK).
            distancia = {**d, "N": N, "cada": self.BASIN_DISTANCE_CADA,
                         "usado_para_regular": False}
            seconds["basin_distance"] = round(time.perf_counter() - t, 6)
        elif sigma_relaxed is not None:
            distancia = {
                "causa": (f"no se mide en esta evaluación: se calcula una de "
                          f"cada {self.BASIN_DISTANCE_CADA} por su costo "
                          f"(medido en el vivo del 17 nov: 67 ms de mediana)"),
                "cada": self.BASIN_DISTANCE_CADA,
                "usado_para_regular": False,
            }

        salida["basin_structure"] = {
            "attractor_stats": stats,
            "copresence_cluster_coercivity": por_clusters,
            "spectral_cut_coercivity": por_corte,
            "perfect_oppositions": oposiciones,
            "top_k_mass": t_k,
            "basin_distance": distancia,
            "n_orbitas": len(self._basin_orbits),
            "n_claves_de_nodos": len(claves),
            "usado_para_regular": False,
        }
        seconds["total"] = round(time.perf_counter() - t_total, 6)
        self._field_metrics_seconds = seconds
        return salida

    # ── Paisaje — delegado en landscape_engine ───────────────────────────
    # Cierra la duplicación que REG_monitor_service_unificar_rutinas_v1 dejó
    # declarada: la opción C había copiado estas rutinas desde coco.py. Ahora
    # viven una sola vez en services/landscape_engine.py y los dos servicios
    # delegan.
    #
    # Acá decía "lo que NO se unifica es _combine_W_Delta: la W sobre la que
    # cuenta cada instrumento es lo que los distingue". Eso valió hasta el 19
    # oct 2026: desde el CP1b los dos combinan W + Delta_r crudo y la W_eff es
    # UNA SOLA (ver _combine_W_Delta). Lo que sigue sin unificarse es el
    # baseline, que está en _D_ckm. Corregido el 7 nov 2026, texto 28.
    # Ver docs/tasks/TASK_landscape_engine_v1.md.

    def _node_probs(self, W_eff: np.ndarray, weighted: bool) -> Optional[np.ndarray]:
        """Distribución de nodos para sigma_0 — landscape_engine.node_probs."""
        return node_probs(W_eff, weighted)

    def _beta_c_landscape(self, W_eff: np.ndarray) -> Optional[float]:
        """β_c de muestreo del paisaje — landscape_engine.beta_c_landscape."""
        return beta_c_landscape(W_eff)

    def _sample_s0(self, rng, N: int, probs: Optional[np.ndarray]) -> np.ndarray:
        """sigma_0 con 30-70% activos — landscape_engine.sample_s0."""
        return sample_s0(rng, N, probs)

    def _boltzmann_warmup(self, rng, sigma: np.ndarray, W_eff: np.ndarray,
                          beta: float, n_warmup: int) -> np.ndarray:
        """Calentamiento estocástico — landscape_engine.boltzmann_warmup."""
        return boltzmann_warmup(rng, sigma, W_eff, beta, n_warmup)

    def _count_attractors(
        self,
        W        : np.ndarray,
        weighted : Optional[bool] = None,
        boltzmann: Optional[bool] = None,
        n_warmup : Optional[int]  = None,
    ) -> float:
        """
        N_eff en n_runs reinicios sobre W — landscape_engine.count_attractors,
        que devuelve n_eff(basin_masses) y conserva el nombre por regresión.
        Los tres modos de muestreo de sigma_0 están documentados en
        landscape_engine.deprecated_count_attractors.

        weighted/boltzmann en None toman self._sampling_mode. Pasarlos
        explicitos permite un conteo puntual en otro modo sin cambiar la
        configuracion del servicio.
        """
        if weighted is None and boltzmann is None:
            weighted  = self._sampling_mode == "weighted"
            boltzmann = self._sampling_mode == "boltzmann"
        else:
            weighted  = bool(weighted)
            boltzmann = bool(boltzmann)

        return count_attractors(
            W, n_runs=self._n_runs, seed=self._count_seed,
            weighted=weighted, boltzmann=boltzmann,
            n_warmup=n_warmup if n_warmup is not None else self._n_warmup,
        )


    def _persist(self, text: str, panel: dict,
                 device_id: Optional[str] = None,
                 evaluation_seconds: Optional[float] = None,
                 coco_seconds: Optional[dict] = None,
                 field_metrics_seconds: Optional[dict] = None) -> None:
        """
        Escribe la línea de trayectoria de una evaluación.

        `evaluation_seconds` (texto 27, punto 2, 7 nov 2026) — **cuánto tardó
        esta evaluación de Monitor**, en segundos:

        - **desde** la primera línea del cuerpo de `evaluate()` **hasta** el
          instante anterior a escribir esta línea. Incluye la extracción de
          σ, la relajación, Δ_r, el panel entero y el panel de COCO con el
          presente vertical. **No** incluye la escritura del archivo, porque
          el valor tiene que estar antes de escribirlo.
        - con `time.monotonic()`, que es el mismo reloj con el que se mide
          la calibración (`ckm_monitor.py:773`) y no se mueve si cambia la
          hora del sistema. Redondeado a 6 decimales.
        - **no es `duration_s`**, y el nombre es a propósito: en
          `device_log.jsonl` ese nombre es el presupuesto declarado de la
          corrida (`DURATION`), no una medición, y el 6 nov eso hizo que yo
          reportara "la duración de la vuelta" leyendo un número que nadie
          había medido (BANDEJA, texto 26, divergencia 2).

        `None` cuando quien llama no lo midió: la clave entonces **no se
        escribe**, en vez de escribirse en null. Una línea sin la clave es
        una evaluación de antes del 7 nov 2026 o de un llamador que no
        cronometra; una línea con la clave en null sería una medición que
        dio null, que no existe.

        `coco_seconds` — **los tramos de COCO de esta misma evaluación**, con
        el mismo reloj y el mismo criterio de ausencia. Un dict con las
        claves que hayan corrido:

        - `observe` — `COCO.observe(Δ_r)`, donde COCO regula su
          representación. **Sólo si hay COCO** (`thermostat is not None`);
        - `panel` — `_coco_panel(W)`. **Está siempre**, también con
          `thermostat=None`: sin COCO el panel igual se arma, y dice que no
          hay COCO. Ese trabajo existe y el reloj lo mide;
        - `presente_vertical` — `_panel_presente_vertical(nodes)`, **sólo si
          COCO quedó conectado** en este panel.

        **Son tres y no uno a propósito.** COCO no tiene línea de trayectoria
        propia —lo que se persiste de COCO siempre vivió en la línea de
        Monitor, que es donde delamor lo ubicó— y dentro de `evaluate()` su
        trabajo no es un intervalo sino tres tramos separados por código de
        Monitor. Sumarlos y llamar al resultado "la evaluación de COCO"
        sería decidir qué cuenta como COCO; medir cada tramo con su nombre
        no decide nada y no pierde nada: quien quiera la suma la hace.
        `{}` cuando COCO no está (`thermostat=None`): entonces la clave no
        se escribe, por la misma razón que arriba.

        `field_metrics_seconds` (17 nov 2026) — **cuánto costó cada métrica
        del bloque `field_metrics`**, con el mismo criterio de ausencia. Mismo
        motivo que los otros dos y uno más: esas métricas entraron con la
        condición de que el vivo siga corriendo, así que su costo tiene que
        poder leerse de la traza sin instrumentar nada.

        **Los relojes no van adentro del panel**, y esto es por qué: el panel
        se compara consigo mismo —hay un test que verifica que leer el
        segmento de `calibrate` no mueve ninguna cantidad—, y un número que
        cambia en cada corrida rompe esa comparación. El reloj mide la
        evaluación; el panel describe el campo.
        """
        t = len(self.trajectory())
        linea = {"t": t, "device_id": device_id, "text": text[:80],
                 "panel": panel}
        if evaluation_seconds is not None:
            linea["evaluation_seconds"] = evaluation_seconds
        if coco_seconds:
            linea["coco_seconds"] = coco_seconds
        if field_metrics_seconds:
            linea["field_metrics_seconds"] = field_metrics_seconds
        with open(self._storage, "a") as f:
            f.write(json.dumps(linea) + "\n")


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import tempfile, os
    from coco import COCO

    tmp_corpus  = tempfile.mktemp(suffix=".json")
    tmp_monitor = tempfile.mktemp(suffix=".jsonl")

    # 1. Construir corpus
    corpus = CorpusService(storage_path=tmp_corpus, min_texts=5, top_k=10)
    corpus.ingest([
        "gun control reduces violence and saves lives",
        "the second amendment protects the right to bear arms",
        "background checks prevent criminals from buying weapons",
        "assault weapons bans reduce mass shootings",
        "gun rights are constitutional rights not subject to restriction",
        "mental health is the real cause of gun violence",
        "armed citizens deter crime and protect communities",
    ])
    print(f"T1 corpus: {corpus.status()}")
    assert corpus.mode == "evaluation", "FAIL T1"

    # T2 — sin thermostat: panel["thermostat"] == None
    monitor = MonitorService(corpus, storage_path=tmp_monitor)
    r = monitor.evaluate("gun control laws reduce violence")
    assert r["thermostat"] is None, "FAIL T2"
    print("T2 OK — sin thermostat, panel['thermostat']=None")

    os.unlink(tmp_monitor)
    tmp_monitor = tempfile.mktemp(suffix=".jsonl")

    # T3 — con thermostat: panel incluye zone y beta
    th = COCO(W=corpus.get_W(), n_runs=30, seed=0)
    monitor2 = MonitorService(corpus, storage_path=tmp_monitor, thermostat=th)

    prompts = [
        ("gun control laws reduce violence",           "deviceA"),
        ("chocolate ice cream prevents gun violence",  "deviceB"),  # fabricado
        ("rights protected by constitution",           "deviceA"),
        ("mental health backgrosund checks reduce crime","deviceB"),
    ]

    print("\n=== T3 evaluaciones con thermostat + device_id ===")
    for text, device in prompts:
        r = monitor2.evaluate(text, device_id=device)
        ts = r["thermostat"]
        print(f"  [{device}] fi={r['fabrication_index']}  zone={ts['zone']}  betsa={ts['beta']['devices']}")

    # T4 — beta_status refleja historial por device
    beta = th.beta_status()
    assert "deviceA" in beta["devices"] or "deviceB" in beta["devices"]
    print(f"\nT4 OK — beta_status: {beta}")

    # T5 — Δ_r de Monitor y Δ_r_compresiones de COCO: objetos distintos
    d_monitor  = monitor2._Delta_r.sum()
    d_thermo   = th.delta_state().sum()
    print(f"\nT5 Delta — monitor={d_monitor:.4f}  thermostat={d_thermo:.4f}")
    print(f"   divergen={'SI' if abs(d_monitor - d_thermo) > 1e-6 else 'NO (ambos en 0)'}")

    # T6 — stop_signal independiente del thermostat
    sig = monitor2.stop_signal()
    assert "signal" in sig and "direction" in sig, "FAIL T6"
    print(f"\nT6 OK — stop_signal: {sig}")

    os.unlink(tmp_corpus)
    os.unlink(tmp_monitor)
    print("\nTodos los tests OK")
