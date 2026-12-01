"""La exportación estática: un HTML con los gráficos adentro.

Para leer un vivo **sin levantar nada**: un solo archivo, con los PNG
embebidos, que se abre en cualquier navegador. Es lo que la TASK pide dejar en
`docs/tasks/` para delamor.

Lo que el HTML dice arriba, antes de los gráficos:

- **de qué corrida es** (la carpeta, el commit del repo y los segundos reales,
  leídos del log del driver — no se recalculan);
- **las ausencias declaradas**: lo que se nombró y la traza no trae, con lo que
  se midió y desde dónde se miró;
- **los nulos registrados**: claves que están y valen `None` en todos los
  registros. No es lo mismo que una ausencia, y el HTML lo separa;
- **las líneas que no se pudieron leer**, si hubo alguna.

Uso:

    python -m tracking.export_static process/serie2_caso0_20261116T034400Z

Escribe **sólo** el archivo de salida. Nunca toca la carpeta de la corrida.

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

import argparse
import base64
import html
import io
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt

from .charts import absolute_y_range, build_figure
from .key_map import (
    ABSENCES,
    CHARTS,
    PARTIAL_KEYS,
    REGISTERED_NULLS,
    ROLE_LABELS,
    SOURCE_NOTES,
)
from .trace_reader import MISSING, RunTrace, get_path, read_run

STYLE = """
body { font-family: -apple-system, Segoe UI, Roboto, sans-serif; margin: 0 auto;
       max-width: 1100px; padding: 24px 16px 64px; color: #222; line-height: 1.5; }
h1 { font-size: 22px; margin-bottom: 4px; }
h2 { font-size: 16px; margin-top: 36px; border-bottom: 1px solid #eee; padding-bottom: 4px; }
.sub { color: #666; font-size: 13px; margin-top: 0; }
.card { border: 1px solid #eee; border-radius: 8px; padding: 10px; margin: 18px 0;
        background: #fff; }
.card img { width: 100%; height: auto; display: block; }
.absence { background: #fdf6f4; border-left: 3px solid #b3331f; padding: 8px 12px;
           margin: 8px 0; font-size: 13px; }
.null { background: #f6f8fb; border-left: 3px solid #4a6fa5; padding: 8px 12px;
        margin: 8px 0; font-size: 13px; }
.meta { font-size: 13px; color: #555; }
code { background: #f4f4f4; padding: 1px 4px; border-radius: 3px; font-size: 12px; }
"""


def _png(figure) -> str:
    buffer = io.BytesIO()
    figure.savefig(buffer, format="png", dpi=110)
    plt.close(figure)
    return base64.b64encode(buffer.getvalue()).decode("ascii")


def _run_identity(trace: RunTrace) -> list[str]:
    """Lo que el log del driver declara de la corrida. Leído, no recalculado."""
    lines = [f"carpeta: <code>{html.escape(str(trace.run_dir))}</code>"]
    log = trace.documents.get("driver_log")
    if log is MISSING or not isinstance(log, dict):
        lines.append("el log del driver no está en la carpeta")
        return lines
    for key, label in (
        ("que_es", "qué mide"),
        ("repo_commit", "commit del repo"),
        ("python", "python"),
        ("donde", "dónde"),
    ):
        value = get_path(log, key)
        if value is not MISSING and value is not None:
            lines.append(f"{label}: <code>{html.escape(str(value))}</code>")
    seconds = get_path(log, "segundos_reales")
    if isinstance(seconds, (int, float)):
        lines.append(f"duración: {seconds / 60:.0f} min ({seconds:.0f} s)")
    fatal = get_path(log, "errores_fatales")
    if isinstance(fatal, list):
        lines.append(f"errores fatales: {len(fatal)}")
    return lines


def build_html(trace: RunTrace, *, title: str) -> str:
    now = datetime.now(timezone.utc)
    parts: list[str] = [
        "<!doctype html>",
        '<html lang="es"><head><meta charset="utf-8">',
        f"<title>{html.escape(title)}</title>",
        f"<style>{STYLE}</style></head><body>",
        f"<h1>{html.escape(title)}</h1>",
        '<p class="sub">Exportación estática de la GUI de seguimiento '
        f"(<code>tracking/</code>), escrita el {now:%Y-%m-%d %H:%M} UTC. "
        "Sólo muestra lo que la corrida ya escribió: nada se recalcula.</p>",
        "<h2>De qué corrida</h2>",
        '<p class="meta">' + "<br>".join(_run_identity(trace)) + "</p>",
    ]

    counted = ", ".join(
        f"{name} {read.n_records}"
        for name, read in sorted(trace.files.items())
        if read.exists
    )
    parts.append(f'<p class="meta">registros leídos: {html.escape(counted)}</p>')
    if trace.unreadable_lines:
        detail = ", ".join(f"{k}: {v}" for k, v in trace.unreadable_lines.items())
        parts.append(
            f'<p class="absence">líneas que no se pudieron leer — {html.escape(detail)}</p>'
        )
    for key, note in SOURCE_NOTES.items():
        parts.append(
            f'<p class="meta">nombre: <code>{html.escape(key)}</code> — {html.escape(note)}</p>'
        )

    parts.append("<h2>Lo que no está en la traza</h2>")
    parts.append(
        '<p class="meta">Se escribe, no se grafica, y no se muestra como cero.</p>'
    )
    for absence in ABSENCES:
        parts.append(
            '<div class="absence"><b>{what}</b><br>medido: {measured}<br>'
            "mirado desde: {looked}</div>".format(
                what=html.escape(absence.what),
                measured=html.escape(absence.measured),
                looked=html.escape(absence.looked_from),
            )
        )

    parts.append("<h2>Nulos registrados — no son ausencias</h2>")
    parts.append(
        '<p class="meta">La clave está en la traza y vale <code>None</code>: '
        "alguien escribió el nulo, y eso también es una medición.</p>"
    )
    for spec in REGISTERED_NULLS:
        parts.append(
            '<div class="null"><b>{label}</b> — <code>{path}</code> en '
            "{source}; {measured}</div>".format(
                label=html.escape(spec.label),
                path=html.escape(spec.path),
                source=html.escape(spec.source),
                measured=html.escape(spec.measured),
            )
        )

    parts.append("<h2>Nulas en una parte de la corrida</h2>")
    parts.append(
        '<p class="meta">Ni ausencia ni nulo constante: la clave vale '
        "<code>None</code> en una parte y trae un valor en el resto. "
        "<b>Cuándo</b> deja de ser nula es la medición.</p>"
    )
    for spec in PARTIAL_KEYS:
        parts.append(
            '<div class="null"><b>{label}</b> — <code>{path}</code>; {measured}</div>'.format(
                label=html.escape(spec.label),
                path=html.escape(spec.path),
                measured=html.escape(spec.measured),
            )
        )

    parts.append("<h2>Los gráficos</h2>")
    parts.append(
        '<p class="meta">Cada serie dice su rol: '
        + "; ".join(f"<b>{k}</b> = {html.escape(v)}" for k, v in ROLE_LABELS.items())
        + ".</p>"
    )
    parts.append(
        '<p class="meta">Los ejes van <b>autoescalados</b>: cada gráfico ajusta '
        "el suyo a sus propios datos, que es lo que hace visibles las magnitudes "
        "relativas (delamor, 18 nov 2026). La GUI tiene el switch para volver al "
        "eje absoluto, común a todos, que es el que permite compararlos entre sí.</p>"
    )
    for chart in CHARTS:
        encoded = _png(build_figure(chart, trace))
        parts.append(
            f'<div class="card"><img alt="{html.escape(chart.title)}" '
            f'src="data:image/png;base64,{encoded}"></div>'
        )

    parts.append("</body></html>")
    return "\n".join(parts)


def export(
    run_dir: str | Path,
    out_path: str | Path,
    *,
    title: str | None = None,
) -> Path:
    """Escribe el HTML. Escritura atómica: `.tmp` y después rename (PROTOCOLO §4)."""
    trace = read_run(run_dir)
    name = title or f"Seguimiento — {Path(run_dir).name}"
    content = build_html(trace, title=name)
    out = Path(out_path)
    temporary = out.with_suffix(out.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    temporary.replace(out)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Exporta los gráficos de una corrida a un HTML.")
    parser.add_argument("run_dir", help="la carpeta de la corrida (sólo se lee)")
    parser.add_argument("--out", default=None, help="el archivo HTML de salida")
    parser.add_argument("--title", default=None)
    args = parser.parse_args(argv)
    out = args.out or f"docs/tasks/TRACKING_{Path(args.run_dir).name}.html"
    written = export(args.run_dir, out, title=args.title)
    print(f"escrito: {written} ({written.stat().st_size / 1024:.0f} KB)")
    return 0


if __name__ == "__main__":  # pragma: no cover - CLI
    raise SystemExit(main())
