"""Mide si el baseline de Monitor se fija con Delta_pares vacio, como pide el criterio.

Criterio (delamor, 18 nov 2026): el baseline de Monitor es la W construida con Delta_pares
vacio, y Delta_pares se vacia en el rebuild.

Como se lee en la traza, sin correr nada:
  - si el baseline nace en esa evaluacion, N_eff0 == N_eff (por construccion);
  - si en esa misma evaluacion Delta_r_sum > 0, el baseline quedo sobre W + Delta_pares.
Solo lee. Corre con: python -I process/defaults_dependencies_probe_20261118/measure_baseline_empty_delta.py
"""
import json, glob

tot = viol = 0
for d in sorted(glob.glob("/workspaces/ckm/process/serie2_caso0_2026111*")):
    try:
        ls = [json.loads(l) for l in open(f"{d}/monitor_trajectory.jsonl") if l.strip()]
    except FileNotFoundError:
        continue
    print("===", d.split("/")[-1])
    vistos = set()
    for L in ls:
        p = L.get("panel") or {}
        c = p.get("coco") or {}
        if not isinstance(c, dict):
            continue
        gen, n0, n = p.get("coco_generacion"), p.get("N_eff0"), p.get("N_eff")
        if gen is None or n0 is None or gen in vistos:
            continue
        vistos.add(gen)
        dr = p.get("Delta_r_sum")
        nace_aca = (n0 == n)
        mal = bool(nace_aca and dr and dr > 0)
        tot += 1
        viol += 1 if mal else 0
        estado = ("SOBRE W+Delta_pares" if mal
                  else "sobre W sola" if nace_aca else "no nacio aca")
        print(f"  gen={gen} t={L.get('t'):>3}  N_eff0={n0}  N_eff={n}  "
              f"nace_aca={nace_aca}  Delta_r_sum={dr}  -> {estado}")
print(f"\nTOTAL ciclos: {tot}  |  baseline con Delta_pares NO vacio: {viol}")
