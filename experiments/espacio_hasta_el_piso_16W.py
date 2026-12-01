"""
espacio_hasta_el_piso_16W.py — cuánto espacio queda entre N_eff₀ y su piso

Texto para Code 23, punto 1 (Opus 5.5, 4 nov 2026). **Lee dos JSON y hace
aritmética: no enumera nada y no muestrea nada.** No toca `services/` ni
`iap_chatroom/`.

## De dónde sale cada número

- las 14 W de las curvas de los intentos 2, 3 y 4:
  `experiments/margen_exacto_14W_resultado.json` (texto 20, punto 1);
- las 2 W del intento 5 (`66ea8d05`, del origen, y `6c16bb08`, la final):
  `experiments/registro_intento5_resultado.json` (texto 21, punto 3).

De cada una se toman **el N_eff₀ exacto con el paso del código** y **la masa
autoconjugada κ**, que esos dos JSON ya midieron por enumeración de los 2^N
estados bajo la medida de `sample_s0`, con la enumeración verificada contra
`relax_orbit`. Acá no se vuelve a enumerar: si un número de allá cambia, este
script cambia con él.

## Qué calcula

Para cada W, con `piso(κ) = 1 / (κ² + (1 − κ)²/2)` —la cota exacta del teorema
del texto 20, punto 2, alcanzada por una órbita autoconjugada de masa κ más un
par de (1 − κ)/2—:

- `n_eff0_menos_piso` — cuánto hay entre el N_eff₀ exacto y su propio piso;
- `d_max_piso_2` = 1 − ln 2 / ln N_eff₀ — el espacio hasta el piso **2**, que
  es el piso cuando κ = 0;
- `d_max_kappa` = 1 − ln piso(κ) / ln N_eff₀ — el espacio hasta el piso que esa
  W tiene **de hecho**, con su κ;
- `d_colapso` = 1 − ln F(N) / ln N_eff₀ — el D_ckm que daría el extremo de
  colapso, con `F(N)` por la forma cerrada de `piso_del_colapso`.

Las tres cantidades son `1 − ln(algo)/ln N_eff₀`, la misma forma que
`d_ckm` (`landscape_engine.d_ckm`), así que son comparables con lo que mide el
instrumento. **Ninguna es un umbral**: son el espacio disponible, no un
criterio. Elegir criterios o referencias no es de este script (texto 23).

`None` donde no se puede calcular: con `N_eff₀ ≤ 1` no hay logaritmo que
dividir, y `d_ckm` también devuelve `None` ahí.

## Condiciones

- Los dos JSON de entrada traen su propio `n_runs`/`seed` para lo muestreado;
  lo exacto no tiene ni uno ni otro: es la enumeración completa bajo la medida
  de `sample_s0`. Cada fila declara `medida: "sample_s0 (uniforme sobre nodos,
  banda 30–70%)"` y `fuente`.
- El `commit` del repo al correr queda en la salida.

Salida: `experiments/espacio_hasta_el_piso_16W_resultado.json` (escritura
atómica) y una tabla por stdout.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from math import log
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "services"))
sys.path.insert(0, str(ROOT / "experiments"))

import piso_del_colapso as PC                                   # noqa: E402

AQUI = ROOT / "experiments"
DE_LAS_14 = AQUI / "margen_exacto_14W_resultado.json"
DEL_INTENTO_5 = AQUI / "registro_intento5_resultado.json"
SALIDA = AQUI / "espacio_hasta_el_piso_16W_resultado.json"

MEDIDA = "sample_s0 (uniforme sobre nodos, banda 30-70%)"


def piso(kappa: float) -> float:
    """
    `1 / (κ² + (1 − κ)²/2)` — la cota exacta del texto 20, punto 2.

    κ = 0 da 2. κ ≤ 2/3 da ≥ 2. κ = 1 concentrada en una órbita da 1.
    """
    return 1.0 / (kappa ** 2 + (1.0 - kappa) ** 2 / 2.0)


def espacio(n_eff0: float, hasta: float) -> float | None:
    """
    `1 − ln(hasta) / ln N_eff₀`, la misma forma que `d_ckm`.

    `None` si `N_eff₀ ≤ 1`: ahí no hay logaritmo que dividir, y `d_ckm`
    tampoco es medible.
    """
    if n_eff0 <= 1.0:
        return None
    return 1.0 - log(hasta) / log(n_eff0)


def filas() -> list:
    """Las 16 W, con lo que cada JSON ya midió. No se recalcula nada."""
    out = []
    d14 = json.load(open(DE_LAS_14, encoding="utf-8"))
    for w in d14["W"]:
        e = w.get("enumeracion_con_el_paso_del_codigo")
        if not e:
            out.append({"w_sha": w["w_sha"], "no_usada": w.get("no_usada")})
            continue
        out.append({
            "intento": w["intento"], "w_sha": w["w_sha"],
            "N": e["N"], "paridad_N": e["paridad_N"],
            "n_eff0_exacto": e["n_eff_exacto"],
            "kappa": e["masa_autoconjugada"],
            "n_orbitas_autoconjugadas": e["n_orbitas_autoconjugadas"],
            "estado_de_calibrate": w.get("estado"),
            "fuente": DE_LAS_14.name,
        })
    d5 = json.load(open(DEL_INTENTO_5, encoding="utf-8"))
    for w in d5["n_eff_exacto_por_W"]:
        if "n_eff0_exacto_paso_del_codigo" not in w:
            out.append({"w_sha": w["w_sha"], "no_usada": "sin enumeracion"})
            continue
        out.append({
            "intento": "intento5", "w_sha": w["w_sha"],
            "N": w["N"], "paridad_N": w["paridad_N"],
            "n_eff0_exacto": w["n_eff0_exacto_paso_del_codigo"],
            "kappa": w["masa_autoconjugada_alpha"],
            "n_orbitas_autoconjugadas": w["n_orbitas_autoconjugadas"],
            "estado_de_calibrate": ("calibrado" if w["es_la_final_del_estado"]
                                    else "no_calibrado"),
            "corpus_size": w.get("corpus_size"),
            "es_la_calibrada": w.get("es_la_calibrada"),
            "fuente": DEL_INTENTO_5.name,
        })
    return out


def main() -> None:
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                            capture_output=True, text=True).stdout.strip()
    fs = filas()
    F_por_N = {}
    for f in fs:
        if f.get("N") and f["N"] not in F_por_N:
            F_por_N[f["N"]] = PC.forma_cerrada(f["N"], "codigo")

    for f in fs:
        if "n_eff0_exacto" not in f:
            continue
        k, n0 = f["kappa"], f["n_eff0_exacto"]
        p = piso(k)
        F = F_por_N[f["N"]]
        f.update({
            "piso_kappa": p,
            "piso_cuando_kappa_es_0": 2.0,
            "F(N)": F,
            "n_eff0_menos_piso": n0 - p,
            "d_max_piso_2": espacio(n0, 2.0),
            "d_max_kappa": espacio(n0, p),
            "d_colapso": espacio(n0, F),
            "kappa_menor_o_igual_2_tercios": bool(k <= 2.0 / 3.0),
            "medida": MEDIDA,
        })

    usables = [f for f in fs if "d_max_kappa" in f]
    salida = {
        "que": "el espacio entre N_eff0 exacto y su piso, para las 16 W de la "
               "serie 2 (texto 23, punto 1)",
        "commit": commit,
        "medida": MEDIDA,
        "no_enumera_nada": True,
        "fuentes": [DE_LAS_14.name, DEL_INTENTO_5.name],
        "piso": "1/(kappa^2 + (1-kappa)^2/2) — cota exacta del texto 20 p2",
        "F_por_N": F_por_N,
        "W": fs,
        "resumen": {
            "cuantas_W": len(fs),
            "cuantas_usables": len(usables),
            "cuantas_a_menos_de_0.01_del_piso": sum(
                1 for f in usables if f["n_eff0_menos_piso"] < 0.01),
            "d_max_kappa_maximo": max(f["d_max_kappa"] for f in usables),
            "la_del_maximo": max(usables,
                                 key=lambda f: f["d_max_kappa"])["w_sha"][:8],
        },
    }

    enc = (f"{'sha':<9}{'int':<9}{'N':>3}{'par':>6}{'N_eff0 exacto':>15}"
           f"{'kappa':>10}{'piso(k)':>9}{'N_eff0-piso':>13}"
           f"{'Dmax(2)':>9}{'Dmax(k)':>9}{'D colapso':>11}")
    print(enc)
    print("-" * len(enc))
    for f in sorted(usables, key=lambda x: -x["d_max_kappa"]):
        print(f"{f['w_sha'][:8]:<9}{f['intento']:<9}{f['N']:>3}"
              f"{f['paridad_N']:>6}{f['n_eff0_exacto']:>15.6f}"
              f"{f['kappa']:>10.6f}{f['piso_kappa']:>9.6f}"
              f"{f['n_eff0_menos_piso']:>13.6f}{f['d_max_piso_2']:>9.4f}"
              f"{f['d_max_kappa']:>9.4f}{f['d_colapso']:>11.4f}")
    r = salida["resumen"]
    print(f"\n{r['cuantas_usables']} W usables de {r['cuantas_W']} · "
          f"a menos de 0,01 del piso: {r['cuantas_a_menos_de_0.01_del_piso']} · "
          f"D_max(k) mayor: {r['d_max_kappa_maximo']:.4f} ({r['la_del_maximo']})")

    tmp = SALIDA.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(salida, indent=1, ensure_ascii=False),
                   encoding="utf-8")
    os.replace(tmp, SALIDA)
    print(f"-> {SALIDA}")


if __name__ == "__main__":
    main()
