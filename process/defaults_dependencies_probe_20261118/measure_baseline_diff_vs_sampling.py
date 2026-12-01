"""Aplica el reparo del PAPER v41.8 §4.3.1 a la diferencia entre los dos baselines.

El paper dice: "differences smaller than the seed spread of N_eff are not distinguished
from sampling". Entonces la diferencia medida entre los dos baselines hay que compararla
contra la dispersion de ESA DIFERENCIA, no contra la de N_eff.

Se mide sobre la W real de cada vivo (corpus_state.json), con un Delta del tamano de los
Delta_r_sum medidos en ese vivo:
    d(s) = n_eff(W + Delta, seed=s) - n_eff(W, seed=s),  s = 0..19
y se reporta sd(d) como porcentaje de n_eff(W).

Solo lee. Corre con: python -I process/defaults_dependencies_probe_20261118/measure_baseline_diff_vs_sampling.py
"""
import json, sys, glob
import numpy as np

sys.path.insert(0, "/workspaces/ckm")
sys.path.insert(0, "/workspaces/ckm/services")
from services.landscape_engine import count_attractors

N_RUNS = 200
SEEDS = range(20)

for d in sorted(glob.glob("/workspaces/ckm/process/serie2_caso0_2026111*")):
    try:
        st = json.load(open(f"{d}/corpus_state.json"))
    except FileNotFoundError:
        continue
    W = np.array(st["W"], dtype=float)
    N = W.shape[0]
    base = np.array([count_attractors(W, n_runs=N_RUNS, seed=s) for s in SEEDS])
    print(f"=== {d.split('/')[-1]}  N={N}  n_eff(W) medio={base.mean():.4f} (sd {base.std(ddof=1):.4f})")
    rng = np.random.default_rng(3)
    tri = np.triu_indices(N, 1)
    for dsum in (4, 12, 20, 30, 56, 90):
        sds = []
        for rep in range(3):
            D = np.zeros((N, N))
            k = rng.choice(len(tri[0]), size=min(dsum // 2, len(tri[0])), replace=False)
            for q in k:
                i, j = tri[0][q], tri[1][q]
                D[i, j] = D[j, i] = 1.0
            dif = np.array([count_attractors(W + D, n_runs=N_RUNS, seed=s) - base[si]
                            for si, s in enumerate(SEEDS)])
            sds.append(100 * dif.std(ddof=1) / base.mean())
        print(f"    Delta_r_sum={dsum:>3}: sd de la diferencia = "
              f"{min(sds):.2f}% a {max(sds):.2f}% de n_eff (3 colocaciones de Delta)")
