"""Mide si Monitor y COCO sostienen la MISMA W construida, con el instrumento del panel."""
import json, glob
total = aciertos = 0
for d in sorted(glob.glob("/workspaces/ckm/process/serie2_caso0_2026111*")):
    ls = [json.loads(l) for l in open(f"{d}/monitor_trajectory.jsonl") if l.strip()]
    reb = [json.loads(l) for l in open(f"{d}/rebuild_decisions.jsonl") if l.strip()]
    ocu = {r["t"] for r in reb if r.get("ocurrio")}
    con = ok = 0; malas = []
    for L in ls:
        c = (L.get("panel") or {}).get("coco") or {}
        if not isinstance(c, dict) or c.get("w_matches") is None:
            continue
        con += 1
        if c["w_matches"]:
            ok += 1
        else:
            malas.append((L.get("t"), c.get("w_version_id"), c.get("w_version_id_monitor"),
                          L.get("t") in ocu))
    en_reb = sum(1 for L in ls if L.get("t") in ocu
                 and ((L.get("panel") or {}).get("coco") or {}).get("w_matches") is True)
    print(f"=== {d.split('/')[-1]}")
    print(f"    w_matches: {ok}/{con} True   |   en evaluaciones de rebuild: {en_reb}/{len(ocu)}")
    for t, a, b, r in malas:
        print(f"      t={t} coco_W={str(a)[:8]} monitor_W={str(b)[:8]} rebuild={r}")
    total += con; aciertos += ok
print(f"\nTOTAL: {aciertos}/{total} evaluaciones con w_matches=True")
