"""
curva_exacta_calibrate_16W.py — la curva de calibrate, exacta, para las 16 W

Texto para Code 23, punto 3 (Opus 5.5, 4 nov 2026). **Mide y registra**, no elige
ningún umbral ni referencia, y no toca `services/` ni `iap_chatroom/`.

## Qué mide

`calibrate` recorre la grilla `GRILLA_LAMBDA_DEFAULT = (0; 0,25; 0,5; 0,75; 1)`
interpolando entre la W y su extremo de colapso, y **muestrea** N_eff en cada λ.
Acá la misma curva se calcula **exacta**, por enumeración de los 2^N estados
bajo la medida de `sample_s0`, con el paso del código:

- `W_lambda = interpolar(W, extremo_colapso(W), λ)` — las dos funciones de
  `services/calibrate.py`, no una copia;
- `n_eff` exacto de cada `W_lambda`, con `margen_exacto_14W.n_eff_exacto`;
- `kappa(λ)` — la masa autoconjugada de `W_lambda`, y `piso(κ) = 1/(κ² +
  (1−κ)²/2)`, la cota exacta del teorema del texto 20, punto 2;
- `d_exacto(λ) = 1 − ln N_eff(W_λ) / ln N_eff(W)` — la misma forma que `d_ckm`,
  con `N_eff(W)` = el λ=0 de **esta** curva, que es como `calibrate` usa A0.

Y al lado, **la curva que registró `calibrate`** donde exista, con su `n_runs` y
su `seed`, para que las dos se vean juntas sin mezclarse.

## Las 16 W

- las **14** de las curvas de los intentos 2, 3 y 4:
  `margen_exacto_14W.w_de_las_curvas()`, que las reconstruye desde los prefijos
  del corpus y las **verifica contra su sha**;
- las **2** del intento 5 (`66ea8d05`, del origen, y `6c16bb08`, la final):
  `simpson_en_las_curvas.w_por_sha` sobre el `corpus_state.json` del
  `state_dir`, igual que hace `registro_intento5.py`. Una W cuyo sha no
  verifica no se usa: queda declarada.

## Qué se marca, sin interpretarlo

- en qué λ cae el **mínimo** de N_eff de la curva exacta —la curva no es
  monótona, ya estaba medido (`calibrate.py:318-325`)—;
- si en ese λ el N_eff queda **a menos de 0,01 de su piso**;
- y, para que se vea de dónde sale el margen, `d_exacto` en λ=1 (el extremo de
  colapso), que es el margen exacto del texto 20, punto 1.

## Control

La enumeración se **verifica contra `relax_orbit` real** en cada (W, λ): 500
estados estratificados por cantidad de nodos activos
(`margen_exacto_14W.verificar_contra_relax_orbit`), igual que en el texto 20.
Son 16 × 5 = 80 verificaciones de 500 estados.

## Condiciones

- Lo muestreado que se cita viene de los registros, con su `n_runs` y `seed`
  (200/0 en los intentos 2, 3 y 5; 1000/0 en el 4). Lo exacto no tiene ni uno
  ni otro: es la enumeración completa bajo la medida de `sample_s0`.
- El `commit`, la máquina y el tiempo de pared por W y por λ quedan en la
  salida (texto 23, punto 4), con `maquina_y_tiempos`.

Salida: `experiments/curva_exacta_calibrate_16W_resultado.json` (escritura
atómica) y una tabla por stdout.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from math import log
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "services"))
sys.path.insert(0, str(ROOT / "experiments"))

from calibrate import (GRILLA_LAMBDA_DEFAULT, extremo_colapso,   # noqa: E402
                       interpolar)
from w_version import sha256_W                                   # noqa: E402

import margen_exacto_14W as ME                                   # noqa: E402
import piso_del_colapso as PC                                    # noqa: E402
import simpson_en_las_curvas as S                                # noqa: E402
from maquina_y_tiempos import Reloj, maquina                     # noqa: E402

SALIDA = ROOT / "experiments/curva_exacta_calibrate_16W_resultado.json"
ESTADO_5 = ROOT / "experiments/_state_S2-C0"
CURVAS_141 = ROOT / "experiments/simpson_en_las_curvas_resultado.json"
REG_5 = ROOT / "experiments/registro_intento5_resultado.json"
REG_5_V2 = ROOT / "experiments/registro_intento5_resultado_v2.json"


def piso(kappa: float) -> float:
    """`1/(κ² + (1−κ)²/2)` — la cota exacta del texto 20, punto 2."""
    return 1.0 / (kappa ** 2 + (1.0 - kappa) ** 2 / 2.0)


def las_16_W() -> list:
    """Las 16 W, cada una con su sha verificado y de dónde salió."""
    out = []
    for f in ME.w_de_las_curvas():
        out.append({"intento": f["intento"], "w_sha": f["w_sha"],
                    "W": f["W"], "sha_verifica": f["sha_verifica"],
                    "fuente": "margen_exacto_14W.w_de_las_curvas",
                    "estado_de_calibrate": f.get("estado"),
                    "n_runs_registrado": f.get("n_runs_registrado"),
                    "seed_registrado": f.get("seed_registrado")})
    st = json.load(open(ESTADO_5 / "corpus_state.json", encoding="utf-8"))
    ws, _fallidas = S.w_por_sha(ESTADO_5 / "corpus_state.json")
    for h in st.get("w_version_history", []):
        sha = h["sha256"]
        W = ws.get(sha)
        out.append({"intento": "intento5", "w_sha": sha, "W": W,
                    "sha_verifica": sha in ws,
                    "fuente": "simpson_en_las_curvas.w_por_sha sobre el "
                              "state_dir del intento 5",
                    "corpus_size": h["corpus_size"],
                    "n_runs_registrado": 200, "seed_registrado": 0})
    return out


def curvas_registradas() -> dict:
    """
    Lo que registró `calibrate`, por sha: `{lambda: n_eff}` y las condiciones.

    Las 14 salen del resultado del 14.1 (`simpson_en_las_curvas_resultado.json`,
    que trae la curva punto por punto con `n_eff_registrado`); las del intento 5,
    de los resultados del texto 21 y del 22 v2 —la del origen y la que corrió y
    ningún COCO usó—.
    """
    out: dict = {}
    if CURVAS_141.exists():
        d = json.load(open(CURVAS_141, encoding="utf-8"))
        for c in d["curvas"]:
            out[c["w_sha"]] = {
                "n_runs": c["n_runs"], "seed": c["seed"],
                "estado": c.get("estado"), "causa": c.get("causa"),
                "por_lambda": {str(p["lambda"]): p["n_eff_registrado"]
                               for p in c["puntos"]},
                "fuente": CURVAS_141.name,
            }
    for p, clave in ((REG_5, "calibraciones"),
                     (REG_5_V2, "calibraciones_que_corrieron")):
        if not p.exists():
            continue
        d = json.load(open(p, encoding="utf-8"))
        filas = d.get(clave)
        filas = filas.get("filas") if isinstance(filas, dict) else filas
        for c in filas or []:
            curva = c.get("curva") or []
            if not curva or not c.get("w_sha"):
                continue
            out.setdefault(c["w_sha"], {
                "n_runs": c.get("n_runs"), "seed": c.get("seed"),
                "estado": c.get("estado") or c.get("state"),
                "causa": c.get("causa"),
                "por_lambda": {str(q["lambda"]): q["n_eff"] for q in curva},
                "fuente": p.name,
            })
    return out


def main() -> None:
    rel = Reloj()
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                            capture_output=True, text=True).stdout.strip()
    registradas = curvas_registradas()

    salida = {
        "que": "la curva de calibrate, exacta, para las 16 W de la serie 2 "
               "(texto 23, punto 3)",
        "commit": commit,
        "maquina": maquina(),
        "grilla_lambda": list(GRILLA_LAMBDA_DEFAULT),
        "medida": "sample_s0 (uniforme sobre nodos, banda 30-70%)",
        "paso": ("el del codigo (relax_orbit, h = W @ s en float64, "
                 "|h| <= epsilon_empate(W) conserva; hasta el 5 nov 2026 era "
                 "h == 0 conserva, comparado en float64)"),
        "piso": "1/(kappa^2 + (1-kappa)^2/2) — cota exacta del texto 20 p2",
        "W": [],
    }

    enc = (f"{'sha':<9}{'int':<9}{'lam':>5}{'N_eff exacto':>14}{'kappa':>10}"
           f"{'piso(k)':>9}{'d_exacto':>10}{'N_eff registrado':>18}")
    print(enc)
    print("-" * len(enc))

    for w in las_16_W():
        W = w["W"]
        fila = {k: v for k, v in w.items() if k != "W"}
        if W is None or not w["sha_verifica"]:
            fila["no_usada"] = "sha no verifica"
            salida["W"].append(fila)
            continue
        N = W.shape[0]
        reg = registradas.get(w["w_sha"])
        W_ext = extremo_colapso(W)
        puntos, n_eff_0 = [], None
        for lam in GRILLA_LAMBDA_DEFAULT:
            W_l = interpolar(W, W_ext, lam)
            with rel.tramo("enumerar", w_sha=w["w_sha"][:8], lam=lam, N=N):
                e = ME.n_eff_exacto(W_l, "codigo")
            with rel.tramo("control_relax_orbit", w_sha=w["w_sha"][:8],
                           lam=lam, N=N):
                ctrl = ME.verificar_contra_relax_orbit(W_l, "codigo")
            if lam == GRILLA_LAMBDA_DEFAULT[0]:
                n_eff_0 = e["n_eff_exacto"]
            k = e["masa_autoconjugada"]
            p = piso(k)
            puntos.append({
                "lambda": lam,
                "w_lambda_sha": sha256_W(W_l),
                "n_eff_exacto": e["n_eff_exacto"],
                "kappa": k, "piso_kappa": p,
                "n_eff_menos_piso": e["n_eff_exacto"] - p,
                "a_menos_de_0.01_del_piso": bool(e["n_eff_exacto"] - p < 0.01),
                "kappa_menor_o_igual_2_tercios": bool(k <= 2.0 / 3.0),
                "n_orbitas_con_masa": e["n_orbitas_con_masa"],
                "periodo_max": e["periodo_max"],
                "n_orbitas_autoconjugadas": e["n_orbitas_autoconjugadas"],
                "d_exacto": (None if (n_eff_0 or 0) <= 1.0 else
                             1.0 - log(e["n_eff_exacto"]) / log(n_eff_0)),
                "n_eff_registrado": ((reg or {}).get("por_lambda", {})
                                     .get(str(lam))),
                "control_contra_relax_orbit": ctrl,
            })
        minimo = min(puntos, key=lambda q: q["n_eff_exacto"])
        fila.update({
            "N": N, "paridad_N": "par" if N % 2 == 0 else "impar",
            "n_eff_exacto_en_lambda_0": n_eff_0,
            "F(N)": PC.forma_cerrada(N, "codigo"),
            "curva_exacta": puntos,
            "curva_registrada": reg,
            "lambda_del_minimo_de_n_eff": minimo["lambda"],
            "el_minimo_esta_a_menos_de_0.01_del_piso":
                minimo["a_menos_de_0.01_del_piso"],
            "n_eff_del_minimo": minimo["n_eff_exacto"],
            "d_exacto_en_lambda_1": puntos[-1]["d_exacto"],
            "colapso_es_el_minimo":
                minimo["lambda"] == GRILLA_LAMBDA_DEFAULT[-1],
            "todos_los_controles_coinciden":
                all(q["control_contra_relax_orbit"]["coincide"]
                    for q in puntos),
        })
        salida["W"].append(fila)
        for q in puntos:
            nr = q["n_eff_registrado"]
            print(f"{w['w_sha'][:8]:<9}{w['intento']:<9}{q['lambda']:>5.2f}"
                  f"{q['n_eff_exacto']:>14.6f}{q['kappa']:>10.6f}"
                  f"{q['piso_kappa']:>9.6f}"
                  f"{(q['d_exacto'] if q['d_exacto'] is not None else float('nan')):>+10.4f}"
                  f"{(nr if nr is not None else float('nan')):>18.6f}")
        print(f"{'':<9}{'':<9}  min en λ={minimo['lambda']} · a menos de 0,01 "
              f"del piso: {minimo['a_menos_de_0.01_del_piso']} · controles "
              f"{fila['todos_los_controles_coinciden']}")

    usables = [w for w in salida["W"] if "curva_exacta" in w]
    salida["resumen"] = {
        "cuantas_W": len(salida["W"]),
        "cuantas_usables": len(usables),
        "lambda_del_minimo_por_W": {w["w_sha"][:8]:
                                    w["lambda_del_minimo_de_n_eff"]
                                    for w in usables},
        "cuantas_con_el_colapso_como_minimo": sum(
            1 for w in usables if w["colapso_es_el_minimo"]),
        "cuantas_con_el_minimo_a_menos_de_0.01_del_piso": sum(
            1 for w in usables
            if w["el_minimo_esta_a_menos_de_0.01_del_piso"]),
        "todos_los_controles_coinciden": all(
            w["todos_los_controles_coinciden"] for w in usables),
        "enumeraciones": sum(len(w["curva_exacta"]) for w in usables),
    }
    salida["tiempos"] = rel.resumen()

    tmp = SALIDA.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(salida, indent=1, ensure_ascii=False),
                   encoding="utf-8")
    os.replace(tmp, SALIDA)
    r, t = salida["resumen"], salida["tiempos"]
    print(f"\n{r['cuantas_usables']}/{r['cuantas_W']} W · "
          f"{r['enumeraciones']} enumeraciones · controles "
          f"{r['todos_los_controles_coinciden']} · el colapso es el mínimo en "
          f"{r['cuantas_con_el_colapso_como_minimo']} · mínimo a menos de 0,01 "
          f"del piso en {r['cuantas_con_el_minimo_a_menos_de_0.01_del_piso']}")
    print(f"total del driver: {t['total_del_driver_s']:.1f} s")
    print(f"-> {SALIDA}")


if __name__ == "__main__":
    main()
