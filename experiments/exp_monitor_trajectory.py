"""
exp_monitor_trajectory.py — Trayectoria cohesiva → FabricationService

**ALTO: ESTE ARCHIVO CORRE AL IMPORTARSE, Y BORRA** (texto 28, bloque D, 9 nov
2026).

**No tiene `if __name__ == "__main__"`.** Todo el experimento está a nivel de
módulo: `import exp_monitor_trajectory` ejecuta las dos trayectorias completas
(80 pasos × 2 W), y antes de cada una hace
`shutil.rmtree(f"storage/{W_label}", ignore_errors=True)`. **Es un borrado, con
ruta relativa al directorio desde el que se invoca.** Importarlo desde el lugar
equivocado borra el `storage/` del lugar equivocado, sin avisar
(`ignore_errors=True`).

**Esto se declara acá porque es acá donde se observa** (CONVENTIONS). Se conoce
desde que `orbit_analytics.py` lo nombró —`5fdd6e2`, 8 sep 2026, que dice ser
"la corrección de los dos problemas hallados en `exp_monitor_trajectory.py`"—,
y **esta declaración se escribió el 9 nov 2026**: la anomalía estaba dicha en
*otro* archivo y no en el que la tiene.

**Y hoy no corre de ningún directorio.** Dos razones, las dos medidas:

1. `open("W_ckm_corpus_v2.json")` es **relativo y sin alternativas**, y ese
   archivo no está ni acá ni en la raíz: está en `services/W_ckm_corpus_v2.json`
   (y una copia en `process/experiments/`). `git log --all --diff-filter=AD`
   dice que **nunca** estuvo en otro lado: entró el 8 jul 2026 directo a
   `services/` y a `process/`.
2. `from fabrication_service_dev import FabricationService` es un import **sin
   paquete**: pide `experiments/` en `sys.path`. Desde `services/`, donde está
   el JSON, falla el import; desde `experiments/`, falla el JSON.

**No se arregla acá** (texto 28: se corrige el docstring, no el código) y **no
se mueve**. Queda dicho.

**De cuándo es, de `git log`:** alta el **28 may 2026** en `6d563fd` (*"feat:
add /services/ and /experiments/figures/ structure"*), último toque el **5 jun
2026** en `28ec9de`. Dos commits en total. **Nadie lo importa** (grep en todo el
árbol: cero), y es **el único que importa a `fabrication_service_dev`**.

**La relajación de acá es la de antes de ε:** `np.where(h>0, 1., np.where(h<0,
-1., sigma))`, el empate comparado contra 0 exacto. Es la regla que P19 A cambió
el 6 nov 2026 en `services/landscape_engine`. Acá queda como está: es traza de
mayo.

[SNIPPET]  = código directo del snippet de sesión "Take your time" — 7 marcas
[INFERRED] = reconstruido desde REG + estructura — 2 marcas

Diferencia vs original: sigma inicia parcialmente activo (rho=0.5)
para que fi sea no-trivial desde t=0. En el original sigma era parcial
por construcción del loop — reconstruido aquí explícitamente.
"""

import json, shutil
import numpy as np
from fabrication_service_dev import FabricationService

# Parámetros                                          [SNIPPET]
SEED = 42; T_STEPS = 80; N_RUNS = 100; ETA_FACTOR = 1.0; AMP = 15
np.random.seed(SEED)

with open("W_ckm_corpus_v2.json") as f:
    data = json.load(f)
nodes = data["nodes"]; N = len(nodes)
W_base = np.array(data["W"])
mean_W = W_base[W_base > 0].mean(); ETA = ETA_FACTOR * mean_W

W_mixta = W_base.copy()                              # [SNIPPET]
for i, j in [(13,22),(15,16),(18,20)]:
    W_mixta[i,j] = -W_base[i,j]*AMP; W_mixta[j,i] = -W_base[i,j]*AMP

def relax(sigma, W, max_iter=100):                   # [SNIPPET]
    for _ in range(max_iter):
        h = W @ sigma
        s2 = np.where(h>0, 1., np.where(h<0, -1., sigma))
        if np.allclose(s2, sigma): break
        sigma = s2
    return sigma

ii_all, jj_all = np.triu_indices(N, k=1)            # [SNIPPET]
w_probs = W_base[ii_all,jj_all] / W_base[ii_all,jj_all].sum()

for W_label, W_start in [("W_base", W_base), ("W_mixta", W_mixta)]:

    shutil.rmtree(f"storage/{W_label}", ignore_errors=True)
    svc = FabricationService(                        # [SNIPPET]
        W_label, W_start, nodes,
        storage_dir=f"storage/{W_label}", n_runs=N_RUNS
    )
    Delta = np.zeros((N,N))
    np.random.seed(SEED)

    # sigma inicial: parcial (rho=0.5) para fi no-trivial  [INFERRED]
    n_act = int(N * 0.5)
    sigma = np.full(N, -1.)
    sigma[np.random.choice(N, n_act, replace=False)] = 1.
    sigma = relax(sigma, W_start)

    print(f"\n── {W_label} ──")
    print(f"{'t':>3} | {'quad':<20} | {'c_S':>7} | {'D_ckm':>6} | {'fi':>5} | {'R':>5} | críticos")
    print("-"*85)

    for t in range(T_STEPS):
        k = np.random.choice(len(ii_all), p=w_probs)
        i, j = ii_all[k], jj_all[k]
        Delta[i,j] += ETA; Delta[j,i] += ETA

        sigma = relax(sigma, W_start)               # trayectoria cohesiva
        panel = svc.snapshot(sigma, Delta, t)

        if t % 10 == 0 or t < 3:
            c = ", ".join(panel["criticos"][:2]) if panel["criticos"] else "—"
            print(f"{t:>3} | {panel['quadrant']:<20} | "
                  f"{panel['c_S']:>7.5f} | {panel['D_ckm']:>6.3f} | "
                  f"{panel['fabrication_index']:>5.3f} | {panel['recovery']:>5.3f} | {c}")

    sig = svc.stop_signal(window=10)                # [SNIPPET]
    print(f"\nstop_signal: {sig['direction']} | fi_trend={sig['fi_trend']} | D_trend={sig['D_trend']}")
