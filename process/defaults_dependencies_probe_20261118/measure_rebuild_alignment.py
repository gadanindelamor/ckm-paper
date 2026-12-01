"""Unidad 1b: medir en la traza si los dos baselines coinciden al abrir cada ciclo,
y si un rebuild 'ocurrido' cambia W."""
import json, glob

for d in sorted(glob.glob("/workspaces/ckm/process/serie2_caso0_2026111*")):
    nombre = d.split("/")[-1]
    try:
        ls = [json.loads(l) for l in open(f"{d}/monitor_trajectory.jsonl") if l.strip()]
        reb = [json.loads(l) for l in open(f"{d}/rebuild_decisions.jsonl") if l.strip()]
    except FileNotFoundError:
        continue
    ocu = [r for r in reb if r.get("ocurrio")]
    # cambios de w_sha en la traza
    shas, cambios = [], 0
    renaces = 0
    por_ciclo = {}
    for L in ls:
        p = L.get("panel") or {}
        c = p.get("coco") or {}
        if not isinstance(c, dict):
            continue
        sha = (p.get("condicion_W") or {}).get("w_sha")
        if sha and (not shas or sha != shas[-1]):
            shas.append(sha); cambios += 1
        if p.get("coco_renace"):
            renaces += 1
        gen = p.get("coco_generacion")
        m, co = p.get("N_eff0"), c.get("N_eff0")
        if gen is not None and m is not None and co is not None and gen not in por_ciclo:
            por_ciclo[gen] = (L.get("t"), sha[:8] if sha else None, m, co)
    iguales = sum(1 for v in por_ciclo.values() if abs(v[2]-v[3]) < 1e-9)
    print(f"\n=== {nombre}")
    print(f"  evaluaciones: {len(ls)}")
    print(f"  rebuilds con ocurrio=true: {len(ocu)}  (t: {[r.get('t') for r in ocu]})")
    print(f"  cambios de w_sha en la traza: {cambios-1}  |  renacimientos de COCO: {renaces}")
    print(f"  ciclos con los dos baselines: {len(por_ciclo)}  iguales: {iguales}  distintos: {len(por_ciclo)-iguales}")
    print("  gen |   t | w_sha    | Monitor N_eff0 | COCO N_eff0 | dif | dif %")
    for gen in sorted(por_ciclo):
        t, sha, m, co = por_ciclo[gen]
        print(f"  {gen:>4} | {t:>3} | {sha} | {m:>14} | {co:>11} | {m-co:+.4f} | {100*(m-co)/co:+.2f}%")
