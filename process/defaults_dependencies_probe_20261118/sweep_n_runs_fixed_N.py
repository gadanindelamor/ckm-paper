import sys, json, numpy as np
sys.path.insert(0, "/workspaces/ckm"); sys.path.insert(0, "/workspaces/ckm/services")
from services.landscape_engine import count_attractors, basin_masses, collapse_floor
from services.calibrate import extremo_colapso

def W_aleatoria(N, densidad=0.35, seed=7):
    rng = np.random.default_rng(seed)
    A = rng.random((N, N)); M = (rng.random((N, N)) < densidad).astype(float) * A
    M = np.triu(M, 1); M = M + M.T; m = M.max()
    return M / m if m > 0 else M

filas = []
for N in (20, 32):
    for nombre, W in (("aleatoria", W_aleatoria(N)),
                      ("colapso", extremo_colapso(np.ones((N, N)) - np.eye(N)))):
        for n in (50, 100, 200, 400, 800, 1600):
            vals = [count_attractors(W, n_runs=n, seed=s) for s in range(20)]
            masas = basin_masses(W, n_runs=n, seed=0)
            filas.append({
                "N": N, "W": nombre, "n_runs": n,
                "media": round(float(np.mean(vals)), 4),
                "sd": round(float(np.std(vals, ddof=1)), 4),
                "cv_pct": round(100*float(np.std(vals, ddof=1))/float(np.mean(vals)), 2),
                "sd_x_sqrt_n": round(float(np.std(vals, ddof=1))*np.sqrt(n), 3),
                "masa_min_vista": round(float(masas.min()), 5),
                "n_orbitas_vistas": int(len(masas)),
                "F(N)": round(collapse_floor(N), 4) if nombre == "colapso" else None,
            })
            print(json.dumps(filas[-1]))
out="process/defaults_dependencies_probe_20261118/sweep_n_runs_result.json"
json.dump(filas, open(out,"w"), indent=2); print("escrito:", out)
