"""Verifica que el engine es uno: una sola definicion, y las dos puertas dan el mismo numero.

Observacion de delamor (18 nov 2026): "lo que es igual es el engine. ese codigo es unico.
todos relajan orbitas, la funcion en landscape_engine". El PAPER v41.8 §4.2.3 lo dice:
"one engine, shared... none has a relaxation of its own".

Monitor entra al engine por count_attractors (= n_eff(basin_masses(...))) y COCO por
basin_counts (y devuelve n_eff(cuentas/n)). Son dos puertas: aca se verifica que dan el
mismo numero sobre la misma W, n_runs y seed.

Solo lee y calcula. Corre con: python -I process/defaults_dependencies_probe_20261118/measure_engine_is_single.py
"""
import subprocess, sys
import numpy as np

sys.path.insert(0, "/workspaces/ckm")
sys.path.insert(0, "/workspaces/ckm/services")
from services.landscape_engine import basin_masses, basin_counts, count_attractors, n_eff

print("--- definiciones en el camino vivo (services/, iap_chatroom/) ---")
for f in ("relax_orbit", "relax", "basin_masses", "basin_counts", "count_attractors",
          "n_eff", "sample_s0", "fases_de_orbita", "pares_por_orbita"):
    out = subprocess.run(
        ["grep", "-rn", f"^def {f}(", "--include=*.py",
         "/workspaces/ckm/services/", "/workspaces/ckm/iap_chatroom/"],
        capture_output=True, text=True).stdout.strip()
    n = len([l for l in out.split("\n") if l])
    print(f"  {f:<18} definiciones: {n}   {out.replace('/workspaces/ckm/','')}")

print("\n--- las dos puertas, mismo W / n_runs / seed ---")
rng = np.random.default_rng(7)
ok = tot = 0
for N in (12, 20, 32):
    A = rng.random((N, N))
    M = (rng.random((N, N)) < 0.35) * A
    M = np.triu(M, 1); M = M + M.T; M = M / M.max()
    for n in (50, 200):
        for s in (0, 1, 7):
            a = count_attractors(M, n_runs=n, seed=s)          # puerta de Monitor
            c, tn = basin_counts(M, n_runs=n, seed=s)
            b = n_eff(c.astype(float) / tn)                     # puerta de COCO
            tot += 1; ok += (a == b)
            print(f"  N={N:<3} n_runs={n:<4} seed={s}  Monitor={a:.10f}  COCO={b:.10f}  "
                  f"{'iguales' if a == b else 'DISTINTOS'}")
print(f"\niguales exactos: {ok}/{tot}")
