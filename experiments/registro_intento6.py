"""
registro_intento6.py — los datos del REG del intento 6, de su propio estado

Texto para Code 26, punto (3) (Opus 5.5, 6 nov 2026). Junta en un solo JSON lo
que el REG borrador tiene que mostrar, leído del estado preservado del vivo y
del log del driver. **Mide y registra. No interpreta**, y no toca `services/`
ni `iap_chatroom/`.

Hermano de `registro_intento5.py` (texto 21, punto 3): repite lo que ese pidió
—calibraciones, N_eff0 y margen exactos de cada W calibrada con N ≤ 21, el
Threshold de COCO, la torsión, los defaults, por device— y agrega lo que los
textos 24 y 25 pusieron en el instrumento y sólo se había probado en la suite y
en la simulación acotada.

## De dónde sale cada cosa

- `process/state_S2-C0_intento6_20261106T043301Z/` — la copia trackeada del
  `state_dir` del vivo, hecha al cerrar (punto (2) del texto 26). **No se lee
  `experiments/_state_S2-C0/`**: ese directorio lo pisa el próximo vivo, y lo
  que el REG mide tiene que poder reproducirse.
- `experiments/serie2_caso0_intento6_log.json` — el log del driver.
- las W de cada versión: reconstruidas desde los prefijos del corpus y
  **verificadas contra su sha** con `simpson_en_las_curvas.w_por_sha`. El
  estado guarda la W vigente y, de las anteriores, sólo el sha.
- el N_eff0 **exacto** y el margen: enumeración de los 2^N estados con
  `margen_exacto_14W` (texto 20, punto 1); `F(N)` de
  `piso_del_colapso.forma_cerrada`.
- ε y el paso: `CKMlandscapeConfig.epsilon_empate_de` y
  `epsilon_del_empate_16W.el_hueco` / `.verificar_el_paso` (texto 25, punto 1).

## Lo nuevo de los textos 24 y 25 que este script mide

1. **Los dos estimadores** (texto 24, 2d): `N_eff` plug-in y `N_eff_simpson`
   por evaluación de Monitor y de COCO, del mismo muestreo, con la causa
   cuando Simpson está ausente.
2. **El segmento de calibrate** (texto 24, 3c): cuántas entradas tiene y por
   qué `w_sha`, leído del archivo `calibrate_segment.json`, y si Monitor lo
   leyó como contexto (`contexto_calibrate.usado_para_regular`, que tiene que
   ser `False`).
3. **El rebuild sin repetir la extracción** (texto 24, 4). Los contadores
   `_compute_calculos` y `_compute_reusos` son atributos de la instancia de
   `CorpusService` y **nadie los persiste**: no están en el panel, ni en el
   log, ni en ningún archivo del `state_dir` (verificado el 6 nov por grep de
   `reusos`/`calculos`/`compute` sobre los 11 archivos). Vivían en el proceso
   del server, que ya no está. Así que lo que este script puede medir es
   **cuántos rebuilds ocurrieron y con qué causa**, no cuántas extracciones
   hizo cada uno. Queda declarado como lo que no se midió, con el por qué.
4. **El presente vertical** (texto 24, 5): `N_eff_vertical` (plug-in y
   Simpson) sobre W y sobre W_coco, `D_vertical`, y `usado_para_regular`, que
   tiene que ser `False`.
5. **El muestreo de cada W**: el vector de cuencas de las 200 muestras con
   seed 0, no sólo el `n_eff` que sale de él. Tres de las cuatro W de este
   vivo dieron la curva muestreada idéntica bit a bit, y con el número solo
   eso se lee como un error del registro. Con el vector se ve que no lo es.
6. **ε y el paso** (texto 25, 1): ε por W calibrada, si cabe en el hueco
   medido, y en cuántos de los 2^N estados el paso del código con ε difiere
   del exacto (tiene que ser 0).
7. **Los tiempos**, de la máquina declarada: la duración de cada calibración
   (la única que el instrumento registra), el intervalo entre evaluaciones
   consecutivas de Monitor, y la duración de cada vuelta de device, contra el
   tick del canal y el `poll_interval` **declarado por el caso**.

## Dos cosas que se declaran, no se arreglan

*Las dos se arreglaron el 7 nov 2026, por el texto 27. **Esto no cambia lo que
este script mide**, porque lee el estado del intento 6, que es de antes: ahí
las claves nuevas no existen, y seguir diciendo "no se registra" es lo
correcto para estos datos. Queda el puntero para que nadie lea esta
declaración como si valiera para un vivo posterior.*

- **La duración de cada evaluación de Monitor y de COCO no se registra.** El
  panel trae `duration_s` sólo de la calibración. Lo que hay es el *intervalo*
  entre evaluaciones (de `coco.last_evaluation_utc`), que incluye la espera, y
  no es la duración. Se reporta como intervalo, con su nombre.
  **Desde el 7 nov 2026** la línea de trayectoria lleva `evaluation_seconds`
  y `coco_seconds` (`monitor_service._persist`).
- **`calibrate_segment.json` no está en `ARCHIVOS_DE_ESTADO`**
  (`test_caso_serie2_caso0.py:452`), así que el `--reset` del próximo vivo
  **no lo preserva** y el archivo queda en el `state_dir` para la corrida
  siguiente. La copia de (2) sí lo tiene. Se declara acá, donde se observa,
  fechado el 6 nov 2026 (la regla de `readme/CONVENTIONS.md`).

Salida: `experiments/registro_intento6_resultado.json` (escritura atómica).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "services"))
sys.path.insert(0, str(ROOT / "experiments"))

import epsilon_del_empate_16W as EPS                            # noqa: E402
import margen_exacto_14W as ME                                  # noqa: E402
import piso_del_colapso as PC                                   # noqa: E402
import simpson_en_las_curvas as S                               # noqa: E402
from ckm_landscape_config import CKMlandscapeConfig             # noqa: E402
from w_version import sha256_W                                  # noqa: E402

ESTADO = ROOT / "process/state_S2-C0_intento6_20261106T043301Z"
LOG = ROOT / "experiments/serie2_caso0_intento6_log.json"
SALIDA = ROOT / "experiments/registro_intento6_resultado.json"
# lo caro (las enumeraciones de 2^N), cacheado por w_sha: la clave es el
# sha de la W y las cuentas son deterministas. Se borra y se recalcula.
CACHE = ROOT / "experiments/registro_intento6_enumeracion_cache.json"

CLAVES_TORSION = ("periodo_orbita", "cola_orbita", "n_aceptados",
                  "n_expulsados", "n_torsion", "Delta_r_sum",
                  "Delta_r_torsion_sum")


def _cmd(args: list[str]) -> str:
    try:
        return subprocess.run(args, capture_output=True, text=True,
                              timeout=20).stdout.strip()
    except Exception as e:                                       # noqa: BLE001
        return f"<{type(e).__name__}>"


def maquina() -> dict:
    """`nproc` y el modelo de CPU, medidos acá y ahora. No se suponen."""
    modelo = ""
    try:
        for linea in Path("/proc/cpuinfo").read_text().splitlines():
            if linea.lower().startswith("model name"):
                modelo = linea.split(":", 1)[1].strip()
                break
    except Exception:                                            # noqa: BLE001
        modelo = "<ilegible>"
    return {"nproc": _cmd(["nproc"]), "cpu": modelo,
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "medido_utc": datetime.now(timezone.utc).isoformat()}


def _muestreo_200(W: np.ndarray) -> dict:
    """
    El vector de cuencas de las 200 muestras con seed 0 sobre una W, y el
    `n_eff` plug-in que sale de él.

    Es lo que `calibrate` usa en λ=0. Se registra el **vector**, no sólo el
    número, porque dos W distintas con el mismo vector dan el mismo `n_eff`
    hasta el último bit, y con el número solo eso no se ve.
    """
    from landscape_engine import basin_counts, count_attractors
    cuentas, n = basin_counts(W, n_runs=200, seed=0)
    v = sorted(int(x) for x in np.asarray(cuentas).ravel().tolist())
    v.reverse()
    masas = [c / n for c in v]
    return {"n_runs": int(n), "seed": 0,
            "cuencas_tocadas": len(v), "cuentas": v,
            "suma_de_cuentas": int(sum(v)),
            "sum_m2": float(sum(m * m for m in masas)),
            "n_eff_plugin": float(count_attractors(W, n_runs=200, seed=0))}


def _enumeracion(sha: str, W: np.ndarray) -> dict:
    """
    Lo caro de una W —las cuatro enumeraciones de los 2^N estados—, cacheado
    por `w_sha` en `CACHE`.

    El cache es sano porque **la clave es el sha de la propia W** y las cuatro
    cuentas son deterministas: la misma W da los mismos números. No cachea
    nada que dependa de la corrida. Se borra el archivo y se recalcula.
    """
    cache = {}
    if CACHE.exists():
        try:
            cache = json.load(open(CACHE, encoding="utf-8"))
        except Exception:                                        # noqa: BLE001
            cache = {}
    if sha in cache:
        return cache[sha]
    eps = CKMlandscapeConfig.epsilon_empate_de(W)
    v = {"cod": ME.n_eff_exacto(W, "codigo"),
         "art": ME.n_eff_exacto(W, "exacto"),
         "hueco": EPS.el_hueco(W),
         "paso": EPS.verificar_el_paso(W, eps),
         "relax": ME.verificar_contra_relax_orbit(W, "codigo")}
    cache[sha] = v
    tmp = CACHE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(cache, indent=1, ensure_ascii=False,
                              default=str), encoding="utf-8")
    os.replace(tmp, CACHE)
    return v


def main() -> None:
    traj = [json.loads(x) for x in
            open(ESTADO / "monitor_trajectory.jsonl", encoding="utf-8")]
    log = json.load(open(LOG, encoding="utf-8"))
    ms_final = log["canal"]["monitor_state"]

    out: dict = {
        "que": "los datos del REG del intento 6 (texto 26, punto 3)",
        "estado_leido": str(ESTADO.relative_to(ROOT)),
        "log_leido": str(LOG.relative_to(ROOT)),
        "maquina": maquina(),
        "evaluaciones_de_monitor": len(traj),
        "del_log_del_driver": {
            k: log.get(k) for k in
            ("repo_commit", "python", "platform", "donde", "segundos_reales",
             "objetivo_declarado_como_sesgo", "orden", "preflight",
             "errores_fatales", "variables_no_consideradas")},
        "declarado": log["declarado"],
        "cierre": {k: ms_final.get(k) for k in
                   ("corpus_size", "n_nodes", "message_count", "D_ckm",
                    "D_ckm_form", "temp_signal", "tick", "n_agentes",
                    "corpus_status", "rebuild_senal", "rebuild_causa",
                    "n_decisiones_registradas", "textos_desde_rebuild",
                    "ciclos_sin_rebuild", "rebuild_state_error",
                    "calibrate_segment_error")},
        "firma_del_canal": log["canal"]["firma"],
    }

    # ── las calibraciones que USÓ un COCO ──────────────────────────────
    vistas, cals = set(), []
    for i, d in enumerate(traj):
        c = d.get("panel", {}).get("coco", {}).get("calibration")
        if not c:
            continue
        cond = c["condiciones"]
        clave = (cond.get("w_sha"), cond.get("t"))
        if clave in vistas:
            continue
        vistas.add(clave)
        cals.append({
            "evaluacion": i,
            "estado": c["estado"], "causa": cond.get("causa"),
            "n_runs": cond.get("n_runs"), "seed": cond.get("seed"),
            "parametros_declarados": c.get("parametros_declarados"),
            "declared_by": (c.get("parametros_declarados") or {})
            .get("declared_by"),
            "w_sha": c.get("w_sha"),
            "w_sha_live_at_calibration": c.get("w_sha_live_at_calibration"),
            "duration_s": c.get("duration_s"), "blocking": c.get("blocking"),
            "N": d["panel"]["coco"].get("N"),
            "n_eff0_muestreado": cond["curva"][0]["n_eff"],
            "n_eff_colapso_muestreado": cond["curva"][-1]["n_eff"],
            "margen_se_para": cond.get("margen_se_para"),
            "d_max": cond.get("d_max"),
            "lambda_de_d_max": cond.get("lambda_de_d_max"),
            "curva_monotona": cond.get("curva_monotona"),
            "colapso_es_el_maximo": cond.get("colapso_es_el_maximo"),
            "curva": cond.get("curva"), "valores": c.get("valores"),
        })
    for c in cals:
        N = c["N"]
        c["paridad_N"] = (None if N is None
                          else ("par" if N % 2 == 0 else "impar"))
    out["calibraciones"] = cals

    # ── el segmento de calibrate (texto 24, 3c) ────────────────────────
    #
    # El archivo es la única fuente que guarda TODAS: el campo en memoria de la
    # Config y el `punto_calibrate` del canal guardan la última.
    seg_path = ESTADO / "calibrate_segment.json"
    seg: dict = {"archivo": seg_path.name, "existe": seg_path.exists()}
    if seg_path.exists():
        raw = json.load(open(seg_path, encoding="utf-8"))
        cal_seg = raw.get("calibraciones", {})
        seg["nota_del_archivo"] = raw.get("nota")
        seg["cuantas_entradas"] = len(cal_seg)
        seg["por_w_sha"] = [{
            "w_sha": sha,
            "orden_de_registro": v.get("orden_de_registro"),
            "estado": v.get("estado"),
            "causa": (v.get("condiciones") or {}).get("causa"),
            "margen_se_para": (v.get("condiciones") or {})
            .get("margen_se_para"),
            "n_runs": (v.get("condiciones") or {}).get("n_runs"),
            "seed": (v.get("condiciones") or {}).get("seed"),
            "n_evaluaciones": (v.get("condiciones") or {})
            .get("n_evaluaciones"),
            "duration_s": v.get("duration_s"),
            "w_sha_live_at_calibration": v.get("w_sha_live_at_calibration"),
            "valores": v.get("valores"),
        } for sha, v in cal_seg.items()]
        seg["una_entrada_por_w_sha"] = len(cal_seg) == len(set(cal_seg))
    # Monitor lo leyó como contexto, y no reguló con él: una fila por
    # evaluación.
    ctxs = [d["panel"].get("contexto_calibrate") for d in traj]
    con = [c for c in ctxs if isinstance(c, dict)]
    seg["leido_por_monitor_como_contexto"] = {
        "evaluaciones_con_contexto": len(con),
        "evaluaciones_sin_la_clave": len(ctxs) - len(con),
        "usado_para_regular_valores": sorted({str(c.get("usado_para_regular"))
                                              for c in con}),
        "usado_para_regular_siempre_False":
            bool(con) and all(c.get("usado_para_regular") is False
                              for c in con),
        "cuantas_en_el_segmento_visto_por_monitor":
            sorted({c.get("cuantas_en_el_segmento") for c in con},
                   key=lambda x: (x is None, x)),
        "hay_valores": sorted({str(c.get("hay")) for c in con}),
        "shas_vistos": sorted({(c.get("w_sha") or "")[:8] for c in con}),
        "ultimo": con[-1] if con else None,
    }
    seg["no_esta_en_ARCHIVOS_DE_ESTADO"] = {
        "declarado_el": "2026-11-06",
        "donde": "test_caso_serie2_caso0.py:452 (ARCHIVOS_DE_ESTADO)",
        "consecuencia": ("el --reset del proximo vivo no lo preserva y el "
                         "archivo queda en el state_dir para la corrida "
                         "siguiente; la copia de (2) si lo tiene"),
    }
    out["segmento_de_calibrate"] = seg

    # ── los dos estimadores, por evaluación (texto 24, 2d) ─────────────
    est = []
    for i, d in enumerate(traj):
        p, co = d["panel"], d["panel"]["coco"]
        est.append({
            "evaluacion": i, "device_id": d.get("device_id"),
            "monitor": {
                "N_eff": p.get("N_eff"), "N_eff0": p.get("N_eff0"),
                "estimador": p.get("N_eff_estimador"),
                "N_eff_simpson": p.get("N_eff_simpson"),
                "N_eff_simpson_causa": p.get("N_eff_simpson_causa"),
                "N_eff0_simpson": p.get("N_eff0_simpson"),
                "N_eff0_simpson_causa": p.get("N_eff0_simpson_causa"),
                "D_ckm": p.get("D_ckm"),
            },
            "coco": {
                "N_eff": co.get("N_eff"), "N_eff0": co.get("N_eff0"),
                "estimador": co.get("N_eff_estimador"),
                "N_eff_simpson": co.get("N_eff_simpson"),
                "N_eff_simpson_causa": co.get("N_eff_simpson_causa"),
                "N_eff0_simpson": co.get("N_eff0_simpson"),
                "N_eff0_simpson_causa": co.get("N_eff0_simpson_causa"),
            },
        })

    def _resumen(lado: str) -> dict:
        prs = [(e[lado]["N_eff"], e[lado]["N_eff_simpson"]) for e in est]
        pares = [(a, b) for a, b in prs
                 if isinstance(a, (int, float))
                 and isinstance(b, (int, float))]
        difs = [b - a for a, b in pares]
        return {
            "evaluaciones": len(prs),
            "con_los_dos": len(pares),
            "simpson_ausente": sum(1 for _, b in prs if b is None),
            "causas_de_ausencia": sorted(
                {str(e[lado]["N_eff_simpson_causa"]) for e in est}),
            "estimadores_declarados": sorted({str(e[lado]["estimador"])
                                              for e in est}),
            "simpson_menos_plugin_min": min(difs) if difs else None,
            "simpson_menos_plugin_max": max(difs) if difs else None,
            "simpson_mayor_o_igual_que_plugin": all(b >= a for a, b in pares),
        }

    out["dos_estimadores"] = {
        "resumen_monitor": _resumen("monitor"),
        "resumen_coco": _resumen("coco"),
        "del_mismo_muestreo": {
            "n_runs": ms_final["parameters"].get("n_runs"),
            "sampling_mode": traj[-1]["panel"].get("sampling_mode"),
            "landscape_config": traj[-1]["panel"].get("landscape_config"),
        },
        "filas": est,
    }

    # ── el presente vertical (texto 24, 5) ─────────────────────────────
    vert = []
    for i, d in enumerate(traj):
        pv = d["panel"]["coco"].get("presente_vertical")
        if not isinstance(pv, dict):
            vert.append({"evaluacion": i, "ausente": True})
            continue
        fila = {"evaluacion": i, "hay": pv.get("hay"),
                "sigmas_en_cache": pv.get("sigmas_en_cache"),
                "D_vertical": pv.get("D_vertical"),
                "usado_para_regular": pv.get("usado_para_regular")}
        for lado in ("sobre_W", "sobre_W_coco"):
            s = pv.get(lado) or {}
            fila[lado] = {
                "n": s.get("n"), "n_orbitas": s.get("n_orbitas"),
                "cuentas": s.get("cuentas"),
                "n_eff_vertical": s.get("n_eff_vertical"),
                "n_eff_vertical_simpson": s.get("n_eff_vertical_simpson"),
                "n_eff_vertical_simpson_causa":
                    s.get("n_eff_vertical_simpson_causa"),
                "masa_maxima": s.get("masa_maxima"),
                "sigmas_distintos": s.get("sigmas_distintos"),
                "orbitas_calculadas_ahora": s.get("orbitas_calculadas_ahora"),
                "orbitas_reusadas_o_repetidas":
                    s.get("orbitas_reusadas_o_repetidas"),
            }
        vert.append(fila)
    conv = [v for v in vert if not v.get("ausente")]
    out["presente_vertical"] = {
        "evaluaciones_con_presente_vertical": len(conv),
        "evaluaciones_sin_la_clave": len(vert) - len(conv),
        "usado_para_regular_siempre_False":
            bool(conv) and all(v["usado_para_regular"] is False for v in conv),
        "usado_para_regular_valores": sorted({str(v["usado_para_regular"])
                                              for v in conv}),
        "D_vertical_min": min((v["D_vertical"] for v in conv
                               if v["D_vertical"] is not None), default=None),
        "D_vertical_max": max((v["D_vertical"] for v in conv
                               if v["D_vertical"] is not None), default=None),
        "n_eff_vertical_sobre_W_ultimo":
            conv[-1]["sobre_W"]["n_eff_vertical"] if conv else None,
        "n_eff_vertical_sobre_W_coco_ultimo":
            conv[-1]["sobre_W_coco"]["n_eff_vertical"] if conv else None,
        "sesgos_declarados": (traj[-1]["panel"]["coco"]
                              .get("presente_vertical", {}).get("sesgos")),
        "filas": vert,
    }

    # ── las W: exacto, ε y el paso ─────────────────────────────────────
    st = json.load(open(ESTADO / "corpus_state.json", encoding="utf-8"))
    ws, fallidas = S.w_por_sha(ESTADO / "corpus_state.json")
    sha_final = sha256_W(np.array(st["W"], dtype=float))
    shas_calibrados = {c["w_sha"] for c in cals if c.get("w_sha")}
    if seg_path.exists():
        shas_calibrados |= set(json.load(open(seg_path, encoding="utf-8"))
                               .get("calibraciones", {}))
    exactos = []
    for h in st.get("w_version_history", []):
        sha = h["sha256"]
        W = ws.get(sha)
        fila = {"w_sha": sha, "corpus_size": h["corpus_size"],
                "causal_event": h.get("causal_event"),
                "es_calibrada": sha in shas_calibrados,
                "es_la_final_del_estado": sha == sha_final,
                "sha_verifica": sha in ws}
        if W is None:
            fila["no_recomputable"] = True
            exactos.append(fila)
            continue
        N = int(W.shape[0])
        fila["N"] = N
        if N > 21:
            fila["sin_enumeracion"] = "N > 21"
            exactos.append(fila)
            continue
        caro = _enumeracion(sha, W)
        cod, art, hueco, paso = (caro["cod"], caro["art"],
                                 caro["hueco"], caro["paso"])
        F = PC.forma_cerrada(N, "codigo")
        eps = CKMlandscapeConfig.epsilon_empate_de(W)
        fila.update({
            "paridad_N": "par" if N % 2 == 0 else "impar",
            "F(N)": F,
            "n_eff0_exacto_paso_del_codigo": cod["n_eff_exacto"],
            "n_eff0_exacto_aritmetica_exacta": art["n_eff_exacto"],
            "m_exacto_paso_del_codigo": ME.margen(cod["n_eff_exacto"], F),
            "m_exacto_aritmetica_exacta": ME.margen(art["n_eff_exacto"], F),
            "separa_exacto": bool(cod["n_eff_exacto"] > F),
            # el muestreo de la calibración, recalculado acá sobre la misma W:
            # el vector de cuencas de las 200 muestras con seed 0, que es de
            # dónde sale el `n_eff` de λ=0 de la curva. Se mide porque tres de
            # las cuatro W de este vivo dieron la curva muestreada idéntica.
            "muestreo_200_seed0": _muestreo_200(W),
            "n_orbitas_con_masa": cod["n_orbitas_con_masa"],
            "periodo_max": cod["periodo_max"],
            "n_orbitas_autoconjugadas": cod["n_orbitas_autoconjugadas"],
            "masa_autoconjugada_alpha": cod["masa_autoconjugada"],
            "alpha_menor_o_igual_2_tercios":
                bool(cod["masa_autoconjugada"] <= 2.0 / 3.0),
            "verificacion_contra_relax_orbit": caro["relax"],
            "epsilon_empate_de": eps,
            "hueco": hueco,
            # el hueco: desde el error del float hasta el |h| exacto no nulo
            # más chico. ε cabe si acota el error y no se come un |h| real.
            "epsilon_cabe_en_el_hueco": bool(
                hueco["max_abs_h_float_menos_h_exacto"] <= eps
                < hueco["min_abs_h_exacto_no_nulo"])
            if hueco.get("min_abs_h_exacto_no_nulo") else None,
            "paso_con_epsilon": paso,
        })
        exactos.append(fila)
    out["n_eff_exacto_y_epsilon_por_W"] = exactos
    out["W_no_recomputables"] = fallidas
    out["epsilon_resumen"] = {
        "W_medidas": sum(1 for e in exactos if "epsilon_empate_de" in e),
        "W_calibradas_medidas": sum(1 for e in exactos
                                    if e.get("es_calibrada")
                                    and "epsilon_empate_de" in e),
        "paso_coincide_con_el_exacto_en_todas": all(
            e["paso_con_epsilon"]["coincide_con_epsilon"]
            for e in exactos if "paso_con_epsilon" in e),
        "estados_distintos_sin_epsilon": {
            e["w_sha"][:8]:
                e["paso_con_epsilon"]
                ["estados_con_sucesor_distinto_del_exacto_sin_epsilon"]
            for e in exactos if "paso_con_epsilon" in e},
    }

    # ── COCO: el Threshold de cada evaluación ──────────────────────────
    ev = []
    for i, d in enumerate(traj):
        co = d["panel"]["coco"]
        th = co.get("thresholds") or {}
        org = th.get("origen") or {}
        ev.append({
            "evaluacion": i,
            "n_evaluations_received": co.get("n_evaluations_received"),
            "generation": co.get("generation"),
            "w_version_id_coco": co.get("w_version_id"),
            "w_version_id_monitor": co.get("w_version_id_monitor"),
            "w_matches": co.get("w_matches"),
            "D_CKM_THRESHOLD": th.get("D_CKM_THRESHOLD"),
            "FRAC_REC_MIN": th.get("FRAC_REC_MIN"),
            "source": th.get("source"), "calibrated": th.get("calibrated"),
            "causa": th.get("causa"),
            "provenance_d_ckm": (org.get("d_ckm_threshold") or {})
            .get("provenance"),
            "source_d_ckm": (org.get("d_ckm_threshold") or {}).get("source"),
            "provenance_frac_rec": (org.get("frac_rec_min") or {})
            .get("provenance"),
            "w_sha_del_registro": th.get("w_sha_del_registro"),
            "w_sha_match": th.get("w_sha_match"),
            "el_w_sha_del_registro_es_el_de_la_W_juzgada":
                th.get("w_sha_del_registro") == co.get("w_version_id"),
            "triggers": co.get("triggers"),
            "D_ckm": d["panel"].get("D_ckm"),
            "N_eff": d["panel"].get("N_eff"),
        })
    out["evaluaciones_de_coco"] = ev

    # ── la torsión ─────────────────────────────────────────────────────
    tor, ausentes = [], {k: 0 for k in CLAVES_TORSION}
    for i, d in enumerate(traj):
        p = d["panel"]
        fila = {"evaluacion": i, "device_id": d.get("device_id"),
                "N": p.get("condicion_W", {}).get("N")}
        fila["paridad_N"] = (None if fila["N"] is None else
                             ("par" if fila["N"] % 2 == 0 else "impar"))
        for k in CLAVES_TORSION:
            if k in p:
                fila[k] = p[k]
            else:
                fila[k] = None
                ausentes[k] += 1
        fila["pares_torsion"] = p.get("pares_torsion")
        tor.append(fila)
    out["torsion"] = {
        "claves_ausentes": ausentes,
        "con_periodo_2": sum(1 for f in tor if f["periodo_orbita"] == 2),
        "con_torsion_mayor_que_0": sum(1 for f in tor
                                       if (f["n_torsion"] or 0) > 0),
        "suma_n_aceptados": sum(f["n_aceptados"] or 0 for f in tor),
        "suma_n_expulsados": sum(f["n_expulsados"] or 0 for f in tor),
        "suma_n_torsion": sum(f["n_torsion"] or 0 for f in tor),
        "suma_Delta_r": sum(f["Delta_r_sum"] or 0 for f in tor),
        "suma_Delta_r_torsion": sum(f["Delta_r_torsion_sum"] or 0
                                    for f in tor),
        "filas": tor,
    }

    # ── el rebuild (texto 24, 4: lo que se puede medir y lo que no) ────
    dec = [json.loads(x) for x in
           open(ESTADO / "rebuild_decisions.jsonl", encoding="utf-8")]
    ocurrio = [d for d in dec if d.get("ocurrio") is True]
    out["rebuild"] = {
        "lineas": len(dec),
        "rebuilds_que_ocurrieron": len(ocurrio),
        "causas": sorted({str(d.get("causa")) for d in dec}),
        "causas_de_los_que_ocurrieron": sorted({str(d.get("causa"))
                                                for d in ocurrio}),
        "motivos_de_no_rebuild": sorted({str(d.get("motivo_no_rebuild"))
                                         for d in dec
                                         if d.get("ocurrio") is not True}),
        "bootstrap": [d for d in dec
                      if "bootstrap" in json.dumps(d, ensure_ascii=False)],
        "cambio_de_W": [{"t": d.get("t"), "tick": d.get("tick"),
                         "causa": d.get("causa"),
                         "corpus_size": d.get("corpus_size"),
                         "w_sha_antes": (d.get("w_sha_antes") or "")[:8],
                         "w_sha_despues": (d.get("w_sha_despues") or "")[:8],
                         "w_cambio": d.get("w_cambio")}
                        for d in ocurrio],
        "w_version_history": [{"sha": h["sha256"][:8],
                               "corpus_size": h["corpus_size"],
                               "causal_event": h.get("causal_event")}
                              for h in st.get("w_version_history", [])],
        "extracciones_por_rebuild": {
            "medido": False,
            "por_que": ("los contadores _compute_calculos y _compute_reusos "
                        "son atributos de la instancia de CorpusService y "
                        "nadie los persiste: no estan en el panel, ni en el "
                        "log, ni en ningun archivo del state_dir. Vivian en "
                        "el proceso del server, que ya no esta."),
            "verificado_el": "2026-11-06",
            "donde_se_mide_hoy": "tests/test_no_repetir_la_extraccion.py",
            "vale_para": ("el estado del intento 6, que es de antes del "
                          "texto 27"),
            "desde_2026-11-07": ("cada linea de rebuild_decisions.jsonl lleva "
                                 "extraction_computed y extraction_reused "
                                 "(ckm_monitor._registrar_decision, texto 27 "
                                 "punto 3); en estos datos no estan"),
        },
    }

    # ── los defaults ───────────────────────────────────────────────────
    out["defaults"] = {
        "evaluaciones_de_coco_con_source_default":
            sum(1 for e in ev if e["source"] == "default"),
        "evaluaciones_de_coco_con_provenance_DECLARED":
            sum(1 for e in ev if e["provenance_d_ckm"] == "DECLARED"),
        "calibraciones_no_calibradas":
            sum(1 for c in cals if c["estado"] != "calibrado"),
        "entradas_del_segmento_no_calibradas":
            sum(1 for f in seg.get("por_w_sha", [])
                if f["estado"] != "calibrado"),
        "donde": sorted({e["source_d_ckm"] for e in ev if e["source_d_ckm"]}),
        "valores": sorted({(e["D_CKM_THRESHOLD"], e["FRAC_REC_MIN"])
                           for e in ev}),
        "umbrales_del_caso": log["declarado"].get("umbrales"),
        "umbrales_calibrados": log["declarado"].get("umbrales_calibrados"),
    }

    # ── los devices y los tiempos ──────────────────────────────────────
    ticks = [json.loads(x) for x in
             open(ESTADO / "channel_ticks.jsonl", encoding="utf-8")]
    dlog = [json.loads(x) for x in
            open(ESTADO / "device_log.jsonl", encoding="utf-8")]
    ddec = [json.loads(x) for x in
            open(ESTADO / "device_decisions.jsonl", encoding="utf-8")]
    ultimo_tick: dict = {}
    for t in ticks:
        did = t.get("device_id") or t.get("device")
        if did:
            ultimo_tick[did] = t.get("t")
    out["devices"] = {
        "del_log_del_driver": log.get("por_device"),
        "t_del_ultimo_tick": ultimo_tick,
        "ticks_del_canal": len(ticks),
        "lineas_device_log": len(dlog),
        "lineas_device_decisions": len(ddec),
    }

    # los intervalos entre evaluaciones de Monitor: NO son la duración
    tiempos: dict = {
        "advertencia": ("la duracion de cada evaluacion de Monitor y de COCO "
                        "no la registra el instrumento: el panel trae "
                        "duration_s solo de la calibracion. Lo que sigue es "
                        "el INTERVALO entre evaluaciones, que incluye la "
                        "espera."),
        "tick_del_canal_s": 1.0,
        "poll_interval_declarado_por_el_caso_s":
            log["declarado"].get("poll_interval_s"),
        "duration_declarada_s": log["declarado"].get("duration_s"),
        "segundos_reales": log.get("segundos_reales"),
    }
    utcs = [d["panel"]["coco"].get("last_evaluation_utc") for d in traj]
    ts = []
    for u in utcs:
        try:
            ts.append(datetime.fromisoformat(u).timestamp())
        except Exception:                                        # noqa: BLE001
            pass
    gaps = [b - a for a, b in zip(ts, ts[1:])]
    tiempos["intervalo_entre_evaluaciones_de_monitor_s"] = {
        "n": len(gaps),
        "min": min(gaps) if gaps else None,
        "max": max(gaps) if gaps else None,
        "media": (sum(gaps) / len(gaps)) if gaps else None,
    }
    durs_cal = [f["duration_s"] for f in seg.get("por_w_sha", [])
                if isinstance(f.get("duration_s"), (int, float))]
    tiempos["duracion_de_cada_calibracion_s"] = {
        "n": len(durs_cal), "valores": durs_cal,
        "min": min(durs_cal) if durs_cal else None,
        "max": max(durs_cal) if durs_cal else None,
        "todas_debajo_del_tick": all(d < 1.0 for d in durs_cal)
        if durs_cal else None,
        "blocking": sorted({str(c.get("blocking")) for c in cals}),
    }
    # **`device_log.duration_s` no es una medición**: está en el `run_start` y
    # es el presupuesto declarado (`DURATION = 1200`). Lo transcurrido de
    # verdad está en el `run_end`, dentro de `costo.ritmo_observado`
    # (`segundos`, `segundos_por_vuelta`). Y la vuelta tiene además su huella
    # en **ticks** (`tick_action − tick_observation` de
    # `device_decisions.jsonl`), que es la medida contra el tick del canal
    # (1 s) que el texto 26 pide.
    por_dev: dict = {}
    for r in dlog:
        d = por_dev.setdefault(r.get("device_id"), {
            "poll_interval_s": r.get("poll_interval_s"),
            "model": r.get("model"), "provider": r.get("provider"),
            "events": {}, "_fin": None})
        d["events"][str(r.get("event"))] = d["events"].get(
            str(r.get("event")), 0) + 1
        if r.get("event") == "run_start":
            d["duration_s_declarada_en_run_start"] = r.get("duration_s")
        if r.get("event") == "run_end":
            d["_fin"] = r
    for did, d in por_dev.items():
        fin = d.pop("_fin") or {}
        costo = fin.get("costo") or {}
        d["ritmo_observado"] = costo.get("ritmo_observado")
        d["ritmo_declarado"] = costo.get("ritmo_declarado")
        d["left_by_own_decision"] = fin.get("left_by_own_decision")
        d["cut_by_end_of_case"] = fin.get("cut_by_end_of_case")
        filas = [x for x in ddec if x.get("device_id") == did]
        ticks_vuelta = [x["tick_action"] - x["tick_observation"]
                        for x in filas
                        if isinstance(x.get("tick_action"), (int, float))
                        and isinstance(x.get("tick_observation"),
                                       (int, float))]
        paso = [b - a for a, b in zip(
            [x.get("tick_anterior") for x in filas],
            [x.get("tick") for x in filas])
            if isinstance(a, (int, float)) and isinstance(b, (int, float))]
        d["vueltas"] = len(filas)
        d["vuelta_en_ticks_observacion_a_accion"] = {
            "n": len(ticks_vuelta),
            "min": min(ticks_vuelta) if ticks_vuelta else None,
            "max": max(ticks_vuelta) if ticks_vuelta else None,
            "media": (sum(ticks_vuelta) / len(ticks_vuelta))
            if ticks_vuelta else None,
        }
        d["paso_entre_vueltas_en_ticks"] = {
            "n": len(paso),
            "min": min(paso) if paso else None,
            "max": max(paso) if paso else None,
            "media": (sum(paso) / len(paso)) if paso else None,
            "poll_interval_s": d["poll_interval_s"],
        }
    tiempos["por_device"] = por_dev
    tiempos["lo_que_no_se_registra"] = {
        "duracion_de_cada_evaluacion_de_monitor_s": False,
        "duracion_de_cada_evaluacion_de_coco_s": False,
        "duracion_de_cada_vuelta_de_device_s": False,
        "lo_que_si": ["duration_s de cada calibracion",
                      "duration_s de la corrida entera de cada device "
                      "(evento run_end)",
                      "los ticks del canal, que dan la vuelta en ticks"],
        "verificado_el": "2026-11-06",
        "vale_para": ("el estado del intento 6, que es de antes del texto 27"),
        "desde_2026-11-07": ("la linea de trayectoria lleva "
                             "evaluation_seconds y coco_seconds "
                             "(monitor_service._persist, texto 27 punto 2); "
                             "en estos datos no estan"),
    }
    out["tiempos"] = tiempos

    # ── la plomería, como plomería ─────────────────────────────────────
    errores = []
    for r in ddec:
        if r.get("errores_llm"):
            errores.append({"device_id": r.get("device_id"),
                            "vuelta": r.get("vuelta"), "tick": r.get("tick"),
                            "errores_llm": r.get("errores_llm"),
                            "decision": r.get("decision"),
                            "ilegibles": r.get("ilegibles")})
    # Los 429 y los timeouts se leen de **los campos que los cuentan**, no
    # buscando el texto en el JSON entero: el 6 nov 2026 ese grep daba 2
    # "menciones de 429" que eran pedazos de dos timestamps
    # (`…51.442944…` y `…08.909429…`), con `errores_rate_limit = 0` en los
    # cuatro devices. Un contador de texto crudo fabrica el hallazgo.
    costos = [e.get("costo", e) for e in (log.get("por_device") or [])]
    err_texto = []
    for c in costos:
        for e in (c.get("errores") or []):
            err_texto.append({"device_id": c.get("device_id"), "error": e})
    out["plomeria"] = {
        "errores_fatales_del_driver": log.get("errores_fatales"),
        "decisiones_con_errores_llm": len(errores),
        "filas": errores[:50],
        "ilegibles_total": sum(int(r.get("ilegibles") or 0) for r in ddec),
        "llamadas_llm_total": sum(int(r.get("llamadas_llm") or 0)
                                  for r in ddec),
        "decisiones_UNKNOWN": sum(1 for r in ddec
                                  if r.get("decision") == "UNKNOWN"),
        "decisiones_LEAVE": [{"device_id": r.get("device_id"),
                              "vuelta": r.get("vuelta"), "tick": r.get("tick")}
                             for r in ddec if r.get("decision") == "LEAVE"],
        "errores_429_por_device": {c.get("device_id"):
                                   c.get("errores_rate_limit")
                                   for c in costos},
        "errores_429_total": sum(int(c.get("errores_rate_limit") or 0)
                                 for c in costos),
        "errores_llm_por_device": {c.get("device_id"): c.get("errores_llm")
                                   for c in costos},
        "write_failures_por_device": {c.get("device_id"):
                                      c.get("write_failures")
                                      for c in costos},
        "ilegibles_por_device": {c.get("device_id"): c.get("ilegibles")
                                 for c in costos},
        "ilegibles_por_causa": {c.get("device_id"):
                                c.get("ilegibles_por_causa")
                                for c in costos
                                if c.get("ilegibles_por_causa")},
        "errores_de_texto": err_texto,
        "timeouts_en_los_errores": sum(
            1 for e in err_texto
            if "timeout" in json.dumps(e).lower()
            or "timed out" in json.dumps(e).lower()),
        "fuente": ("device_decisions.jsonl del estado preservado y el bloque "
                   "por_device.costo del log del driver"),
    }

    tmp = SALIDA.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str),
                   encoding="utf-8")
    os.replace(tmp, SALIDA)

    print(f"-> {SALIDA}")
    print(f"evaluaciones de Monitor: {len(traj)} · de COCO: "
          f"{ms_final['coco'].get('n_evaluations_received')} · triggers: "
          f"{ms_final['coco'].get('triggers')}")
    print(f"calibraciones usadas por un COCO: {len(cals)} · en el segmento: "
          f"{seg.get('cuantas_entradas')}")
    ctx_ok = (seg["leido_por_monitor_como_contexto"]
              ["usado_para_regular_siempre_False"])
    print(f"contexto_calibrate usado_para_regular siempre False: {ctx_ok}")
    print(f"presente vertical usado_para_regular siempre False: "
          f"{out['presente_vertical']['usado_para_regular_siempre_False']}")
    er = out["epsilon_resumen"]
    print(f"W medidas: {er['W_medidas']} (calibradas: "
          f"{er['W_calibradas_medidas']}) · el paso con epsilon coincide con "
          f"el exacto en todas: {er['paso_coincide_con_el_exacto_en_todas']}")
    for e in out["n_eff_exacto_y_epsilon_por_W"]:
        if "epsilon_empate_de" not in e:
            continue
        print(f"  {e['w_sha'][:8]} N={e['N']} corpus={e['corpus_size']} "
              f"N_eff0_exacto={e['n_eff0_exacto_paso_del_codigo']:.6f} "
              f"F={e['F(N)']:.6f} m={e['m_exacto_paso_del_codigo']:+.6f} "
              f"separa={e['separa_exacto']} eps={e['epsilon_empate_de']:.3e} "
              f"cabe={e['epsilon_cabe_en_el_hueco']}")


if __name__ == "__main__":
    main()
