"""Las figuras. Gráficos, no tablas de decimales.

Reglas que las figuras cumplen, y que son de delamor (TASK, punto 1 y 3):

- **Nada de JSON ni tablas de números con decimales en la vista.** Un número
  suelto va redondeado y con su nombre; el valor exacto queda en el dato.
- **Cada gráfico dice si su cantidad regula o sólo reporta** — la columna del
  inventario, en el nombre de cada serie.
- **Cada gráfico dice cómo representa:** escala, redondeo, y qué es el eje x.
- **Lo que no está en la traza se escribe como ausencia, no como cero.** Una
  serie ausente no se dibuja: aparece en el pie del gráfico diciendo que no
  está, y un gráfico sin ninguna serie medible queda en blanco con esa frase.

Un solo corazón: acá no se calcula ninguna cantidad del modelo. Sólo se suman
o se cuentan cosas que ya están en la traza (un acumulado de mensajes, cuántas
decisiones de cada tipo), y eso se declara en el pie.

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

from typing import Any, Sequence

import matplotlib

matplotlib.use("Agg")  # proceso aparte, sin pantalla: se exporta a archivo

import matplotlib.pyplot as plt
from matplotlib.figure import Figure

from .key_map import CHARTS, ROLE_LABELS, ChartSpec, SeriesSpec
from .trace_reader import (
    MISSING,
    RunTrace,
    categorical_spans,
    count_by,
    get_path,
    numeric_series,
)

ROLE_MARK = {
    "regulates": "regula",
    "reports": "reporta",
    "condition": "condición",
    "trace": "traza",
}

DECISION_COLORS = {
    "INTERACT": "#1b7f4b",
    "OP_SILENCE": "#4a6fa5",
    "SKIP": "#b9b9b9",
    "LEAVE": "#b3331f",
    "UNKNOWN": "#d99a1f",
}

ZONE_COLORS = {
    "stable": "#e8f1e8",
    "deep": "#f7dede",
    "shallow": "#fdf2d8",
}

SIGNAL_COLORS = {
    "NOMINAL": "#dfe9f5",
    "TOO_HOT": "#f6d9cf",
    "TOO_COLD": "#d9e8f6",
    "UNKNOWN": "#ededed",
}

FIGSIZE = (11.0, 5.2)

#: El archivo del que sale la trayectoria. Nombrado una vez.
MONITOR_FILE = "monitor_trajectory.jsonl"


def _label(spec: SeriesSpec) -> str:
    mark = ROLE_MARK.get(spec.role, spec.role)
    return f"{spec.label} · {mark}"


def _footer(axis: Any, chart: ChartSpec, lines: Sequence[str]) -> None:
    text = [f"representación: {chart.representation}"] if chart.representation else []
    text.extend(lines)
    text.extend(chart.notes)
    if not text:
        return
    axis.figure.text(
        0.01,
        0.005,
        "\n".join(f"· {line}" for line in text),
        fontsize=7.0,
        color="#444444",
        va="bottom",
        ha="left",
        wrap=True,
    )


def _new_figure(chart: ChartSpec) -> tuple[Figure, Any]:
    figure, axis = plt.subplots(figsize=FIGSIZE)
    figure.suptitle(chart.title, fontsize=13, ha="left", x=0.01)
    axis.set_title(chart.what, fontsize=9, color="#555555", loc="left")
    axis.set_xlabel(chart.x_axis, fontsize=9)
    axis.grid(True, color="#eeeeee")
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    return figure, axis


def _empty(chart: ChartSpec, lines: Sequence[str]) -> Figure:
    figure, axis = _new_figure(chart)
    axis.set_yticks([])
    axis.text(
        0.5,
        0.55,
        "no está en la traza",
        ha="center",
        va="center",
        fontsize=14,
        color="#8a4b3a",
        transform=axis.transAxes,
    )
    _footer(axis, chart, lines)
    figure.tight_layout(rect=(0, 0.12, 1, 0.94))
    return figure


def _line_chart(chart: ChartSpec, trace: RunTrace,
                y_range: tuple | None = None) -> Figure:
    figure, axis = _new_figure(chart)
    notes: list[str] = []
    drawn = 0
    for position, spec in enumerate(chart.bands):
        spans = categorical_spans(
            trace.records(spec.source), spec.path, x_key=chart.x_key
        )
        if not spans:
            notes.append(f"{spec.label}: no está en la traza")
            continue
        palette = ZONE_COLORS if "zone" in spec.path else SIGNAL_COLORS
        # Cada banda es una tira fina arriba del gráfico: dos bandas sobre el
        # mismo eje se taparían entre sí, y la de abajo dejaría de verse.
        top = 1.0 - 0.05 * position
        bottom = top - 0.045
        values: list[str] = []
        for start, end, value in spans:
            axis.axvspan(
                start,
                end,
                ymin=bottom,
                ymax=top,
                color=palette.get(value, "#f0f0f0"),
                zorder=0,
            )
            if value not in values:
                values.append(value)
        notes.append(
            f"tira {position + 1} (arriba): {spec.label} "
            f"({ROLE_MARK.get(spec.role, spec.role)}) — valores: "
            + ", ".join(values)
        )
    for spec in chart.series:
        data = numeric_series(
            trace.records(spec.source), spec.path, label=_label(spec), x_key=chart.x_key
        )
        if data.absent:
            notes.append(f"{spec.label}: no está en la traza")
            continue
        if not data.has_points:
            notes.append(f"{spec.label}: {data.status}")
            continue
        style = "--" if "umbral" in spec.label else "-"
        axis.plot(
            data.x,
            data.y,
            style,
            marker="." if style == "-" else None,
            linewidth=1.4,
            label=data.label,
        )
        drawn += 1
        if data.n_null:
            notes.append(f"{spec.label}: {data.status}")
        if spec.note:
            notes.append(f"{spec.label}: {spec.note}")
    for spec in chart.marks:
        data = numeric_series(
            trace.records(spec.source), spec.path, label=_label(spec), x_key=chart.x_key
        )
        if data.absent:
            notes.append(f"{spec.label}: no está en la traza")
            continue
        hits = [x for x, y in zip(data.x, data.y) if y]
        for position, x_value in enumerate(hits):
            axis.axvline(
                x_value,
                color="#b3331f",
                linewidth=1.1,
                linestyle=":",
                label=_label(spec) if position == 0 else None,
            )
        notes.append(f"{spec.label}: {len(hits)} de {data.n_records}")
    if chart.chart_id == "coco_rule":
        # La cuenta de desacuerdos la hace `coco_rule`, que importa la regla
        # del código. Acá no se reimplementa: se muestra lo que devolvió.
        from .coco_rule import check_firing_rule

        verificacion = check_firing_rule(trace.records(MONITOR_FILE))
        fuente = verificacion["fuente_de_la_regla"]
        notes.append(
            f"la regla contra lo registrado: {verificacion['n_evaluaciones']} "
            f"evaluaciones · {verificacion['n_disparos']} disparos · "
            f"{verificacion['n_desacuerdos']} desacuerdos"
            + (f" · {verificacion['n_sin_datos']} sin datos para decidir"
               if verificacion["n_sin_datos"] else "")
        )
        if not fuente["coincide"]:
            notes.append(f"ALTO: {fuente['causa']}")

    if not drawn:
        plt.close(figure)
        return _empty(chart, notes)
    # ── el eje: autoescalado o absoluto (delamor, 18 nov 2026) ─────────────
    # **El 0 ya no se fuerza.** `axhline(0)` lo metía siempre en el rango
    # visible, y eso aplastaba cualquier serie que viva lejos del 0 — que es lo
    # que delamor describe como "las series chicas se desdibujan". Ahora la
    # línea del 0 se dibuja **sólo si el 0 está adentro** de lo que los datos
    # ya ocupan.
    bajo, alto = axis.get_ylim()
    if y_range is None:
        if bajo <= 0.0 <= alto:
            axis.axhline(0.0, color="#999999", linewidth=0.8)
    else:
        # eje absoluto: el mismo rango en todos los gráficos de línea, que es
        # lo que permite compararlos entre sí. Las magnitudes relativas dentro
        # de cada uno se pierden: ése es el precio, y por eso no es el default.
        axis.set_ylim(*y_range)
        notes.append(
            f"eje ABSOLUTO [{y_range[0]:.4g}, {y_range[1]:.4g}], común a todos "
            "los gráficos de línea: comparables entre sí, y adentro de cada uno "
            "las series chicas se achican"
        )
        if y_range[0] <= 0.0 <= y_range[1]:
            axis.axhline(0.0, color="#999999", linewidth=0.8)
    if chart.bands:
        # Aire arriba para las tiras: si no, la leyenda las tapa y la franja
        # se pierde justo donde se la va a buscar. Con eje absoluto no se toca
        # el rango: ahí el eje es el mismo para todos y moverlo rompería eso.
        bottom, top = axis.get_ylim()
        if y_range is None:
            axis.set_ylim(bottom, top + 0.32 * (top - bottom))
        axis.legend(
            fontsize=7.5,
            loc="upper right",
            bbox_to_anchor=(1.0, 0.86),
            framealpha=0.9,
            ncol=2,
        )
    else:
        axis.legend(fontsize=7.5, loc="upper right", framealpha=0.9, ncol=2)
    _footer(axis, chart, notes)
    figure.tight_layout(rect=(0, 0.14, 1, 0.94))
    return figure


def _devices_chart(chart: ChartSpec, trace: RunTrace,
                   y_range: tuple | None = None) -> Figure:
    records = trace.records(chart.series[0].source)
    if not records:
        return _empty(chart, [f"{chart.series[0].source}: no está en la traza"])
    devices = sorted(
        {
            str(get_path(r, "device_id"))
            for r in records
            if get_path(r, "device_id") is not MISSING
        }
    )
    figure, axis = _new_figure(chart)
    notes: list[str] = []
    for index, device in enumerate(devices):
        own = [r for r in records if str(get_path(r, "device_id")) == device]
        for decision, color in DECISION_COLORS.items():
            xs = [
                get_path(r, chart.x_key)
                for r in own
                if str(get_path(r, "decision")) == decision
                and isinstance(get_path(r, chart.x_key), (int, float))
            ]
            if not xs:
                continue
            axis.scatter(xs, [index] * len(xs), s=14, color=color, alpha=0.85)
        counts = count_by(own, "decision")
        turns = [
            get_path(r, "vuelta") for r in own if isinstance(get_path(r, "vuelta"), int)
        ]
        calls = sum(
            get_path(r, "llamadas_llm")
            for r in own
            if isinstance(get_path(r, "llamadas_llm"), int)
        )
        resumen = ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
        notes.append(
            f"{device}: {max(turns) if turns else 0} vueltas, {calls} llamadas · {resumen}"
        )
    # La leyenda se arma con las cinco decisiones siempre, aunque el primer
    # device no las tenga todas: si no, LEAVE y UNKNOWN desaparecían del dibujo.
    axis.legend_handles_proxy = [
        axis.scatter([], [], s=14, color=color, label=decision)
        for decision, color in DECISION_COLORS.items()
    ]
    axis.set_yticks(range(len(devices)))
    axis.set_yticklabels(devices, fontsize=9)
    axis.legend(fontsize=7.5, loc="upper right", ncol=5, framealpha=0.9)
    _footer(axis, chart, notes)
    figure.tight_layout(rect=(0, 0.16, 1, 0.94))
    return figure


def _channel_chart(chart: ChartSpec, trace: RunTrace,
                   y_range: tuple | None = None) -> Figure:
    ticks = trace.records("channel_ticks.jsonl")
    messages = trace.records("channel_messages.jsonl")
    if not ticks and not messages:
        return _empty(chart, ["el canal no está en la traza"])
    figure, axis = _new_figure(chart)
    notes: list[str] = []
    data = numeric_series(ticks, "n_mensajes", label="mensajes en el canal · traza", x_key="tick")
    if data.has_points:
        axis.plot(data.x, data.y, "-", linewidth=1.5, color="#4a6fa5", label=data.label)
    else:
        notes.append("n_mensajes: no está en la traza")
    counts = count_by(messages, "device_id")
    if counts:
        twin = axis.twinx()
        twin.bar(
            range(len(counts)),
            list(counts.values()),
            width=0.4,
            color="#cfd9e8",
            label="mensajes por device · traza",
        )
        twin.set_xticks([])
        twin.set_ylabel("mensajes por device", fontsize=8)
        twin.spines["top"].set_visible(False)
        notes.append(
            "mensajes por device (barras, eje derecho, sin eje x): "
            + ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
        )
    sizes = numeric_series(
        trace.records("rebuild_decisions.jsonl"),
        "corpus_size",
        label="corpus_size · traza",
        x_key="tick",
    )
    if sizes.has_points:
        axis.plot(sizes.x, sizes.y, "-", marker=".", linewidth=1.2, color="#1b7f4b",
                  label=sizes.label)
    axis.legend(fontsize=7.5, loc="upper left", framealpha=0.9)
    _footer(axis, chart, notes)
    figure.tight_layout(rect=(0, 0.14, 1, 0.94))
    return figure


def _by_author_chart(chart: ChartSpec, trace: RunTrace,
                     y_range: tuple | None = None) -> Figure:
    records = trace.records(chart.series[0].source)
    base = chart.series[0].path
    authors: set[str] = set()
    for record in records:
        block = get_path(record, base)
        if isinstance(block, dict):
            authors.update(block)
    if not authors:
        return _empty(chart, [f"{base}: no está en la traza"])
    figure, axis = _new_figure(chart)
    notes: list[str] = []
    for author in sorted(authors):
        data = numeric_series(
            records,
            f"{base}.{author}.n_eff_vertical",
            label=f"{author} · {ROLE_MARK['reports']}",
            x_key=chart.x_key,
        )
        if data.has_points:
            axis.plot(data.x, data.y, "-", marker=".", linewidth=1.3, label=data.label)
        else:
            notes.append(f"{author}: {data.status}")
        orbits = numeric_series(
            records, f"{base}.{author}.n_orbitas", label=author, x_key=chart.x_key
        )
        if orbits.has_points:
            notes.append(
                f"{author}: {int(orbits.y[-1])} órbitas en la última evaluación"
            )
    axis.legend(fontsize=7.5, loc="upper right", ncol=2, framealpha=0.9)
    _footer(axis, chart, notes)
    figure.tight_layout(rect=(0, 0.16, 1, 0.94))
    return figure


def _cost_chart(chart: ChartSpec, trace: RunTrace,
                y_range: tuple | None = None) -> Figure:
    records = trace.records("call_filter_records.jsonl")
    if not records:
        return _empty(chart, ["call_filter_records.jsonl: no está en la traza"])
    figure, axis = _new_figure(chart)
    notes: list[str] = []
    devices = sorted(
        {
            str(get_path(r, "device_id"))
            for r in records
            if get_path(r, "device_id") is not MISSING
        }
    )
    for device in devices:
        own = [r for r in records if str(get_path(r, "device_id")) == device]
        xs: list[float] = []
        ys: list[float] = []
        total = 0
        for record in own:
            called = get_path(record, "llamar")
            tick = get_path(record, chart.x_key)
            if not isinstance(tick, (int, float)):
                continue
            if called is True:
                total += 1
            xs.append(float(tick))
            ys.append(float(total))
        if xs:
            axis.plot(xs, ys, "-", linewidth=1.3, label=f"{device} · traza")
        vias = count_by(own, "via")
        notes.append(
            f"{device}: {total} llamadas · vías: "
            + ", ".join(f"{k} {v}" for k, v in sorted(vias.items()))
        )
    axis.set_ylabel("llamadas acumuladas (suma de `llamar`)", fontsize=8)
    axis.legend(fontsize=7.5, loc="upper left", framealpha=0.9)
    _footer(axis, chart, notes)
    figure.tight_layout(rect=(0, 0.16, 1, 0.94))
    return figure


_KINDS = {
    "line": _line_chart,
    "devices": _devices_chart,
    "channel": _channel_chart,
    "by_author": _by_author_chart,
    "cost": _cost_chart,
}


def absolute_y_range(trace: RunTrace) -> tuple | None:
    """
    El rango común a **todos** los gráficos de línea de esta corrida.

    Es lo que usa el modo de eje absoluto: un mismo `[min, max]` para todos,
    que es lo que permite **comparar un gráfico contra otro**. Sale de los
    datos de la corrida, no de un número fijo.

    `None` si no hay ninguna serie numérica medible — ahí no hay rango que
    imponer y cada gráfico se autoescala.
    """
    bajo, alto = None, None
    for chart in CHARTS:
        if chart.kind != "line":
            continue
        for spec in chart.series:
            data = numeric_series(trace.records(spec.source), spec.path,
                                  label=spec.label, x_key=chart.x_key)
            if not data.has_points:
                continue
            bajo = min(data.y) if bajo is None else min(bajo, min(data.y))
            alto = max(data.y) if alto is None else max(alto, max(data.y))
    if bajo is None or alto is None or bajo == alto:
        return None
    margen = 0.04 * (alto - bajo)
    return (bajo - margen, alto + margen)


def build_figure(chart: ChartSpec, trace: RunTrace,
                 y_range: tuple | None = None) -> Figure:
    """
    La figura de un gráfico. Nunca lanza por una clave que falta: la declara.

    **El eje** (delamor, 18 nov 2026: *"que los gráficos se autoescalen al
    generarse, para que se vean las magnitudes relativas"*):

    - `y_range=None` —**el default**— es **autoescalado**: cada gráfico ajusta
      su eje a sus propios datos. Con esto el 0 **ya no se fuerza**, que era lo
      que aplastaba las series que viven lejos de él;
    - `y_range=(min, max)` es el **eje absoluto**: el mismo rango en todos, que
      es lo que permite compararlos entre sí. `absolute_y_range(trace)` lo
      calcula sobre la corrida.

    **Lo que el switch no arregla, y va dicho:** dentro de un mismo gráfico
    siguen conviviendo series de magnitudes distintas —`Delta_r_sum` con
    `n_torsion`, por ejemplo—. Autoescalar el eje no separa eso; haría falta un
    eje por serie o normalizarlas, y las dos cosas cambian lo que el gráfico
    afirma. Queda declarado, no resuelto.

    **Los gráficos que no son de línea** (`devices`, `channel`, `by_author`,
    `cost`) **no admiten el eje absoluto**: su eje y no es una magnitud del
    campo —son devices, barras o acumulados—, así que un rango común no
    significa nada ahí. Reciben el parámetro y lo ignoran, y el pie del gráfico
    no promete lo contrario.
    """
    builder = _KINDS.get(chart.kind, _line_chart)
    return builder(chart, trace, y_range)
