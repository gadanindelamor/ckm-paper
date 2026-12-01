"""Lector de la carpeta de una corrida. **Sólo lee.**

Tres reglas, y las tres se sostienen con un test:

1. **No escribe nada.** Ninguna función de este módulo abre un archivo en modo
   de escritura, ni crea, ni renombra, ni toca `mtime`. El test
   `test_tracking_reader_no_escribe` compara la carpeta byte por byte antes y
   después.
2. **Tolera una línea a medio escribir.** En el modo en vivo la corrida está
   escribiendo mientras el lector lee, así que la última línea de un `.jsonl`
   puede estar cortada. Esa línea se **cuenta** (`n_unreadable`) y se saltea;
   no interrumpe la lectura ni se rellena con nada.
3. **Ausencia no es cero, y tampoco es `None`.** `get_path` devuelve el
   centinela `MISSING` cuando la clave no está en el registro, y el valor tal
   cual cuando está —incluido `None`, que es un nulo **registrado**: alguien
   lo escribió—. Los gráficos muestran las tres cosas distinto.

Las claves que lee son las **medidas** en el vivo del 16 nov 2026
(`process/serie2_caso0_20261116T034400Z/`); el mapa está en `key_map`.

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Sequence


class _Missing:
    """El centinela de la ausencia. Distinto de `None`, que es un nulo registrado."""

    __slots__ = ()

    def __repr__(self) -> str:  # pragma: no cover - sólo para leer un traceback
        return "MISSING"

    def __bool__(self) -> bool:
        return False


MISSING = _Missing()

#: Los archivos `.jsonl` de una corrida, medidos en el vivo del 16 nov 2026.
JSONL_FILES: tuple[str, ...] = (
    "monitor_trajectory.jsonl",
    "device_decisions.jsonl",
    "device_log.jsonl",
    "channel_messages.jsonl",
    "channel_ticks.jsonl",
    "call_filter_records.jsonl",
    "rebuild_decisions.jsonl",
)

#: Los `.json` de una corrida. El log del driver no tiene nombre fijo: se
#: busca por el sufijo `_log.json`.
JSON_FILES: tuple[str, ...] = (
    "corpus_state.json",
    "corpus_G_state.json",
    "rebuild_state.json",
    "calibrate_segment.json",
)

DRIVER_LOG_SUFFIX = "_log.json"


@dataclass(frozen=True)
class FileRead:
    """Lo que salió de leer un archivo, con lo que no se pudo leer declarado."""

    name: str
    exists: bool
    records: tuple[dict[str, Any], ...] = ()
    n_lines: int = 0
    n_unreadable: int = 0

    @property
    def n_records(self) -> int:
        return len(self.records)


@dataclass(frozen=True)
class RunTrace:
    """Una corrida leída. `files` por nombre; `documents` para los `.json`."""

    run_dir: Path
    files: dict[str, FileRead] = field(default_factory=dict)
    documents: dict[str, Any] = field(default_factory=dict)
    driver_log_name: str | None = None

    def records(self, name: str) -> tuple[dict[str, Any], ...]:
        read = self.files.get(name)
        return read.records if read is not None else ()

    def has(self, name: str) -> bool:
        read = self.files.get(name)
        return bool(read is not None and read.exists)

    @property
    def unreadable_lines(self) -> dict[str, int]:
        """Por archivo, cuántas líneas no se pudieron leer (0 no se lista)."""
        return {n: r.n_unreadable for n, r in self.files.items() if r.n_unreadable}


def read_jsonl(path: Path) -> FileRead:
    """Lee un `.jsonl` salteando lo ilegible, sin escribir nada."""
    name = path.name
    if not path.is_file():
        return FileRead(name=name, exists=False)
    records: list[dict[str, Any]] = []
    n_lines = 0
    n_unreadable = 0
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            stripped = line.strip()
            if not stripped:
                continue
            n_lines += 1
            try:
                record = json.loads(stripped)
            except (ValueError, UnicodeDecodeError):
                # La última línea de un vivo puede estar a medio escribir.
                n_unreadable += 1
                continue
            if isinstance(record, dict):
                records.append(record)
            else:
                n_unreadable += 1
    return FileRead(
        name=name,
        exists=True,
        records=tuple(records),
        n_lines=n_lines,
        n_unreadable=n_unreadable,
    )


def read_json(path: Path) -> Any:
    """Lee un `.json`. Devuelve `MISSING` si no está o si está a medio escribir."""
    if not path.is_file():
        return MISSING
    try:
        with path.open("r", encoding="utf-8", errors="replace") as handle:
            return json.load(handle)
    except (ValueError, UnicodeDecodeError, OSError):
        return MISSING


def find_driver_log(run_dir: Path) -> Path | None:
    """El log del driver: el único `*_log.json` de la carpeta, si está."""
    candidates = sorted(
        p for p in run_dir.glob(f"*{DRIVER_LOG_SUFFIX}") if p.is_file()
    )
    return candidates[0] if candidates else None


def read_run(run_dir: str | Path) -> RunTrace:
    """Lee una corrida entera. No escribe, no crea la carpeta, no falla si falta un archivo."""
    path = Path(run_dir)
    files = {name: read_jsonl(path / name) for name in JSONL_FILES}
    documents: dict[str, Any] = {
        name: read_json(path / name) for name in JSON_FILES
    }
    driver_log = find_driver_log(path)
    driver_log_name = None
    if driver_log is not None:
        driver_log_name = driver_log.name
        documents["driver_log"] = read_json(driver_log)
    else:
        documents["driver_log"] = MISSING
    return RunTrace(
        run_dir=path,
        files=files,
        documents=documents,
        driver_log_name=driver_log_name,
    )


def get_path(record: Any, dotted: str) -> Any:
    """`panel.coco.triggers` → el valor, o `MISSING` si la clave no está."""
    current = record
    for part in dotted.split("."):
        if not isinstance(current, dict) or part not in current:
            return MISSING
        current = current[part]
    return current


@dataclass(frozen=True)
class SeriesData:
    """Una serie leída de la traza, con su estado declarado.

    - `absent`: la clave no apareció en **ningún** registro. Es una ausencia:
      no se grafica, se escribe.
    - `n_null`: cuántas veces la clave estaba y valía `None` (nulo registrado).
    - `n_records`: cuántos registros se recorrieron.
    """

    label: str
    x: tuple[float, ...] = ()
    y: tuple[float, ...] = ()
    absent: bool = True
    n_null: int = 0
    n_records: int = 0
    n_non_numeric: int = 0

    @property
    def has_points(self) -> bool:
        return bool(self.y)

    @property
    def status(self) -> str:
        """Una línea que dice qué se pudo medir. Va al gráfico, no a un JSON."""
        if self.absent:
            return "no está en la traza"
        if not self.y and self.n_null:
            return f"registrada como None en {self.n_null}/{self.n_records}"
        if self.n_null:
            return f"{len(self.y)}/{self.n_records} con valor; {self.n_null} None"
        return f"{len(self.y)}/{self.n_records}"


def numeric_series(
    records: Sequence[dict[str, Any]],
    dotted: str,
    *,
    label: str,
    x_key: str = "t",
) -> SeriesData:
    """Extrae `dotted` de cada registro como serie numérica contra `x_key`.

    `True`/`False` cuentan como 1 y 0: así una conexión o un `stop_applied`
    se puede ver en el tiempo sin recalcular nada.
    """
    xs: list[float] = []
    ys: list[float] = []
    found = False
    n_null = 0
    n_non_numeric = 0
    for index, record in enumerate(records):
        value = get_path(record, dotted)
        if value is MISSING:
            continue
        found = True
        if value is None:
            n_null += 1
            continue
        if isinstance(value, bool):
            value = 1.0 if value else 0.0
        elif isinstance(value, (int, float)):
            value = float(value)
        else:
            n_non_numeric += 1
            continue
        x_value = get_path(record, x_key)
        if x_value is MISSING or x_value is None or isinstance(x_value, bool):
            x_value = index
        elif not isinstance(x_value, (int, float)):
            x_value = index
        xs.append(float(x_value))
        ys.append(value)
    return SeriesData(
        label=label,
        x=tuple(xs),
        y=tuple(ys),
        absent=not found,
        n_null=n_null,
        n_records=len(records),
        n_non_numeric=n_non_numeric,
    )


def categorical_spans(
    records: Sequence[dict[str, Any]],
    dotted: str,
    *,
    x_key: str = "t",
) -> list[tuple[float, float, str]]:
    """Tramos `(x_desde, x_hasta, valor)` de una clave de texto, sin recalcular.

    Sirve para pintar `zone` y `temp_signal` como franjas: el valor vale desde
    su registro hasta el siguiente. Si la clave no está, la lista es vacía y el
    gráfico lo declara como ausencia.
    """
    points: list[tuple[float, str]] = []
    for index, record in enumerate(records):
        value = get_path(record, dotted)
        if value is MISSING or value is None:
            continue
        x_value = get_path(record, x_key)
        if not isinstance(x_value, (int, float)) or isinstance(x_value, bool):
            x_value = index
        points.append((float(x_value), str(value)))
    spans: list[tuple[float, float, str]] = []
    for position, (x_value, value) in enumerate(points):
        if position + 1 < len(points):
            end = points[position + 1][0]
        else:
            end = x_value + 1.0
        if spans and spans[-1][2] == value and spans[-1][1] == x_value:
            spans[-1] = (spans[-1][0], end, value)
        else:
            spans.append((x_value, end, value))
    return spans


def count_by(
    records: Iterable[dict[str, Any]],
    dotted: str,
) -> dict[str, int]:
    """Cuenta los valores de una clave. `MISSING` no se cuenta como categoría."""
    counts: dict[str, int] = {}
    for record in records:
        value = get_path(record, dotted)
        if value is MISSING:
            continue
        key = "None" if value is None else str(value)
        counts[key] = counts.get(key, 0) + 1
    return counts
