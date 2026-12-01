"""Mide donde divergen los dos D_ckm (Monitor y COCO) y cual es la fuente.

Observacion de delamor (18 nov 2026, dicha como creencia, no como definicion):
"divergen comprima o no comprima coco".

Lo que se lee de la traza, sin correr nada:
  - stop_applied separa las evaluaciones con compresion de las que no;
  - en las que NO comprimen, se cruza "los dos D_ckm difieren" con
    "los dos baselines (N_eff0) difieren".
Solo lee. Corre con: python -I process/defaults_dependencies_probe_20261118/measure_two_series_divergence.py
"""
import json, glob

for d in sorted(glob.glob("/workspaces/ckm/process/serie2_caso0_2026111*")):
    try:
        ls = [json.loads(l) for l in open(f"{d}/monitor_trajectory.jsonl") if l.strip()]
    except FileNotFoundError:
        continue
    stops = sin_stop = d_dist = n_dist = ambos = solo_d = tras_stop = solo_n = 0
    hubo_stop = False
    for L in ls:
        p = L.get("panel") or {}
        th = p.get("thermostat") or {}
        c = p.get("coco") or {}
        if not isinstance(th, dict) or th.get("D_ckm") is None:
            continue
        if th.get("stop_applied"):
            stops += 1
            hubo_stop = True
            continue
        sin_stop += 1
        if not isinstance(c, dict) or p.get("N_eff0") is None or c.get("N_eff0") is None:
            continue
        dd = p.get("D_ckm") != th.get("D_ckm")
        nn = p["N_eff0"] != c["N_eff0"]
        d_dist += dd
        n_dist += nn
        if dd and nn:
            ambos += 1
        if dd and not nn:
            solo_d += 1
            tras_stop += 1 if hubo_stop else 0
        if nn and not dd:
            solo_n += 1
    print(f"=== {d.split('/')[-1]}")
    print(f"    con compresion: {stops}  |  sin comprimir: {sin_stop}")
    print(f"    sin comprimir -> D_ckm distinto: {d_dist}  baseline distinto: {n_dist}  los dos: {ambos}")
    print(f"    D_ckm distinto con baseline IGUAL: {solo_d}  (despues de alguna compresion: {tras_stop})")
    print(f"    baseline distinto con D_ckm igual: {solo_n}")
