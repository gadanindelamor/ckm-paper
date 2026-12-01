"""
trace_ip.py — los puntos de cambio de régimen de una corrida

`trace_ip` es la ficha 27 del inventario: **delamor decidió que se identifica y
se muestra**, y lo que faltaba era **elegir sobre qué cantidad se mide el
cambio de régimen**. Elegirla es elegir qué se afirma, así que **este módulo no
elige**: mide las **cuatro candidatas que existen** y las devuelve a las
cuatro. Cuál es *el* `trace_ip` lo decide delamor mirándolas
(`TASK_metrics_integration_v1`, unidad 2, punto 12).

Las cuatro, medidas en la traza del vivo del 16 nov:

    D_ckm         numérica   `panel.D_ckm`
    N_eff         numérica   `panel.N_eff`
    zone          de texto   `panel.thermostat.zone`            (stable/deep)
    temp_signal   de texto   `panel.thermostat.temp_signal.signal`

**Dos métodos, porque son dos clases de cantidad y mezclarlas sería inventar
una.** En una serie de texto el cambio de régimen **está escrito**: es donde el
valor cambia, sin estimar nada. En una serie numérica hay que estimarlo, y acá
se usa el corte más simple que se puede declarar entero: **una sola partición**
que maximiza la diferencia de medias entre lo de antes y lo de después
(segmentación binaria de un nivel). No hay umbral de significancia, no hay
p-valor y **no se afirma que el corte exista**: se dice dónde está el máximo y
cuánto vale. Un corte siempre sale; que signifique algo es otra pregunta.

**Nada de esto regula.**

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

from typing import Optional, Sequence

import numpy as np

#: Las cuatro candidatas, con su ruta en el panel. **Las cuatro se reportan.**
CANDIDATES = (
    ("D_ckm", "panel.D_ckm", "numeric"),
    ("N_eff", "panel.N_eff", "numeric"),
    ("zone", "panel.thermostat.zone", "categorical"),
    ("temp_signal", "panel.thermostat.temp_signal.signal", "categorical"),
)

#: Mínimo de puntos para intentar un corte numérico. Con menos, "antes" y
#: "después" no son dos muestras: son dos puntos.
MIN_POINTS = 4


def numeric_change_point(values: Sequence[Optional[float]]) -> dict:
    """
    El corte que **maximiza la diferencia de medias** entre antes y después.

    Devuelve el índice del corte, las dos medias y el salto. `None` **con
    causa** si hay menos de `MIN_POINTS` valores: no es un 0.

    **No dice si el corte es significativo.** Siempre hay un máximo, incluso
    en ruido: el número es dónde está y cuánto vale, no que haya pasado algo.
    """
    limpios = [(i, float(v)) for i, v in enumerate(values)
               if v is not None and np.isfinite(v)]
    if len(limpios) < MIN_POINTS:
        return {"index": None, "jump": None, "n": len(limpios),
                "causa": f"menos de {MIN_POINTS} valores medibles"}
    idx = np.array([i for i, _ in limpios])
    y = np.array([v for _, v in limpios], dtype=float)
    mejor = None
    for corte in range(1, len(y)):
        antes, despues = y[:corte], y[corte:]
        salto = abs(float(antes.mean()) - float(despues.mean()))
        if mejor is None or salto > mejor[0]:
            mejor = (salto, corte, float(antes.mean()), float(despues.mean()))
    salto, corte, media_antes, media_despues = mejor
    if salto == 0.0:
        # Una serie que no se mueve no tiene corte. Devolver un índice igual
        # —el primero que empató— sería inventar un punto de cambio donde no
        # hay ninguno.
        return {"index": None, "jump": 0.0, "mean_before": media_antes,
                "mean_after": media_despues, "n": len(y),
                "method": "una sola partición, máxima diferencia de medias",
                "significance": None,
                "causa": "la serie no se mueve: no hay corte"}
    return {
        "index": int(idx[corte]),
        "jump": salto,
        "mean_before": media_antes,
        "mean_after": media_despues,
        "n": len(y),
        "method": "una sola partición, máxima diferencia de medias",
        "significance": None,
        "causa": None,
    }


def categorical_changes(values: Sequence[Optional[str]]) -> dict:
    """
    Dónde **cambia** el valor. En una serie de texto no se estima nada: el
    cambio de régimen está escrito.
    """
    cambios = []
    anterior = None
    visto = False
    for i, v in enumerate(values):
        if v is None:
            continue
        if visto and v != anterior:
            cambios.append({"index": i, "from": anterior, "to": v})
        anterior = v
        visto = True
    return {
        "changes": cambios,
        "n_changes": len(cambios),
        "values_seen": sorted({str(v) for v in values if v is not None}),
        "method": "los cambios están escritos: no se estima nada",
        "causa": None if visto else "ningún valor medible",
    }


def trace_ip(series: dict) -> dict:
    """
    Las **cuatro** candidatas, medidas, sin elegir ninguna.

    `series` es `{nombre: [valores en orden de evaluación]}`. Lo que falte se
    reporta con su causa y no se rellena.

    **No elige**: la salida no tiene un "el" `trace_ip`, y eso es la decisión
    que queda de delamor (inventario, ficha 27).
    """
    salida: dict = {
        "candidates": {},
        "elegida": None,
        "nota": ("las cuatro se miden y ninguna se elige: cuál es *el* trace_ip "
                 "es elegir qué se afirma, y lo decide delamor"),
        "usado_para_regular": False,
    }
    for nombre, ruta, clase in CANDIDATES:
        valores = series.get(nombre)
        if not valores:
            salida["candidates"][nombre] = {
                "path": ruta, "kind": clase,
                "causa": "no hay serie para esta cantidad en la corrida",
            }
            continue
        medido = (numeric_change_point(valores) if clase == "numeric"
                  else categorical_changes(valores))
        salida["candidates"][nombre] = {"path": ruta, "kind": clase, **medido}
    return salida
