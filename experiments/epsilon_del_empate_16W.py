"""
epsilon_del_empate_16W.py — el hueco donde cabe ε, medido sobre las 16 W

Texto para Code 25, punto 1 (b) (Opus 5.5, 5 nov 2026; P19 A, decidida por
delamor el 30 oct y con la forma decidida por Opus el 5 nov). **Mide y
registra. No elige ningún número mirando un resultado**, y no toca `services/`.

## Qué mide

La regla de empate escrita dice que `h_i = 0` conserva `σ_i`. **Hasta el 5 nov
2026 inclusive** el código la aplicaba sobre `h = W @ s` en float64 comparando
contra 0, y el float no da 0 donde el exacto sí. Desde el 6 nov la regla que
corre es la de `landscape_engine.REGLA_DE_EMPATE`, `|h_i| ≤ epsilon_empate(W)`,
aplicada en `relax_orbit` — que es lo que este script mide que cabe. **Se
nombran la constante y la función, no una línea:** acá decía
`services/landscape_engine.py:75-76`, y hoy esas dos líneas son prosa dentro
del docstring de `epsilon_empate` (texto 28).

Lo que el float rompía, medido: **entre el 5,1 % y el 21,5 % de los 2^N estados
de estas W** tomaba otro camino que el exacto (53.138 a 225.510 de 1.048.576,
`control_del_paso.estados_con_sucesor_distinto_del_exacto_sin_epsilon` de la
salida de este script). **Acá decía "entre el 13 % y el 22 %" hasta el 9 nov
2026, y era el rango de las tres primeras filas de la tabla del texto 20, no el
de las catorce:** once de las catorce W caen por debajo del 13,4 %.

Para que `|h_i| ≤ ε ⇒ conserva σ_i` sea la regla escrita y no otra, ε tiene que
caer en un hueco. Las dos puntas del hueco, para cada una de las 16 W de la
serie 2 (las 14 de las curvas de los intentos 2, 3 y 4, más las 2 del intento
5), enumerando los 2^N estados:

- **el piso del hueco** — `max |h_float − h_exacto|` sobre todos los estados y
  todos los nodos. `h_exacto` es un entero sobre `q` (las entradas de estas W
  son racionales de denominador común `q`, medido por
  `margen_exacto_14W.denominador_comun`), así que se calcula sin error en
  int64. `h_float` es el `W @ s` del código, **estado por estado**: el producto
  matriz–matriz por bloques suma en otro orden y no es el mismo número
  (`margen_exacto_14W.siguiente`, modo `"codigo"`).
- **el techo del hueco** — `min |h_exacto|` distinto de cero, que es
  `k_min / q` con `k_min` entero ≥ 1. Por debajo de ese valor, el único `h`
  exacto posible es 0.

ε cae en el hueco ⇔ `max |h_float − h_exacto| < ε < min |h_exacto| ≠ 0`. Con
ε ahí, el signo de `h_float` decide igual que el exacto en todo estado que no
es empate, y los empates exactos se conservan: el paso del código coincide con
el paso exacto en los 2^N estados. Eso es el control del punto 1 (d), y lo
corre `verificar_el_paso` acá mismo.

## ε no es un número elegido: es una cota declarada

`epsilon_declarado(W)` es la cota clásica del error de un producto escalar en
punto flotante, con N términos:

    ε(W) = 2 · N · u · max_i Σ_j |W_ij|        con u = 2^-53

`u` es el épsilon de máquina de float64 (`np.finfo(np.float64).eps / 2`), y el
factor `2·N·u` es `γ_N = N·u/(1 − N·u)` redondeado hacia arriba para los N de
este proyecto (N·u ≪ 1). La cota depende sólo de **N y de los pesos de W**, que
es lo que el texto 25 pide: "una función declarada de la W". No se mira ningún
resultado para fijarla, y el hueco medido dice si cabe o no, W por W.

Lo que la cota **no** cubre: una W cuyas entradas no tengan denominador común
(ahí no hay `h` exacto en int64 y este script no aplica), y una W donde el
hueco no exista (`ε ≥ min |h_exacto|`). Las dos se reportan como tales.

## Condiciones

- Las 16 W salen de `curva_exacta_calibrate_16W.las_16_W()`, que se **importa**:
  las 14 desde los prefijos del corpus con `margen_exacto_14W.w_de_las_curvas`
  y las 2 del intento 5 con `simpson_en_las_curvas.w_por_sha` sobre
  `experiments/_state_S2-C0`. Cada una se verifica contra su sha antes de
  usarla, y el `sha_verifica` va en la salida.
- **El state_dir del intento 5 no está preservado en `process/`** (medido el 6
  nov 2026: no hay copia de `_state_S2-C0` ahí). Las 2 W del intento 5 dependen
  de que ese directorio exista en la máquina que corre esto; si no está, se
  reportan como `no_disponible` y las otras 14 se miden igual.
- Nada acá muestrea: es enumeración completa de los 2^N estados. No hay
  semilla, no hay `n_runs`.
- El `commit`, la máquina y el tiempo de pared por W quedan en la salida.

Salida: `experiments/epsilon_del_empate_16W_resultado.json` (escritura atómica:
`.tmp` y después rename) y una tabla por stdout.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "services"))
sys.path.insert(0, str(ROOT / "experiments"))

import curva_exacta_calibrate_16W as CE                          # noqa: E402
import margen_exacto_14W as ME                                   # noqa: E402
from maquina_y_tiempos import Reloj, maquina                     # noqa: E402

SALIDA = ROOT / "experiments/epsilon_del_empate_16W_resultado.json"

U_FLOAT64 = float(np.finfo(np.float64).eps) / 2.0   # 2^-53


def epsilon_declarado(W: np.ndarray) -> float:
    """
    `2 · N · u · max_i Σ_j |W_ij|` — la cota del error de `h = W @ s` en float64.

    `u = 2^-53` es el épsilon de máquina de float64. Es la cota clásica del
    producto escalar de N términos (`γ_N = N·u/(1−N·u)`, redondeada hacia
    arriba con el factor 2 porque N·u ≪ 1 para todo N de este proyecto),
    multiplicada por la fila de mayor suma absoluta, que es la que acota
    |Σ_j W_ij σ_j| con σ ∈ {−1,+1}^N.

    Depende sólo de N y de los pesos. No se mira ningún resultado para fijarla.
    """
    Wf = np.asarray(W, dtype=np.float64)
    N = Wf.shape[0]
    fila_max = float(np.abs(Wf).sum(axis=1).max())
    return 2.0 * N * U_FLOAT64 * fila_max


def el_hueco(W: np.ndarray, bloque: int = 1 << 15) -> dict:
    """
    Las dos puntas del hueco de una W, enumerando los 2^N estados.

    Devuelve `min |h_exacto| ≠ 0` (como `k_min` entero sobre `q`, y como
    float), `max |h_float − h_exacto|`, cuántos pares (estado, nodo) son empate
    exacto, y cuántos estados tienen algún empate. El `h_float` es el `W @ s`
    del código, un estado por vez: el matriz–matriz por bloques suma en otro
    orden.
    """
    Wf = np.asarray(W, dtype=np.float64)
    N = Wf.shape[0]
    total = 1 << N
    q = ME.denominador_comun(Wf)
    if q is None:
        return {"q": None, "no_aplica": "W sin denominador común: no hay h "
                                        "exacto en int64"}
    Mq = np.round(Wf * q).astype(np.int64)

    k_min = None                 # min |h| exacto, en unidades de 1/q
    max_err = 0.0
    arg_err = None
    empates_estado_nodo = 0
    estados_con_empate = 0

    for ini in range(0, total, bloque):
        idx = np.arange(ini, min(ini + bloque, total), dtype=np.uint32)
        b = ME._bits(idx, N)
        sig = (2 * b.astype(np.int64) - 1)
        h = sig @ Mq.T                       # exacto, int64: sin error
        nz = np.abs(h[h != 0])
        if nz.size:
            m = int(nz.min())
            k_min = m if k_min is None else min(k_min, m)
        emp = (h == 0)
        empates_estado_nodo += int(np.count_nonzero(emp))
        estados_con_empate += int(np.count_nonzero(emp.any(axis=1)))
        hq = h.astype(np.float64) / q
        for j in range(idx.size):
            s = sig[j].astype(np.float64)
            hf = Wf @ s                      # el paso del código, tal cual
            d = float(np.abs(hf - hq[j]).max())
            if d > max_err:
                max_err = d
                arg_err = int(idx[j])

    return {
        "N": N,
        "estados": total,
        "q": q,
        "min_abs_h_exacto_no_nulo_en_1_sobre_q": k_min,
        "min_abs_h_exacto_no_nulo": (None if k_min is None else k_min / q),
        "max_abs_h_float_menos_h_exacto": max_err,
        "estado_del_max_error": arg_err,
        "empates_exactos_estado_nodo": empates_estado_nodo,
        "estados_con_algun_empate_exacto": estados_con_empate,
    }


def verificar_el_paso(W: np.ndarray, eps: float, bloque: int = 1 << 15) -> dict:
    """
    Control del punto 1 (d): con ε, el paso del código coincide con el exacto.

    Para los 2^N estados compara tres sucesores: el del paso exacto
    (`h_exacto`, empate conserva), el del paso del código **sin** ε
    (`h_float > 0`, que es lo que hacía `landscape_engine` hasta el 5 nov 2026
    inclusive — hoy ya no: desde el 6 nov aplica ε) y el del paso del
    código **con** ε (`|h_float| ≤ ε` conserva). Devuelve en cuántos estados
    cada uno difiere del exacto.
    """
    Wf = np.asarray(W, dtype=np.float64)
    N = Wf.shape[0]
    total = 1 << N
    q = ME.denominador_comun(Wf)
    Mq = np.round(Wf * q).astype(np.int64)
    pot = (np.uint32(1) << np.arange(N, dtype=np.uint32))

    distintos_sin_eps = 0
    distintos_con_eps = 0
    for ini in range(0, total, bloque):
        idx = np.arange(ini, min(ini + bloque, total), dtype=np.uint32)
        b = ME._bits(idx, N)
        sig = (2 * b.astype(np.int64) - 1)
        h = sig @ Mq.T
        exacto = np.where(h > 0, 1, np.where(h < 0, 0, b)).astype(np.uint32)
        for j in range(idx.size):
            s = sig[j].astype(np.float64)
            hf = Wf @ s
            bj = b[j]
            sin_e = np.where(hf > 0, 1, np.where(hf < 0, 0, bj)).astype(np.uint32)
            con_e = np.where(hf > eps, 1,
                             np.where(hf < -eps, 0, bj)).astype(np.uint32)
            ex = exacto[j]
            if not np.array_equal(sin_e, ex):
                distintos_sin_eps += 1
            if not np.array_equal(con_e, ex):
                distintos_con_eps += 1
    return {
        "estados": total,
        "estados_con_sucesor_distinto_del_exacto_sin_epsilon": distintos_sin_eps,
        "estados_con_sucesor_distinto_del_exacto_con_epsilon": distintos_con_eps,
        "coincide_con_epsilon": distintos_con_eps == 0,
    }


def main() -> None:
    Omega = Reloj()
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                            capture_output=True, text=True).stdout.strip()
    filas = []
    enc = (f"{'sha':<10}{'int':<9}{'N':>3}{'q':>4}{'min|h|exacto':>14}"
           f"{'max err float':>15}{'epsilon':>13}{'cabe':>6}{'coincide':>10}")
    print(enc)
    print("-" * len(enc))
    for w in CE.las_16_W():
        if w.get("W") is None:
            filas.append({"w_sha": w["w_sha"], "intento": w.get("intento"),
                          "no_disponible": "la W no se pudo reconstruir desde "
                                           "su fuente (state_dir ausente)",
                          "fuente": w.get("fuente")})
            print(f"{w['w_sha'][:8]:<10}{str(w.get('intento')):<9}"
                  f"{'—':>3}{'—':>4}{'no disponible':>14}")
            continue
        W = np.asarray(w["W"], dtype=float)
        eps = epsilon_declarado(W)
        with Omega.tramo("hueco", w_sha=w["w_sha"][:8]):
            h = el_hueco(W)
        fila = {"w_sha": w["w_sha"], "intento": w.get("intento"),
                "sha_verifica": w.get("sha_verifica"),
                "fuente": w.get("fuente"),
                "max_abs_W": float(np.abs(W).max()),
                "max_suma_abs_fila_W": float(np.abs(W).sum(axis=1).max()),
                "epsilon_declarado": eps, **h}
        if h.get("q") is None:
            fila["epsilon_cabe_en_el_hueco"] = None
        else:
            techo = h["min_abs_h_exacto_no_nulo"]
            piso = h["max_abs_h_float_menos_h_exacto"]
            cabe = (techo is not None) and (piso < eps < techo)
            fila["hueco"] = [piso, techo]
            fila["epsilon_cabe_en_el_hueco"] = bool(cabe)
            if cabe:
                with Omega.tramo("control", w_sha=w["w_sha"][:8]):
                    fila["control_del_paso"] = verificar_el_paso(W, eps)
        filas.append(fila)
        c = fila.get("control_del_paso") or {}
        print(f"{w['w_sha'][:8]:<10}{str(w.get('intento')):<9}"
              f"{h.get('N', 0):>3}{h.get('q', 0):>4}"
              f"{(h.get('min_abs_h_exacto_no_nulo') or 0):>14.8f}"
              f"{h.get('max_abs_h_float_menos_h_exacto', 0):>15.3e}"
              f"{eps:>13.3e}"
              f"{str(fila.get('epsilon_cabe_en_el_hueco')):>6}"
              f"{str(c.get('coincide_con_epsilon', '—')):>10}")

    medidas = [f for f in filas if f.get("q")]
    resumen = {
        "W_medidas": len(medidas),
        "W_no_disponibles": [f["w_sha"] for f in filas if f.get("no_disponible")],
        "epsilon_cabe_en_todas": all(f.get("epsilon_cabe_en_el_hueco")
                                     for f in medidas) if medidas else None,
        "el_paso_con_epsilon_coincide_en_todas":
            all((f.get("control_del_paso") or {}).get("coincide_con_epsilon")
                for f in medidas) if medidas else None,
        "min_del_techo": min((f["min_abs_h_exacto_no_nulo"] for f in medidas
                              if f.get("min_abs_h_exacto_no_nulo")),
                             default=None),
        "max_del_piso": max((f["max_abs_h_float_menos_h_exacto"]
                             for f in medidas), default=None),
        "max_epsilon_declarado": max((f["epsilon_declarado"] for f in medidas),
                                     default=None),
    }
    out = {
        "que": "el hueco donde cabe epsilon, sobre las 16 W de la serie 2 "
               "(texto 25, punto 1b)",
        "commit": commit,
        "maquina": maquina(),
        "u_float64": U_FLOAT64,
        "epsilon": "2 * N * u * max_i sum_j |W_ij|, con u = 2^-53",
        "no_muestrea": True,
        "W": filas,
        "resumen": resumen,
        "tiempos": Omega.resumen(),
    }
    tmp = SALIDA.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(out, indent=2, ensure_ascii=False),
                   encoding="utf-8")
    tmp.replace(SALIDA)
    print()
    print("resumen:", json.dumps(resumen, ensure_ascii=False))
    print("salida:", SALIDA)


if __name__ == "__main__":
    main()
