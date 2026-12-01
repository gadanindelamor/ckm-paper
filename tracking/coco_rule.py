"""
coco_rule.py — ¿COCO disparó cuando su regla lo pedía?

El criterio es de delamor (16 nov 2026): que COCO comprima *"cuando
corresponda, según los umbrales y criterios de su fórmula"*. Eso vuelve la
pregunta **decidible**: se toma la traza de un vivo y, evaluación por
evaluación, se compara **la regla del código** contra **lo que quedó
registrado**.

Medido así por primera vez el 17 nov 2026 sobre el vivo del 16 (6 disparos, 0
desacuerdos en 42 evaluaciones). Opus lo pidió como comando el mismo día
(`BANDEJA_opus`, 02:05 UTC): *"que esa verificación sea un comando que se corra
sobre la traza de cualquier vivo… Así delamor no depende de acordarse de
pedirla"*. Esto es ese comando, y lo usan los dos: el medidor de
`tools/measure/` y el gráfico de la GUI.

**La regla no se reescribe acá: se importa.** `zone` sale de
`COCO._classify_zone`, el método real, llamado con un objeto mínimo que lleva
los dos umbrales **que la traza registró en esa evaluación** —no los de hoy—.
Reimplementar la comparación sería un segundo corazón, y el proyecto ya pagó
por eso.

**Lo único que no se puede importar es la línea que dispara**, porque vive
adentro de `observe()`: `if zone in ("degrading", "deep")`. Está acá como
`ZONAS_QUE_DISPARAN`, y `verificar_fuente_de_la_regla()` **lee `coco.py` y
confirma que esa línea sigue diciendo lo mismo**. Si alguien la cambia, el
chequeo lo dice en vez de medir contra una regla que ya no existe.

**No regula nada.** Mide y reporta.

Escrito el 17 nov 2026 por Code (Opus 5), `TEXTO_PARA_CODE_38_v2` punto 6.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Optional, Sequence

_SERVICES = Path(__file__).resolve().parent.parent / "services"
if str(_SERVICES) not in sys.path:
    sys.path.insert(0, str(_SERVICES))

from coco import COCO, ZONA_UNKNOWN  # noqa: E402

#: Las zonas en las que `observe()` comprime. Es la única parte de la regla que
#: no se puede importar: está adentro del método, no en una constante.
ZONAS_QUE_DISPARAN = ("degrading", "deep")

#: La línea de `coco.py` que esta constante copia. Se verifica, no se supone.
LINEA_FUENTE = 'if zone in ("degrading", "deep"):'


class _UmbralesDeLaTraza:
    """El mínimo que `_classify_zone` necesita: los dos umbrales **de esa
    evaluación**, leídos de la traza. Usar los de hoy mediría otra corrida."""

    __slots__ = ("threshold", "frac_rec_min")

    def __init__(self, threshold: float, frac_rec_min: float) -> None:
        self.threshold = threshold
        self.frac_rec_min = frac_rec_min


def verificar_fuente_de_la_regla() -> dict:
    """Que `coco.py` siga disparando en las mismas zonas que dice acá."""
    fuente = (_SERVICES / "coco.py").read_text(encoding="utf-8")
    coincide = LINEA_FUENTE in fuente
    return {
        "coincide": coincide,
        "linea_esperada": LINEA_FUENTE,
        "causa": None if coincide else (
            "la línea que dispara cambió en services/coco.py: lo de abajo "
            "compara contra una regla que ya no es la del código"
        ),
    }


def _valor(d: Any, *camino: str) -> Any:
    for parte in camino:
        if not isinstance(d, dict) or parte not in d:
            return None
        d = d[parte]
    return d


def check_firing_rule(records: Sequence[dict]) -> dict:
    """
    Compara, evaluación por evaluación, la regla contra lo registrado.

    `records` son las líneas de `monitor_trajectory.jsonl`. De cada una se leen
    `D_ckm`, `frac_rec`, los dos umbrales **de esa evaluación**, la `zone` y el
    `stop_applied` que quedaron escritos.

    Devuelve las evaluaciones con su zona esperada y la registrada, los
    disparos, y **los desacuerdos**. Una evaluación sin los datos para decidir
    se cuenta aparte (`sin_datos`): no es un acuerdo.
    """
    fuente = verificar_fuente_de_la_regla()
    filas = []
    desacuerdos = []
    disparos = 0
    sin_datos = 0

    for indice, registro in enumerate(records):
        panel = registro.get("panel", {})
        termo = panel.get("thermostat") or {}
        umbrales = _valor(panel, "coco", "thresholds") or {}
        D_ckm = termo.get("D_ckm")
        frac_rec = termo.get("frac_rec")
        umbral = umbrales.get("D_CKM_THRESHOLD")
        minimo = umbrales.get("FRAC_REC_MIN")
        zona_registrada = termo.get("zone")
        disparo = termo.get("stop_applied")
        t = registro.get("t", indice)

        if umbral is None or minimo is None or zona_registrada is None:
            sin_datos += 1
            filas.append({"t": t, "causa": "la traza no trae los umbrales o la zona"})
            continue

        zona_esperada = COCO._classify_zone(
            _UmbralesDeLaTraza(umbral, minimo), D_ckm, frac_rec
        )
        disparo_esperado = zona_esperada in ZONAS_QUE_DISPARAN
        if disparo:
            disparos += 1

        fila = {
            "t": t,
            "D_ckm": D_ckm,
            "D_CKM_THRESHOLD": umbral,
            "frac_rec": frac_rec,
            "FRAC_REC_MIN": minimo,
            "zona_registrada": zona_registrada,
            "zona_esperada": zona_esperada,
            "disparo_registrado": bool(disparo),
            "disparo_esperado": disparo_esperado,
            "coincide": (zona_esperada == zona_registrada
                         and disparo_esperado == bool(disparo)),
        }
        filas.append(fila)
        if not fila["coincide"]:
            desacuerdos.append(fila)

    return {
        "n_evaluaciones": len(records),
        "n_disparos": disparos,
        "n_desacuerdos": len(desacuerdos),
        "n_sin_datos": sin_datos,
        "desacuerdos": desacuerdos,
        "filas": filas,
        "fuente_de_la_regla": fuente,
        "zonas_que_disparan": list(ZONAS_QUE_DISPARAN),
        "zona_sin_medicion": ZONA_UNKNOWN,
        "usado_para_regular": False,
    }
