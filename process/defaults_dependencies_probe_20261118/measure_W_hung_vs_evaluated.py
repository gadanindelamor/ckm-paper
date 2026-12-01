"""Cuantas W se cuelgan en CorpusService y cuantas llega a evaluar Monitor.

Observacion de delamor (18 nov 2026): "se reemplaza, la W, como que se 'cuelga' primero en
CorpusServices". W se instala en CorpusService en el rebuild; Monitor y COCO se alinean a
ella en su evaluacion siguiente.

Se compara w_version_history (las W colgadas) contra los w_sha que aparecen en
monitor_trajectory.jsonl (las que Monitor midio).

Nota medida: el `t` de rebuild_decisions.jsonl y el de monitor_trajectory.jsonl son relojes
distintos (ingestas vs evaluaciones), asi que la ventana NO se mide restando los dos `t`.

Solo lee. Corre con: python -I process/defaults_dependencies_probe_20261118/measure_W_hung_vs_evaluated.py
"""
import json, glob

for d in sorted(glob.glob("/workspaces/ckm/process/serie2_caso0_2026111*")):
    try:
        st = json.load(open(f"{d}/corpus_state.json"))
        ls = [json.loads(l) for l in open(f"{d}/monitor_trajectory.jsonl") if l.strip()]
    except FileNotFoundError:
        continue
    h = st.get("w_version_history") or []
    shas = {(L.get("panel") or {}).get("condicion_W", {}).get("w_sha") for L in ls}
    shas.discard(None)
    nunca = [e["sha256"][:12] for e in h if e["sha256"] not in shas]
    print(f"=== {d.split('/')[-1]}")
    print(f"    W colgadas en CorpusService: {len(h)}  |  W que Monitor evaluo: {len(shas)}")
    print(f"    ultima colgada: {h[-1]['sha256'][:12]}  evaluada: {h[-1]['sha256'] in shas}")
    print(f"    colgadas que Monitor NUNCA evaluo: {len(nunca)}  {nunca}")
