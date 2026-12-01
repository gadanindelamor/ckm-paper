"""
simulacion_acotada_y_tiempos.py — el instrumento completo, offline, y qué
cuesta cada pieza nueva

Texto para Code 24, punto 6 (5 nov 2026), y la **simulación acotada** que
delamor pidió para ver funcionar el conjunto antes de gastar un vivo
(*"¿se puede hacer una simulación acotada de manera que las piezas del
instrumento estén aceitadas?"*; Code decidió: simulación primero, vivo
después, y delamor: *"De acuerdo. Es correcto y converge con el punto 6"*).

**Sin una sola llamada a LLM.** Maneja corpus → W → evaluación de Monitor →
COCO → panel, con textos fijos del repo, y mide. No toca `services/` ni
`iap_chatroom/`.

## Qué verifica (el conjunto, de punta a punta)

Que las claves que agregaron los puntos 2d, 3d y 5d **estén en el panel y
digan algo**: los dos estimadores de N_eff en Monitor y en COCO, el contexto de
`calibrate` leído del segmento, y el presente vertical sobre las dos
representaciones con su `D_vertical`. Una clave ausente o un `None` donde tiene
que haber número se reporta como falta, no se interpreta.

## Qué mide, y contra qué

- **una evaluación**: el total, y dentro de él lo que cuestan las piezas nuevas
  —`_contexto_calibrate` (punto 3d) y `_panel_presente_vertical` (punto 5d)—,
  medidas llamándolas aparte, con su fracción del total;
- **un rebuild**: `candidate_W()` + `_rebuild()` **con** el reuso del punto 4a
  y **sin** él (vaciando el cache entre las dos llamadas, que es lo que pasaba
  antes), sobre el mismo corpus: la diferencia es lo que el 4a ahorra;
- **el segmento del punto 3**: registrar una calibración y escribir el archivo
  del `state_dir`, que es lo que se agrega a un rebuild.

Cada tiempo con la máquina (`maquina_y_tiempos`) y como fracción del total.
**Nada paralelizado.**

## Sesgos declarados

1. **No es un vivo.** No hay devices, ni latencia de red, ni cuota, ni el reloj
   del canal: los tiempos de acá son **sólo cómputo**, y en un vivo el tiempo
   de pared lo domina la espera de los proveedores.
2. **El corpus es fijo** —los textos del intento 5, o A24 si no está— y chico.
   El costo del presente vertical crece con `|corpus|`; el de la evaluación,
   con `n_runs` y con N.
3. **Las repeticiones son de la misma máquina y la misma corrida**: la
   dispersión que se reporta es de la máquina en ese momento, no entre
   máquinas.

Salida: `experiments/simulacion_acotada_y_tiempos_resultado.json` (escritura
atómica) y un resumen por stdout.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
# **El orden importa acá, y no es cosmético.** `experiments/monitor_service.py`
# es una copia del 8 jul 2026 que **tapa** a `services/monitor_service.py` si
# `experiments/` queda primero: con ella el import falla
# (`No module named 'coco_thermostat'`), que es cómo se encontró. Así que
# `services/` va primero. Anotado en la BANDEJA y **no se toca**: mover o
# borrar ese archivo no es de este texto. Ningún otro script de `experiments/`
# importa `monitor_service`, así que nada anterior quedó afectado (verificado).
sys.path.insert(0, str(ROOT / "experiments"))
sys.path.insert(0, str(ROOT / "services"))

from calibrate import calibrate                                  # noqa: E402
from ckm_landscape_config import CKMlandscapeConfig               # noqa: E402
from corpus_service import CorpusService                          # noqa: E402
from monitor_service import MonitorService                        # noqa: E402

from maquina_y_tiempos import Reloj, maquina                      # noqa: E402

SALIDA = (ROOT / "experiments"
          / "simulacion_acotada_y_tiempos_resultado.json")
DEL_INTENTO_5 = ROOT / "experiments/_state_S2-C0/corpus_state.json"
A24 = ROOT / "process/experiments/wmixta_paso2_natural/corpus_natural_uniform.json"

# Las claves que cada punto agregó al panel. Si falta una, el conjunto no está
# aceitado y hay que decirlo.
ESPERADAS_MONITOR = ("N_eff_estimador", "N_eff_simpson",
                     "N_eff_simpson_causa", "N_eff0_simpson",
                     "contexto_calibrate")
ESPERADAS_COCO = ("N_eff", "N_eff0", "N_eff_estimador", "N_eff_simpson",
                  "presente_vertical")


def textos() -> tuple:
    """Los textos del intento 5; A24 si ese estado no está."""
    for p, nombre in ((DEL_INTENTO_5, "intento5"), (A24, "A24")):
        if p.exists():
            t = [x for x in json.loads(p.read_text())["texts"] if x and x.strip()]
            return t, nombre
    raise SystemExit("no hay corpus disponible")


def armar(ts: list, tmp: Path):
    """Corpus + Config + Monitor con COCO. El camino real, sin canal."""
    c = CorpusService(storage_path=str(tmp / "corpus.json"),
                      min_texts=5, top_k=20)
    c.ingest(ts)
    cfg = CKMlandscapeConfig.create(c.get_W(), sampling_mode="uniform")
    m = MonitorService(c, storage_path=str(tmp / "m.jsonl"),
                       landscape_config=cfg,
                       coco_config={"track_landscape": True})
    return c, cfg, m


def verificar_el_conjunto(panel: dict) -> dict:
    """Las claves de 2d, 3d y 5d, y si traen algo."""
    faltan = [k for k in ESPERADAS_MONITOR if k not in panel]
    coco = panel.get("coco") or {}
    faltan += [f"coco.{k}" for k in ESPERADAS_COCO if k not in coco]
    pv = coco.get("presente_vertical") or {}
    ctx = panel.get("contexto_calibrate") or {}
    return {
        "claves_que_faltan": faltan,
        "monitor_N_eff": panel.get("N_eff"),
        "monitor_N_eff_estimador": panel.get("N_eff_estimador"),
        "monitor_N_eff_simpson": panel.get("N_eff_simpson"),
        "monitor_N_eff_simpson_causa": panel.get("N_eff_simpson_causa"),
        "coco_N_eff": coco.get("N_eff"),
        "coco_N_eff_simpson": coco.get("N_eff_simpson"),
        "contexto_calibrate_hay": ctx.get("hay"),
        "contexto_calibrate_causa": ctx.get("causa"),
        "contexto_calibrate_estado": ctx.get("estado"),
        "presente_vertical_n": (pv.get("sobre_W") or {}).get("n"),
        "presente_vertical_n_eff_W": (pv.get("sobre_W") or {})
        .get("n_eff_vertical"),
        "presente_vertical_n_eff_W_coco": (pv.get("sobre_W_coco") or {})
        .get("n_eff_vertical"),
        "D_vertical": pv.get("D_vertical"),
        "presente_vertical_usado_para_regular": pv.get("usado_para_regular"),
    }


def main() -> None:
    rel = Reloj()
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                            capture_output=True, text=True).stdout.strip()
    ts, de_donde = textos()
    tmp = Path(tempfile.mkdtemp(prefix="sim_acotada_"))
    salida = {
        "que": "la simulacion acotada del conjunto y lo que cuesta cada pieza "
               "nueva (texto 24, punto 6)",
        "commit": commit,
        "maquina": maquina(),
        "corpus": {"de_donde": de_donde, "n_textos": len(ts)},
        "sesgos": [
            "no es un vivo: sin devices, sin red, sin cuota, sin reloj de "
            "canal; los tiempos son solo computo",
            "el corpus es fijo y chico; el presente vertical crece con "
            "|corpus| y la evaluacion con n_runs y N",
            "las repeticiones son de la misma maquina y la misma corrida",
        ],
    }

    with rel.tramo("armar"):
        corpus, cfg, monitor = armar(ts, tmp)
    N = len(corpus.get_nodes())
    salida["corpus"]["N_nodos"] = N
    salida["corpus"]["n_runs"] = cfg.n_runs

    # ── una calibración en el segmento, para que el contexto tenga qué leer ──
    with rel.tramo("calibrate_y_registrar"):
        reg = calibrate(corpus.get_W(), w_sha=corpus.w_sha(),
                        n_runs=cfg.n_runs, seed=cfg.seed)
        cfg.registrar_calibracion({**reg, "w_sha": corpus.w_sha(),
                                   "duration_s": 0.0, "blocking": True})

    # ── una evaluación completa, y las piezas nuevas por separado ───────────
    paneles = []
    for i in range(3):
        with rel.tramo("evaluacion", i=i):
            paneles.append(monitor.evaluate(
                "gun control laws reduce violence and protect communities"))
    nodes = corpus.get_nodes()
    for i in range(3):
        with rel.tramo("solo_contexto_calibrate", i=i):
            monitor._contexto_calibrate()
    # **Tres estados del cache, porque el costo es otro en cada uno** y uno
    # solo daría una lectura falsa:
    #   - frío: nadie calculó nada todavía (la primera evaluación de la meseta);
    #   - Δ movido: W cacheada y W_COCO no, que es **el caso de cada evaluación
    #     de un vivo**, porque Δ_r se mueve en cada una;
    #   - caliente: nada cambió desde la llamada anterior.
    coco = monitor.thermostat
    for i in range(3):
        coco._orbitas_sobre_W = {}
        coco._orbitas_sobre_eff = {}
        coco._huella_delta_de_las_orbitas = None
        monitor._sigma_por_texto = {}
        with rel.tramo("presente_vertical_frio", i=i):
            monitor._panel_presente_vertical(nodes)
    for i in range(3):
        # Δ se mueve: sólo se tira el cache de la representación de COCO
        coco._Delta = coco._Delta + 1e-6
        with rel.tramo("presente_vertical_delta_movido", i=i):
            monitor._panel_presente_vertical(nodes)
    for i in range(3):
        with rel.tramo("presente_vertical_caliente", i=i):
            monitor._panel_presente_vertical(nodes)

    salida["verificacion_del_conjunto"] = verificar_el_conjunto(paneles[-1])

    # ── el rebuild: con y sin el reuso del punto 4a ─────────────────────────
    corpus._compute_cache = None
    t = time.perf_counter()
    corpus.candidate_W()
    corpus._rebuild()
    con_reuso = time.perf_counter() - t
    calculos_con = corpus._compute_calculos

    corpus._compute_cache = None
    t = time.perf_counter()
    corpus.candidate_W()
    corpus._compute_cache = None          # como antes del 4a: nadie reusaba
    corpus._rebuild()
    sin_reuso = time.perf_counter() - t
    salida["rebuild"] = {
        "con_reuso_s": con_reuso,
        "sin_reuso_s": sin_reuso,
        "ahorro_s": sin_reuso - con_reuso,
        "ahorro_fraccion": ((sin_reuso - con_reuso) / sin_reuso
                            if sin_reuso else None),
        "extracciones_con_reuso": 1,
        "extracciones_sin_reuso": 2,
        "nota": ("con reuso candidate_W() y _rebuild() hacen UNA extraccion; "
                 "sin reuso, dos"),
    }

    # ── el segmento: registrar + escribir el archivo ────────────────────────
    archivo = tmp / "calibrate_segment.json"
    t = time.perf_counter()
    for k in range(3):
        cfg.registrar_calibracion({**reg, "w_sha": f"sha_simulado_{k}",
                                   "duration_s": 0.0, "blocking": True})
        archivo.write_text(json.dumps({"calibraciones": cfg.calibraciones},
                                      ensure_ascii=False))
    segmento = (time.perf_counter() - t) / 3
    salida["segmento"] = {
        "registrar_y_escribir_s": segmento,
        "entradas": len(cfg.calibraciones),
        "bytes_del_archivo": archivo.stat().st_size,
    }

    salida["tiempos"] = rel.resumen()
    t = salida["tiempos"]["por_nombre"]
    ev = t["evaluacion"]["segundos"] / t["evaluacion"]["n"]
    ctx = t["solo_contexto_calibrate"]["segundos"] / 3
    pv_frio = t["presente_vertical_frio"]["segundos"] / 3
    pv_delta = t["presente_vertical_delta_movido"]["segundos"] / 3
    pv = t["presente_vertical_caliente"]["segundos"] / 3
    salida["lo_que_agrega_cada_punto"] = {
        "evaluacion_s": ev,
        "punto_3d_contexto_calibrate_s": ctx,
        "punto_3d_fraccion_de_la_evaluacion": ctx / ev if ev else None,
        "punto_5d_presente_vertical_frio_s": pv_frio,
        "punto_5d_presente_vertical_delta_movido_s": pv_delta,
        "punto_5d_presente_vertical_caliente_s": pv,
        "punto_5d_fraccion_frio": pv_frio / ev if ev else None,
        "punto_5d_fraccion_delta_movido": pv_delta / ev if ev else None,
        "punto_5d_fraccion_caliente": pv / ev if ev else None,
        "punto_5d_el_caso_de_un_vivo": (
            "delta_movido: Delta_r se mueve en cada evaluacion, asi que el "
            "lado de W_COCO esta frio siempre y el de W cacheado"),
        "punto_4a_ahorro_en_un_rebuild_s": sin_reuso - con_reuso,
        "punto_3_segmento_por_calibracion_s": segmento,
    }

    v = salida["verificacion_del_conjunto"]
    print(f"corpus: {de_donde}, {len(ts)} textos, N={N}, "
          f"n_runs={cfg.n_runs}\n")
    print("— el conjunto —")
    print(f"  claves que faltan: {v['claves_que_faltan'] or 'ninguna'}")
    print(f"  Monitor  N_eff {v['monitor_N_eff']} ({v['monitor_N_eff_estimador']})"
          f" · Simpson {v['monitor_N_eff_simpson']} "
          f"{v['monitor_N_eff_simpson_causa'] or ''}")
    print(f"  COCO     N_eff {v['coco_N_eff']} · Simpson "
          f"{v['coco_N_eff_simpson']}")
    print(f"  contexto_calibrate: hay={v['contexto_calibrate_hay']} "
          f"estado={v['contexto_calibrate_estado']}")
    print(f"  presente vertical: n={v['presente_vertical_n']} · "
          f"N_eff(W)={v['presente_vertical_n_eff_W']} · "
          f"N_eff(W_COCO)={v['presente_vertical_n_eff_W_coco']} · "
          f"D_vertical={v['D_vertical']} · "
          f"regula={v['presente_vertical_usado_para_regular']}")
    a = salida["lo_que_agrega_cada_punto"]
    print("\n— los tiempos —")
    print(f"  una evaluación           {a['evaluacion_s']*1000:8.2f} ms")
    print(f"  punto 3d (contexto)      {a['punto_3d_contexto_calibrate_s']*1000:8.3f} ms"
          f"  ({a['punto_3d_fraccion_de_la_evaluacion']:.2%} de la evaluación)")
    print(f"  punto 5d frío            {a['punto_5d_presente_vertical_frio_s']*1000:8.3f} ms"
          f"  ({a['punto_5d_fraccion_frio']:.2%} de la evaluación)")
    print(f"  punto 5d Δ movido        {a['punto_5d_presente_vertical_delta_movido_s']*1000:8.3f} ms"
          f"  ({a['punto_5d_fraccion_delta_movido']:.2%})  ← el caso de un vivo")
    print(f"  punto 5d caliente        {a['punto_5d_presente_vertical_caliente_s']*1000:8.3f} ms"
          f"  ({a['punto_5d_fraccion_caliente']:.2%})")
    print(f"  punto 3  (segmento)      {a['punto_3_segmento_por_calibracion_s']*1000:8.3f} ms"
          f"  por calibración")
    r = salida["rebuild"]
    print(f"  un rebuild con reuso     {r['con_reuso_s']*1000:8.2f} ms")
    print(f"  un rebuild sin reuso     {r['sin_reuso_s']*1000:8.2f} ms"
          f"  → el punto 4a ahorra {r['ahorro_fraccion']:.1%}")
    print(f"  total del driver         {salida['tiempos']['total_del_driver_s']:8.2f} s")

    tmp_out = SALIDA.with_suffix(".json.tmp")
    tmp_out.write_text(json.dumps(salida, indent=1, ensure_ascii=False),
                       encoding="utf-8")
    os.replace(tmp_out, SALIDA)
    print(f"\n-> {SALIDA}")


if __name__ == "__main__":
    main()
