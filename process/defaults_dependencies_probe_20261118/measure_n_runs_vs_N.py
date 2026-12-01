"""Medicion para la unidad 1 de TASK_defaults_dependencies_v1: n_runs fijo vs N.

Solo mide. No toca nada del repo. Corre desde /workspaces/ckm.
"""
import sys, json, math, time
from math import comb
import numpy as np

sys.path.insert(0, "/workspaces/ckm")
sys.path.insert(0, "/workspaces/ckm/services")
from services.landscape_engine import (
    count_attractors, basin_masses, n_eff, collapse_floor, d_ckm,
)
from services.calibrate import extremo_colapso

N_RUNS = 200          # el default del lugar unico
SEEDS_OTRAS = list(range(1, 21))   # 20 semillas distintas
NS = [12, 16, 20, 24, 32, 40]


def soporte_banda(N: int) -> int:
    """|{sigma: n_act en la banda de sample_s0}| — los niveles que la banda alcanza."""
    k_lo = max(1, int(round(0.3 * N)))
    k_hi = max(1, int(round(0.7 * N)))
    return sum(comb(N, k) for k in range(k_lo, k_hi + 1))


def W_colapso(N: int) -> np.ndarray:
    base = np.ones((N, N)) - np.eye(N)
    return extremo_colapso(base)


def W_aleatoria(N: int, densidad=0.35, seed=7) -> np.ndarray:
    rng = np.random.default_rng(seed)
    A = rng.random((N, N))
    M = (rng.random((N, N)) < densidad).astype(float) * A
    M = np.triu(M, 1)
    M = M + M.T
    m = M.max()
    return M / m if m > 0 else M


filas = []
for N in NS:
    sop = soporte_banda(N)
    espacio = 2 ** N
    fila = {
        "N": N,
        "espacio_2^N": espacio,
        "soporte_banda": sop,
        "frac_banda_del_espacio": sop / espacio,
        "cobertura_n_runs_sobre_soporte": N_RUNS / sop,
        "masa_minima_visible_1_sobre_n": 1.0 / N_RUNS,
    }
    for nombre, W in (("colapso", W_colapso(N)), ("aleatoria", W_aleatoria(N))):
        t0 = time.time()
        v_seed0 = count_attractors(W, n_runs=N_RUNS, seed=0)
        vals = [count_attractors(W, n_runs=N_RUNS, seed=s) for s in SEEDS_OTRAS]
        # el repetido con la MISMA semilla, dos veces
        v_seed0_bis = count_attractors(W, n_runs=N_RUNS, seed=0)
        masas = basin_masses(W, n_runs=N_RUNS, seed=0)
        sesgo_plugin = (1.0 - float(np.square(masas).sum())) / N_RUNS
        fila[nombre] = {
            "N_eff_seed0": round(v_seed0, 4),
            "N_eff_seed0_repetido_igual": bool(v_seed0 == v_seed0_bis),
            "media_20_semillas": round(float(np.mean(vals)), 4),
            "sd_20_semillas": round(float(np.std(vals, ddof=1)), 4),
            "min": round(float(np.min(vals)), 4),
            "max": round(float(np.max(vals)), 4),
            "cv_pct": round(100 * float(np.std(vals, ddof=1)) / float(np.mean(vals)), 2),
            "n_orbitas_distintas_vistas_seed0": int(len(masas)),
            "sesgo_plugin_estimado_(1-Sum m2)/n": round(sesgo_plugin, 5),
            "segundos": round(time.time() - t0, 1),
        }
    fila["F(N)_colapso_forma_cerrada"] = round(collapse_floor(N), 6)
    filas.append(fila)
    print(json.dumps(fila, ensure_ascii=False))

out = "process/defaults_dependencies_probe_20261118/n_runs_vs_N_result.json"
with open(out, "w") as f:
    json.dump(filas, f, indent=2, ensure_ascii=False)
print("escrito:", out)
