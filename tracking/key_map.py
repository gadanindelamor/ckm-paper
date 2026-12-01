"""El mapa **medido** clave → gráfico, y las ausencias declaradas.

**No es un diseño: es una medición.** Cada `path` de este archivo se midió el
17 nov 2026 sobre la traza del vivo del 16 nov
(`process/serie2_caso0_20261116T034400Z/`), contando en cuántos registros
aparece. Lo que la TASK nombra y la traza no trae está en `ABSENCES`, con lo
que se midió y desde dónde se miró — no se recalcula ni se rellena con cero.

El `role` de cada cantidad sale de la columna *"necesita o reporta"* de
`docs/tasks/REPORT_metrics_inventory_v1.md` (16 nov):

- `regulates` — el instrumento la necesita para funcionar (COCO, `calibrate`,
  la regla de empate);
- `reports` — sólo reporta; en el panel va con `usado_para_regular: False`;
- `condition` — no es una métrica: es la condición de la medición
  (`saturacion`, `condicion_W`);
- `trace` — es traza de la corrida (ticks, mensajes, decisiones), no una
  cantidad del modelo.

**Un nombre que no se usa.** En la traza, el bloque de COCO se escribe bajo la
clave `panel.thermostat`. "Thermostat" es el nombre anterior y es Babel: COCO
es un regulador (`readme/CONVENTIONS.md`, WORKFLOW §9.15). La clave no se
renombra —la traza fechada no se reescribe, y renombrarla es tocar el
instrumento— así que acá se lee por su clave y **se muestra con el nombre
vigente**. Es lo que hace `SOURCE_NOTES`.

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

from dataclasses import dataclass, field

#: La corrida sobre la que se midió el mapa original (17 nov 2026).
RUN_16NOV = "process/serie2_caso0_20261116T034400Z"
#: Lo que entró al panel el 17 nov 2026: medido sobre un panel de ese día.
PANEL_17NOV = "un panel del 17 nov 2026 (posterior al vivo del 16)"
#: Lo que entró con el texto 39 (el default de COCO por W), el 18 nov 2026.
PANEL_TEXTO39 = "un panel del 18 nov 2026 (texto 39, posterior a los dos vivos)"

MONITOR = "monitor_trajectory.jsonl"
DECISIONS = "device_decisions.jsonl"
MESSAGES = "channel_messages.jsonl"
TICKS = "channel_ticks.jsonl"
REBUILDS = "rebuild_decisions.jsonl"
CALLS = "call_filter_records.jsonl"

ROLE_LABELS = {
    "regulates": "el instrumento la necesita para funcionar",
    "reports": "sólo reporta (usado_para_regular: False)",
    "condition": "condición de la medición, no una métrica",
    "trace": "traza de la corrida",
}

SOURCE_NOTES = {
    "panel.thermostat": (
        "en la traza, el bloque de COCO se escribe bajo la clave "
        "`panel.thermostat`; el nombre vigente es COCO, regulador"
    ),
}


@dataclass(frozen=True)
class SeriesSpec:
    """Una serie: de qué archivo, qué clave, qué rol, y cuántas veces se midió."""

    label: str
    source: str
    path: str
    role: str
    measured: str
    note: str = ""


@dataclass(frozen=True)
class ChartSpec:
    """Un gráfico. `representation` dice cómo se representa, y va en la figura."""

    chart_id: str
    title: str
    what: str
    x_axis: str
    x_key: str
    series: tuple[SeriesSpec, ...] = ()
    scale: str = "lineal"
    kind: str = "line"
    representation: str = ""
    bands: tuple[SeriesSpec, ...] = ()
    marks: tuple[SeriesSpec, ...] = ()
    notes: tuple[str, ...] = field(default_factory=tuple)
    #: **Sobre qué corrida se midieron estas claves.** No es decorativo: el
    #: test que ata el mapa a la traza sólo puede exigir las claves medidas
    #: sobre esa corrida. Lo que entró al panel el 17 nov 2026 se midió sobre
    #: un panel de ese día y en el vivo del 16 nov sale como **ausencia**,
    #: porque esas evaluaciones son anteriores a esas métricas.
    measured_on: str = RUN_16NOV


@dataclass(frozen=True)
class Absence:
    """Lo que se nombró y la traza no trae. Se escribe, no se grafica."""

    what: str
    measured: str
    looked_from: str


DIVERSITY = ChartSpec(
    chart_id="diversity",
    title="La diversidad — N_eff y su Simpson",
    what="cuántas cuencas distintas sostiene el campo, por los dos estimadores",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="escala lineal; los puntos son las 42 evaluaciones, no el tiempo del canal",
    series=(
        SeriesSpec("N_eff (plug-in, el operativo)", MONITOR, "panel.N_eff", "regulates", "42/42"),
        SeriesSpec("N_eff Simpson", MONITOR, "panel.N_eff_simpson", "reports", "42/42",
                   "ningún umbral usa Simpson; va al lado, decidido el 23 oct"),
        SeriesSpec("N_eff0 (la referencia del ciclo)", MONITOR, "panel.N_eff0", "regulates", "42/42"),
        SeriesSpec("N_eff0 Simpson", MONITOR, "panel.N_eff0_simpson", "reports", "42/42"),
    ),
)

DISTANCE = ChartSpec(
    chart_id="distance",
    title="La distancia al suelo — D_ckm y D_masa_cuencas",
    what="D_ckm = 1 − ln A / ln A0; negativa quiere decir que el campo se abrió",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="escala lineal; el 0 va marcado, porque el signo es la lectura",
    series=(
        SeriesSpec("D_ckm", MONITOR, "panel.D_ckm", "regulates", "42/42"),
        SeriesSpec("D_ckm (el de COCO)", MONITOR, "panel.thermostat.D_ckm", "regulates", "42/42",
                   "las dos instancias de D_ckm no están unificadas: sus baselines difieren por diseño (paper §8)"),
        SeriesSpec("D_masa_cuencas", MONITOR, "panel.D_masa_cuencas", "reports", "42/42"),
        SeriesSpec("umbral D_CKM_THRESHOLD", MONITOR, "panel.coco.thresholds.D_CKM_THRESHOLD",
                   "regulates", "42/42", "calibrado; es la línea que COCO compara"),
    ),
)

COHESION = ChartSpec(
    chart_id="cohesion",
    title="La cohesión — c_S",
    what="el c(S) del panel, y el c(S) antes y después de cada compresión",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="escala lineal; cS_antes/cS_despues sólo existen en las evaluaciones con compresión",
    series=(
        SeriesSpec("c_S (panel)", MONITOR, "panel.c_S", "reports", "42/42",
                   "se calcula y no viaja al device (P38, transporte)"),
        SeriesSpec("cS antes de comprimir", MONITOR,
                   "panel.thermostat.landscape_delta.cS_antes", "regulates", "18/42"),
        SeriesSpec("cS después de comprimir", MONITOR,
                   "panel.thermostat.landscape_delta.cS_despues", "regulates", "18/42"),
    ),
)

ABSORBED = ChartSpec(
    chart_id="absorbed",
    title="Lo que el campo absorbe — los Δ_r",
    what="Δ_r entra a W_eff: no es un reporte, el instrumento lo necesita",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="escala lineal; las cuatro cantidades comparten eje y tienen unidades distintas",
    series=(
        SeriesSpec("Delta_r_sum", MONITOR, "panel.Delta_r_sum", "regulates", "42/42"),
        SeriesSpec("Delta_r_torsion_sum", MONITOR, "panel.Delta_r_torsion_sum", "regulates", "42/42"),
        SeriesSpec("n_torsion", MONITOR, "panel.n_torsion", "regulates", "42/42"),
        SeriesSpec("n_rejected_pairs", MONITOR, "panel.n_rejected_pairs", "regulates", "42/42"),
        SeriesSpec("fabrication_index", MONITOR, "panel.fabrication_index", "reports", "42/42",
                   "se calcula y no viaja al device (P38)"),
    ),
)

COCO = ChartSpec(
    chart_id="coco",
    title="COCO — conexión, zona, señal y disparos",
    what="si estuvo conectado, en qué zona, qué señal de temperatura y cuándo comprimió",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation=(
        "las franjas de color son la zona y la señal; las marcas son las "
        "evaluaciones con stop_applied; triggers es un contador que se "
        "reinicia en cada generación de COCO"
    ),
    series=(
        SeriesSpec("triggers (acumulado en la generación)", MONITOR, "panel.coco.triggers",
                   "regulates", "42/42",
                   "se reinicia cuando COCO renace: el último valor no es el total de la corrida"),
        SeriesSpec("generación de COCO", MONITOR, "panel.coco.generation", "trace", "42/42"),
        SeriesSpec("conectado", MONITOR, "panel.coco.connected", "trace", "42/42"),
        SeriesSpec("frac_rec", MONITOR, "panel.thermostat.frac_rec", "regulates", "42/42"),
        SeriesSpec("umbral FRAC_REC_MIN", MONITOR, "panel.coco.thresholds.FRAC_REC_MIN",
                   "regulates", "42/42"),
    ),
    bands=(
        SeriesSpec("zona", MONITOR, "panel.thermostat.zone", "regulates", "42/42"),
        SeriesSpec("señal de temperatura", MONITOR, "panel.thermostat.temp_signal.signal",
                   "reports", "42/42"),
    ),
    marks=(
        SeriesSpec("compresión aplicada", MONITOR, "panel.thermostat.stop_applied",
                   "regulates", "42/42"),
    ),
    notes=(
        "`triggers` vuelve a 0 en cada generación: para el total de la corrida "
        "se cuentan las evaluaciones con `stop_applied`.",
        "`panel.Delta_r_reset` no es un número ni un nulo: es un texto, "
        "`\"nodos\"`, en 4 de 42 — y las 4 caen en la primera evaluación de "
        "cada generación nueva de COCO (t = 11, 15, 25, 35). En las otras 38 "
        "vale `None`. Medido el 17 nov 2026.",
    ),
)

REBUILDS_CHART = ChartSpec(
    chart_id="rebuilds",
    title="Los rebuilds y la calibración",
    what="cuándo se reconstruyó W, con su causa, y el tamaño del corpus",
    x_axis="tick del canal",
    x_key="tick",
    representation="líneas verticales donde ocurrió un rebuild; la causa va escrita al lado",
    series=(
        SeriesSpec("corpus_size", REBUILDS, "corpus_size", "trace", "29/29"),
        SeriesSpec("message_count", REBUILDS, "message_count", "trace", "29/29"),
        SeriesSpec("ciclos sin rebuild", REBUILDS, "ciclos_sin_rebuild", "trace", "29/29"),
    ),
    marks=(
        SeriesSpec("rebuild ocurrido", REBUILDS, "ocurrio", "regulates", "29/29"),
    ),
    notes=(
        "`w_sha_antes` y `w_sha_despues` se escriben **sólo cuando hubo "
        "rebuild**: 4 y 5 de 29. En el resto valen `None`. Medido el 17 nov 2026.",
    ),
)

DEVICES = ChartSpec(
    chart_id="devices",
    title="Los devices — qué decidió cada uno",
    what="INTERACT, OP_SILENCE, SKIP, LEAVE y UNKNOWN por device, y sus vueltas",
    x_axis="tick del canal",
    x_key="tick",
    kind="devices",
    representation="una fila por device; cada decisión es una marca en su tick",
    series=(
        SeriesSpec("decisión", DECISIONS, "decision", "trace", "652/652"),
        SeriesSpec("device", DECISIONS, "device_id", "trace", "652/652"),
        SeriesSpec("vuelta", DECISIONS, "vuelta", "trace", "652/652"),
        SeriesSpec("llamadas al LLM", DECISIONS, "llamadas_llm", "trace", "652/652"),
        SeriesSpec("errores del LLM", DECISIONS, "errores_llm", "trace", "652/652"),
        SeriesSpec("ilegibles", DECISIONS, "ilegibles", "trace", "652/652"),
    ),
)

CHANNEL = ChartSpec(
    chart_id="channel",
    title="El canal — mensajes y crecimiento del corpus",
    what="cuántos mensajes puso cada device, y cómo creció el corpus",
    x_axis="tick del canal",
    x_key="tick",
    kind="channel",
    representation="barras por device y una línea acumulada de mensajes en el canal",
    series=(
        SeriesSpec("mensajes en el canal", TICKS, "n_mensajes", "trace", "550/550"),
        SeriesSpec("autor del mensaje", MESSAGES, "device_id", "trace", "75/75"),
    ),
)

VERTICAL = ChartSpec(
    chart_id="vertical",
    title="El presente vertical",
    what="a qué órbita cae cada texto hoy, en total y por autor",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="escala lineal; es una foto del corpus en cada evaluación, no una serie del modelo",
    series=(
        SeriesSpec("N_eff vertical (sobre W)", MONITOR,
                   "panel.coco.presente_vertical.sobre_W.n_eff_vertical", "reports", "42/42"),
        SeriesSpec("N_eff vertical (sobre W de COCO)", MONITOR,
                   "panel.coco.presente_vertical.sobre_W_coco.n_eff_vertical", "reports", "42/42"),
        SeriesSpec("D_vertical", MONITOR,
                   "panel.coco.presente_vertical.D_vertical", "reports", "42/42"),
        SeriesSpec("órbitas distintas (sobre W)", MONITOR,
                   "panel.coco.presente_vertical.sobre_W.n_orbitas", "reports", "42/42"),
    ),
    notes=(
        "`usado_para_regular: False`, y hay un test que lo sostiene "
        "(`test_observe_no_usa_el_presente_vertical`).",
        "Sus cinco sesgos están declarados en el docstring de `landscape_engine`.",
    ),
)

VERTICAL_BY_AUTHOR = ChartSpec(
    chart_id="vertical_by_author",
    title="El presente vertical por autor",
    what="el mismo corte, partido por device (14 nov)",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    kind="by_author",
    representation="una línea por autor; el autor sale de la clave del diccionario, no de una lista fija",
    series=(
        SeriesSpec("n_eff_vertical por autor", MONITOR,
                   "panel.coco.presente_vertical.por_autor.sobre_W.autores", "reports", "42/42"),
    ),
)

CONDITION = ChartSpec(
    chart_id="condition",
    title="La condición de la medición",
    what="saturación y condición de W, al lado de N_eff — no son métricas",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="escala lineal; las dos fracciones van en 0–1 y N_eff en su propia escala",
    series=(
        SeriesSpec("N_eff / n_runs", MONITOR, "panel.saturacion.N_eff_sobre_n_runs",
                   "condition", "42/42"),
        SeriesSpec("órbitas únicas (fracción)", MONITOR, "panel.saturacion.orbitas_unicas_frac",
                   "condition", "42/42"),
        SeriesSpec("N de W", MONITOR, "panel.condicion_W.N", "condition", "42/42"),
        SeriesSpec("n_runs", MONITOR, "panel.thermostat.n_runs", "condition", "42/42"),
    ),
)

COST = ChartSpec(
    chart_id="cost",
    title="El costo — llamadas y errores",
    what="el filtro de llamadas: cuándo se llamó al modelo y por qué vía",
    x_axis="tick del canal",
    x_key="tick",
    kind="cost",
    representation="acumulado de llamadas por device; las vías son categorías, no una escala",
    series=(
        SeriesSpec("llamar", CALLS, "llamar", "trace", "652/652"),
        SeriesSpec("vía", CALLS, "via", "trace", "652/652"),
        SeriesSpec("motivo", CALLS, "motivo", "trace", "652/652"),
        SeriesSpec("device", CALLS, "device_id", "trace", "652/652"),
    ),
)


# ── lo que entró al panel el 17 nov 2026 (TASK_metrics_integration_v1) ──────
#
# Medido sobre un panel armado hoy, **no** sobre la traza del 16 nov: esas
# evaluaciones son anteriores a estas métricas, así que en ese vivo los tres
# gráficos de abajo salen como **ausencia**, que es lo correcto — la corrida
# no las escribió. En el próximo vivo salen con número.

FIELD_W_ONLY = ChartSpec(
    chart_id="field_w_only",
    measured_on=PANEL_17NOV,
    title="Los criterios de W sola — D.1 a D.5",
    what="frustración, peso negativo, espectro y heterogeneidad: dependen sólo de W",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="escala lineal; las cuatro tienen unidades distintas y comparten eje",
    series=(
        SeriesSpec("D.1 frustración", MONITOR,
                   "panel.field_metrics.w_only.frustration_index.index",
                   "reports", "17 nov 2026", "`None` si no hay triángulos completos"),
        SeriesSpec("D.2 frac_neg", MONITOR,
                   "panel.field_metrics.w_only.negative_weight_fraction.frac_neg",
                   "reports", "17 nov 2026"),
        SeriesSpec("D.4 CV de marginales", MONITOR,
                   "panel.field_metrics.w_only.marginal_cv.cv", "reports", "17 nov 2026"),
        SeriesSpec("D.3 λ_max", MONITOR,
                   "panel.field_metrics.w_only.spectrum.lambda_max", "reports",
                   "17 nov 2026", "entra sin umbral ni referencia en el proyecto"),
        SeriesSpec("D.3 λ_min", MONITOR,
                   "panel.field_metrics.w_only.spectrum.lambda_min", "reports",
                   "17 nov 2026"),
    ),
    notes=(
        "Son los criterios D de `CRITERIOS_diversidad_formulacion_v1`: no "
        "muestrean, no dependen del presupuesto ni de la medida de referencia.",
    ),
)

FIELD_EXACTNESS = ChartSpec(
    chart_id="field_exactness",
    measured_on=PANEL_17NOV,
    title="D.5 — la condición de exactitud",
    what="si esta W está en el régimen exacto o en el frágil",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="fracciones en 0–1; no son métricas del campo: son la condición de medirlo",
    series=(
        SeriesSpec("empates exactos", MONITOR,
                   "panel.field_metrics.w_only.exactness.tie_fraction",
                   "condition", "17 nov 2026"),
        SeriesSpec("empates dentro de ε", MONITOR,
                   "panel.field_metrics.w_only.exactness.tie_fraction_epsilon",
                   "condition", "17 nov 2026",
                   "ε es el que el instrumento usa de verdad (`epsilon_empate`)"),
        SeriesSpec("frágil", MONITOR,
                   "panel.field_metrics.w_only.exactness.fragile", "condition",
                   "17 nov 2026",
                   "fracción de pasos cuyo sucesor cambia al sumar en la otra orientación"),
    ),
    notes=(
        "CRITERIOS lo llama \"diagnóstico obligatorio antes de reportar "
        "cualquier número\". `frágil > 0` quiere decir que el resultado depende "
        "de cómo se escribió el producto.",
    ),
)

BASIN_STRUCTURE = ChartSpec(
    chart_id="basin_structure",
    measured_on=PANEL_17NOV,
    title="La estructura de las cuencas — co-presencia pesada",
    what="cuántas claves de nodos hay, qué tan concentrada está la masa, y la coercividad por corte",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="escala lineal; T_k va en 0–1 y crece cuando la diversidad baja",
    series=(
        SeriesSpec("C.3 T_k (masa del top-k)", MONITOR,
                   "panel.field_metrics.basin_structure.top_k_mass.T_k", "reports",
                   "17 nov 2026", "crece cuando la diversidad baja — al revés que N_eff"),
        SeriesSpec("órbitas", MONITOR,
                   "panel.field_metrics.basin_structure.n_orbitas", "reports",
                   "17 nov 2026"),
        SeriesSpec("claves de nodos", MONITOR,
                   "panel.field_metrics.basin_structure.n_claves_de_nodos", "reports",
                   "17 nov 2026"),
        SeriesSpec("ncut del corte espectral", MONITOR,
                   "panel.field_metrics.basin_structure.spectral_cut_coercivity.ncut",
                   "reports", "17 nov 2026", "más chico = las dos mitades están más separadas"),
        SeriesSpec("d(σ) a la frontera de cuenca", MONITOR,
                   "panel.field_metrics.basin_structure.basin_distance.d", "reports",
                   "17 nov 2026", "no se normaliza: se lee contra N y k_max"),
    ),
)

SECOND_MEASURE = ChartSpec(
    chart_id="second_measure",
    measured_on=PANEL_17NOV,
    title="Las dos medidas — la banda y todo el espacio",
    what="N_eff por la medida operativa y por la otra, al lado",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation="escala lineal; son dos sorteos distintos sobre la misma W, no dos estimadores",
    series=(
        SeriesSpec("N_eff — medida operativa", MONITOR, "panel.N_eff", "regulates",
                   "42/42 en el vivo del 16 nov"),
        SeriesSpec("N_eff — la otra medida", MONITOR, "panel.second_measure.N_eff",
                   "reports", "17 nov 2026"),
        SeriesSpec("N_eff Simpson — la otra medida", MONITOR,
                   "panel.second_measure.N_eff_simpson", "reports", "17 nov 2026"),
    ),
    notes=(
        "Dos elecciones en serie: primero la medida (qué masas) y después el "
        "estimador (plug-in o Simpson). La operativa es la banda con el plug-in.",
    ),
)

TRACE_IP = ChartSpec(
    chart_id="trace_ip",
    measured_on=PANEL_17NOV,
    title="trace_ip — los puntos de cambio de régimen, sin elegir uno",
    what="el salto de cada candidata numérica y cuántos cambios llevan las de texto",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation=(
        "las numéricas muestran el **salto** del mejor corte hasta ese momento, "
        "no el corte; las de texto, cuántos cambios van. Ninguna está elegida"
    ),
    series=(
        SeriesSpec("salto de D_ckm", MONITOR,
                   "panel.trace_ip.candidates.D_ckm.jump", "reports", "17 nov 2026"),
        SeriesSpec("salto de N_eff", MONITOR,
                   "panel.trace_ip.candidates.N_eff.jump", "reports", "17 nov 2026"),
        SeriesSpec("cambios de zona", MONITOR,
                   "panel.trace_ip.candidates.zone.n_changes", "reports", "17 nov 2026"),
        SeriesSpec("cambios de temp_signal", MONITOR,
                   "panel.trace_ip.candidates.temp_signal.n_changes", "reports",
                   "17 nov 2026"),
    ),
    notes=(
        "Cuál es *el* trace_ip es elegir qué se afirma, y lo decide delamor: "
        "la salida no tiene una elegida.",
    ),
)

COCO_RULE = ChartSpec(
    chart_id="coco_rule",
    measured_on=RUN_16NOV,
    title="La regla de COCO contra lo registrado",
    what="¿comprimió cuando su fórmula lo pedía? — D_ckm y frac_rec contra sus umbrales",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation=(
        "las dos cantidades van con su umbral punteado; las marcas son los "
        "disparos registrados, y el pie dice cuántos desacuerdos hubo entre la "
        "regla del código y la traza"
    ),
    series=(
        SeriesSpec("D_ckm (el de COCO)", MONITOR, "panel.thermostat.D_ckm",
                   "regulates", "42/42"),
        SeriesSpec("umbral D_CKM_THRESHOLD", MONITOR,
                   "panel.coco.thresholds.D_CKM_THRESHOLD", "regulates", "42/42"),
        SeriesSpec("frac_rec", MONITOR, "panel.thermostat.frac_rec", "regulates", "42/42"),
        SeriesSpec("umbral FRAC_REC_MIN", MONITOR,
                   "panel.coco.thresholds.FRAC_REC_MIN", "regulates", "42/42"),
    ),
    marks=(
        SeriesSpec("compresión aplicada", MONITOR, "panel.thermostat.stop_applied",
                   "regulates", "42/42"),
    ),
    notes=(
        "El criterio es de delamor (16 nov 2026): COCO comprime cuando los "
        "umbrales y criterios de su fórmula lo piden. La cuenta de desacuerdos "
        "la hace `tracking/coco_rule.py`, que **importa** la regla de "
        "`COCO._classify_zone` en vez de reescribirla.",
    ),
)


COCO_FLOOR = ChartSpec(
    chart_id="coco_floor",
    measured_on=PANEL_TEXTO39,
    title="El piso del colapso — qué puede alcanzar esta W",
    what="D_max es el techo de D_ckm; si cae a 0 o menos, ningún umbral es alcanzable",
    x_axis="evaluación de COCO (t)",
    x_key="t",
    representation=(
        "escala lineal; `below_collapse_floor` se dibuja como 1/0 y vale 1 "
        "cuando N_eff₀ quedó por debajo del piso"
    ),
    series=(
        SeriesSpec("D_max alcanzable", MONITOR,
                   "panel.coco.thresholds.scaling.D_max", "regulates", "18 nov 2026",
                   "1 − ln F(N) / ln N_eff₀; negativo = no hay umbral posible"),
        SeriesSpec("umbral vigente", MONITOR,
                   "panel.coco.thresholds.D_CKM_THRESHOLD", "regulates", "42/42 y 106/106"),
        SeriesSpec("N_eff₀ de COCO", MONITOR, "panel.coco.N_eff0", "regulates",
                   "42/42 y 106/106"),
        SeriesSpec("piso F(N)", MONITOR,
                   "panel.coco.thresholds.scaling.collapse_floor", "condition",
                   "18 nov 2026", "depende de N, de su paridad y de la medida de σ₀"),
        SeriesSpec("below_collapse_floor", MONITOR,
                   "panel.coco.thresholds.below_collapse_floor", "condition",
                   "18 nov 2026", "1 = el campo no tiene hacia dónde degradarse"),
    ),
    notes=(
        "En el vivo del 17 nov (`serie2_caso2`) D_max fue negativo en las 106 "
        "evaluaciones: COCO no podía disparar con ningún umbral. En el del 16 "
        "estas claves no existen todavía y salen como ausencia.",
    ),
)


CHARTS: tuple[ChartSpec, ...] = (
    DIVERSITY,
    DISTANCE,
    COHESION,
    ABSORBED,
    COCO,
    REBUILDS_CHART,
    DEVICES,
    CHANNEL,
    VERTICAL,
    VERTICAL_BY_AUTHOR,
    CONDITION,
    COST,
    FIELD_W_ONLY,
    FIELD_EXACTNESS,
    BASIN_STRUCTURE,
    SECOND_MEASURE,
    TRACE_IP,
    COCO_RULE,
    COCO_FLOOR,
)

#: Lo que la TASK nombra y la traza del 16 nov **no** trae. Medido, no supuesto.
ABSENCES: tuple[Absence, ...] = (
    Absence(
        what="el prompt del gate: qué leyó cada device",
        measured=(
            "no se registra en ningún archivo de la corrida; la línea se midió "
            "aparte, sin vivo (P38, 16 nov): "
            "`D_ckm=… | temp_signal=… | c_S=None | fi=None | Delta_r=None`"
        ),
        looked_from="grep de las 13 claves de la carpeta y del log del driver",
    ),
    Absence(
        what="`mean_cS` con ese nombre",
        measured=(
            "0 apariciones en los 13 archivos. Existe en `landscape_engine` y "
            "COCO la usa; lo que la traza registra es `cS_antes`/`cS_despues` "
            "dentro de `landscape_delta`, en 18 de 42 evaluaciones"
        ),
        looked_from="grep `mean_cS` sobre la carpeta de la corrida",
    ),
    Absence(
        what="`fi` y `Delta_r` como los nombra el gate",
        measured=(
            "no existen con esos nombres: el panel tiene `fabrication_index` y "
            "varios `Delta_r_*` (P38)"
        ),
        looked_from="las claves medidas de `monitor_trajectory.jsonl`",
    ),
    Absence(
        what="`trace_ip`",
        measured="no existe en el instrumento (inventario, ficha 27); hay que escribirla",
        looked_from="`docs/tasks/REPORT_metrics_inventory_v1.md`",
    ),
    Absence(
        what="la coercividad (`cluster_frontier_density`)",
        measured=(
            "0 apariciones en la traza: la cadena está cortada en `cluster_nodes` "
            "y el adaptador vive en un driver (inventario, fichas 2 y 6)"
        ),
        looked_from="grep de las claves del panel",
    ),
    Absence(
        what="los diagnósticos D.5 (el inventario, §3)",
        measured=(
            "ninguna de las cantidades de D.5 aparece en la traza; lo que hay "
            "del grafo de comportamiento es `panel.G_state` "
            "(`G_sparsity`, `mode`, `n_texts`, `active_behavior`, `D_G`)"
        ),
        looked_from="las claves medidas de `monitor_trajectory.jsonl`",
    ),
)

#: Claves que están en la traza y valen `None` en **todos** los registros. No
#: son ausencias: alguien escribió el nulo, y eso también es una medición.
#:
#: *Corregido el 17 nov 2026:* `Delta_r_reset` estaba acá y **no es un nulo
#: constante**: vale el texto `"nodos"` en 4 de 42. La primera medición lo
#: perdió porque guardaba un solo tipo por clave y se quedaba con el primero
#: que veía. Lo encontró `test_los_nulos_registrados_siguen_siendo_nulos`.
REGISTERED_NULLS: tuple[SeriesSpec, ...] = (
    SeriesSpec("gatekeeper_c1", MONITOR, "panel.gatekeeper_c1", "reports", "None en 42/42"),
    SeriesSpec("N_eff_simpson_causa", MONITOR, "panel.N_eff_simpson_causa", "reports",
               "None en 42/42 — la causa sólo se escribe cuando no se puede medir"),
)


#: La tercera clase, y la que la primera medición se comió: claves que valen
#: `None` en una parte de la corrida y traen un valor en el resto. No son
#: ausencias (están) ni nulos constantes (no siempre lo son). **Cuándo** dejan
#: de ser nulas es la medición que importa.
PARTIAL_KEYS: tuple[SeriesSpec, ...] = (
    SeriesSpec(
        "D_G (grafo de comportamiento)", MONITOR, "panel.G_state.D_G", "reports",
        "None en 29/42; número en 13 — desde la evaluación t = 29 en adelante",
    ),
    SeriesSpec(
        "w_sha_antes", REBUILDS, "w_sha_antes", "trace",
        "None en 25/29; texto en 4 — sólo cuando hubo rebuild",
    ),
    SeriesSpec(
        "w_sha_despues", REBUILDS, "w_sha_despues", "trace",
        "None en 24/29; texto en 5 — las 5 veces que `ocurrio` es True",
    ),
    SeriesSpec(
        "Delta_r_reset", MONITOR, "panel.Delta_r_reset", "regulates",
        'None en 38/42; el texto "nodos" en 4 — la primera evaluación de cada '
        "generación nueva de COCO (t = 11, 15, 25, 35)",
    ),
)


def chart_by_id(chart_id: str) -> ChartSpec:
    for chart in CHARTS:
        if chart.chart_id == chart_id:
            return chart
    raise KeyError(chart_id)
