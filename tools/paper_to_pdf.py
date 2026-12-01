"""paper_to_pdf.py — turn a paper Markdown file into a PDF, with no external binaries.

Written on 1 Dec 2026 by Code (Opus 5), for the CP8 of
`docs/tasks/TASK_delamor_crear_ckm-paper_GUI_v1.md` (texto 49). Before this,
**no PDF of the paper had ever been produced in this repo**: there was no
recipe, no tracked PDF, and no binary installed (`pandoc`, `wkhtmltopdf`,
`weasyprint`, LaTeX and LibreOffice were all absent). This script is the
recipe, so the next PDF is not a one-off.

### What it does

Markdown -> HTML (`markdown`, with tables, fenced code, footnotes and
attribute lists) -> PDF (`weasyprint`). The stylesheet is inline and
deliberately plain: A4, serif body, monospace for code, tables that do not
split a row across pages, and `§`-level headings kept with the text under
them.

### What it does NOT do (M.M.)

- **It does not typeset mathematics.** The paper writes its formulas as
  Unicode text (`N_eff = 1/Σm_i²`), and they come out as text. There is no
  LaTeX here, so anything written as `$...$` would appear verbatim.
- It does not add a cover, a table of contents or page headers.
- It does not read the repo: the only input is the file given as an argument.

### Use

    python3 tools/paper_to_pdf.py <entrada.md> [salida.pdf]

With no output path, it writes the input path with the `.pdf` extension, and
**refuses to overwrite an existing file** (same rule as the mechanism's
reports: a file that exists is not rewritten).

Needs `markdown` and `weasyprint` (`pip install markdown weasyprint`); neither
is declared in `pyproject.toml`, because nothing in the suite uses them.
"""
from __future__ import annotations

import sys
from pathlib import Path

CSS = """
@page { size: A4; margin: 20mm 18mm; @bottom-center { content: counter(page); font-size: 9pt; color: #555; } }
body { font-family: "DejaVu Serif", Georgia, serif; font-size: 10pt; line-height: 1.45; color: #111; }
h1 { font-size: 18pt; line-height: 1.25; margin: 0 0 12pt; }
h2 { font-size: 13pt; margin: 16pt 0 6pt; break-after: avoid; }
h3 { font-size: 11pt; margin: 12pt 0 4pt; break-after: avoid; }
h4 { font-size: 10pt; margin: 10pt 0 4pt; break-after: avoid; }
p { margin: 0 0 7pt; text-align: justify; }
code, pre { font-family: "DejaVu Sans Mono", monospace; font-size: 8.5pt; }
pre { background: #f6f6f6; padding: 6pt; white-space: pre-wrap; word-wrap: break-word; }
blockquote { margin: 6pt 0 6pt 10pt; padding-left: 8pt; border-left: 2pt solid #ccc; color: #333; }
table { border-collapse: collapse; width: 100%; font-size: 8.5pt; margin: 6pt 0; }
th, td { border: 0.5pt solid #bbb; padding: 3pt 4pt; text-align: left; vertical-align: top; }
th { background: #eee; }
tr { break-inside: avoid; }
hr { border: none; border-top: 0.5pt solid #ccc; margin: 10pt 0; }
a { color: #0b3; color: #06c; text-decoration: none; word-break: break-all; }
"""


def build(src: Path, dst: Path) -> None:
    import markdown
    from weasyprint import CSS as WCSS, HTML

    html = markdown.markdown(
        src.read_text(encoding="utf-8"),
        extensions=["tables", "fenced_code", "footnotes", "attr_list", "sane_lists"],
    )
    doc = f"<!doctype html><html><head><meta charset='utf-8'><title>{src.stem}</title></head><body>{html}</body></html>"
    HTML(string=doc, base_url=str(src.parent)).write_pdf(str(dst), stylesheets=[WCSS(string=CSS)])


def main(argv: list[str]) -> int:
    if not 1 <= len(argv) <= 2:
        print(__doc__)
        return 2
    src = Path(argv[0])
    dst = Path(argv[1]) if len(argv) == 2 else src.with_suffix(".pdf")
    if not src.is_file():
        print(f"no existe: {src}")
        return 2
    if dst.exists():
        print(f"ya existe, no se reescribe: {dst}")
        return 2
    build(src, dst)
    print(f"{dst}  ({dst.stat().st_size / 1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
