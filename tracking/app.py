"""La interfaz: Gradio, con los dos modos.

- **después:** se elige una corrida de `process/` y se la ve entera;
- **en vivo:** se relee la carpeta cada pocos segundos mientras la corrida
  escribe. El lector tolera la línea a medio escribir, así que no hace falta
  esperar a que el vivo termine — y **nunca** se abre un archivo para escribir.

Decisiones operativas, tomadas acá y reversibles (WORKFLOW §5.1):

- **matplotlib** para las figuras, no plotly: ya está declarado en
  `pyproject.toml` y la exportación estática necesita PNG igual. Se revierte
  cambiando `charts.py`.
- **cada 5 segundos** en el modo en vivo. El vivo del 16 nov escribió una
  evaluación de COCO cada ~29 s y un tick cada ~2 s: 5 s alcanza para ver el
  canal moverse sin releer la carpeta entera todo el tiempo. Se revierte con
  `REFRESH_SECONDS`.
- **la lista de corridas sale de `process/`**, por los archivos que una
  corrida escribe (`monitor_trajectory.jsonl`), no por el nombre de la
  carpeta: el vivo del 16 nov se llama `serie2_caso0_*` y es `serie2_caso1`.

Para levantarla:

    python -m tracking.app                # lista lo que hay en process/
    python -m tracking.app --run <ruta>   # abre una corrida

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

import argparse
from pathlib import Path

from .charts import absolute_y_range, build_figure
from .key_map import ABSENCES, CHARTS, PARTIAL_KEYS, REGISTERED_NULLS
from .trace_reader import RunTrace, read_run

REFRESH_SECONDS = 5.0

#: Un archivo que toda corrida escribe: así se reconoce una carpeta de corrida.
RUN_MARKER = "monitor_trajectory.jsonl"


def list_runs(root: str | Path = "process") -> list[str]:
    """Las carpetas de `root` que tienen traza de una corrida, la última primero."""
    base = Path(root)
    if not base.is_dir():
        return []
    runs = [p for p in base.iterdir() if p.is_dir() and (p / RUN_MARKER).is_file()]
    runs.sort(key=lambda p: p.name, reverse=True)
    return [str(p) for p in runs]


def read_header(trace: RunTrace) -> str:
    """El encabezado en Markdown: qué se leyó, y lo que no está. Sin JSON."""
    lines = [f"**corrida:** `{trace.run_dir}`"]
    counted = [
        f"{name.replace('.jsonl', '')} {read.n_records}"
        for name, read in sorted(trace.files.items())
        if read.exists
    ]
    if counted:
        lines.append("**registros leídos:** " + " · ".join(counted))
    missing = [name for name, read in sorted(trace.files.items()) if not read.exists]
    if missing:
        lines.append("**archivos que no están:** " + ", ".join(missing))
    if trace.unreadable_lines:
        detail = ", ".join(f"{k}: {v}" for k, v in trace.unreadable_lines.items())
        lines.append(
            f"**líneas a medio escribir, salteadas:** {detail} "
            "(normal en el modo en vivo)"
        )
    lines.append("")
    lines.append("**Lo que no está en la traza** — se escribe, no se grafica:")
    for absence in ABSENCES:
        lines.append(f"- **{absence.what}** — {absence.measured}")
    lines.append("")
    lines.append("**Nulos registrados** (la clave está y vale `None` siempre; no es ausencia):")
    lines.append(", ".join(f"`{spec.label}`" for spec in REGISTERED_NULLS))
    lines.append("")
    lines.append("**Nulas en una parte de la corrida** — y cuándo dejan de serlo:")
    for spec in PARTIAL_KEYS:
        lines.append(f"- **{spec.label}** — {spec.measured}")
    return "\n".join(lines)


def render(run_dir: str | Path, autoscale: bool = True):
    """
    Lee la corrida y devuelve el encabezado y las figuras, en el orden del mapa.

    `autoscale=True` —el default, pedido por delamor el 18 nov 2026— deja que
    **cada gráfico ajuste su eje a sus propios datos**, que es lo que hace
    visibles las magnitudes relativas. `False` pone el **mismo eje en todos**
    los gráficos de línea, que es lo que permite compararlos entre sí.
    """
    trace = read_run(run_dir)
    rango = None if autoscale else absolute_y_range(trace)
    return read_header(trace), [build_figure(chart, trace, rango) for chart in CHARTS]


def build_blocks(default_run: str | None = None):
    """Arma la interfaz. Importa Gradio acá para que el resto del paquete no lo pida."""
    import gradio as gr

    runs = list_runs()
    initial = default_run or (runs[0] if runs else "")

    with gr.Blocks(title="CKM — seguimiento de un vivo") as blocks:
        gr.Markdown(
            "# Seguimiento de un vivo\n"
            "Proceso aparte: **sólo lee** la carpeta de una corrida. "
            "No toca el instrumento ni publica en el canal."
        )
        with gr.Row():
            run_box = gr.Dropdown(
                choices=runs,
                value=initial,
                allow_custom_value=True,
                label="corrida (carpeta)",
                scale=4,
            )
            live = gr.Checkbox(
                value=False,
                label=f"en vivo (relee cada {REFRESH_SECONDS:.0f} s)",
                scale=1,
            )
            autoescala = gr.Checkbox(
                value=True,
                label="autoescalado (cada gráfico con su eje)",
                info="destildado: el mismo eje en todos, para comparar entre gráficos",
                scale=2,
            )
            refresh = gr.Button("actualizar", scale=1)
        header = gr.Markdown()
        plots = [gr.Plot(label=chart.title) for chart in CHARTS]

        def _update(path: str, auto: bool = True):
            if not path:
                return ["elegí una corrida"] + [None] * len(CHARTS)
            text, figures = render(path, autoscale=bool(auto))
            return [text] + figures

        outputs = [header] + plots
        entradas = [run_box, autoescala]
        refresh.click(_update, inputs=entradas, outputs=outputs)
        run_box.change(_update, inputs=entradas, outputs=outputs)
        autoescala.change(_update, inputs=entradas, outputs=outputs)
        blocks.load(_update, inputs=entradas, outputs=outputs)

        timer = gr.Timer(REFRESH_SECONDS, active=False)
        timer.tick(_update, inputs=entradas, outputs=outputs)
        live.change(lambda on: gr.Timer(REFRESH_SECONDS, active=bool(on)), inputs=live,
                    outputs=timer)
    return blocks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="La GUI de seguimiento (sólo lee).")
    parser.add_argument("--run", default=None, help="la carpeta de la corrida")
    parser.add_argument("--port", type=int, default=7861)
    parser.add_argument("--share", action="store_true")
    args = parser.parse_args(argv)
    build_blocks(args.run).launch(server_port=args.port, share=args.share)
    return 0


if __name__ == "__main__":  # pragma: no cover - CLI
    raise SystemExit(main())
