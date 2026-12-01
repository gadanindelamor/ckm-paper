"""
validacion_bajo_la_medida_de_referencia.py — M1 de Kimi: §4.3.1 bajo la medida
que usa el instrumento

Texto para Code 23, punto 2 (Opus 5.5, 4 nov 2026). **Mide y registra**, no elige
ninguna referencia ni umbral, y no toca `services/` ni `iap_chatroom/`.

## Qué pregunta M1

La tabla de §4.3.1 del paper (de `registers/REG_orbitas_conjuntos_invariantes_v1
.md` §10, producida por `experiments/orbit_analytics.py`, `enumerar_exhaustivo`)
está hecha bajo la **uniforme del hipercubo**: ahí cada uno de los 2^N estados
pesa `2^-N` (`vol = bincount(memo)/M`). El instrumento **no** muestrea así:
muestrea con `sample_s0` (fracción activa uniforme en [0,3; 0,7] y después los
nodos). Entonces la validación de §4.3.1 vale para una medida que no es la del
instrumento, y lo que M1 pide es la misma cuenta bajo la medida que sí lo es.

## (a) Las W de esa medición no están congeladas — lo primero que hay que decir

Buscadas antes de reconstruir nada: en `process/condiciones_paper_freeze_
20261015/`, en todo `process/` (`find -iname "*W*.json"`) y en el REG, que **no
trae ningún sha** de esas W. La sección A del 8 sep (archivada en
`process/experiments/orbitas/orbit_analytics_20260908T170850.json`) guardó sólo
`N`, `valores`, `diadico`, `densidad` y `h_cero`: ningún sha, ninguna W.

Así que las tres W se **reconstruyen** con `orbit_analytics.corpora()` y la
extracción de hoy, y **son otras W, de otra extracción** (v2, 18 oct). Este
driver lo declara y lo **mide**, comparando los invariantes de hoy contra los
que esa sección A archivó. Medido el 4 nov: WARMUP pasa de **N = 20 a N = 13**,
`caso09 natural` de 4 a 7 valores distintos y de 0,321 a 0,526 de densidad,
`caso09 forzado` de 3 a 8 valores y de 0,368 a 0,626. **La única que coincide
dígito a dígito es `W_ckm_corpus_v2`**, que no se reconstruye: se lee de
`services/W_ckm_corpus_v2.json`. Es el control del método: lo que vino de un
archivo reproduce; lo que se reconstruye desde los textos, no.

**Entonces los números de §10 no se comparan con los de acá.** Lo que sigue es
la cuenta de M1 sobre las W de hoy, con su sha, y el único W que es el mismo de
entonces (`W_ckm_corpus_v2`, N = 32) **no es enumerable**: 2^32 estados.

## (b) Las dos medidas, sobre la misma partición de órbitas

La partición en órbitas es de la dinámica, no de la medida: se calcula **una
vez** por W con `margen_exacto_14W.siguiente` / `orbitas` (el paso de
`relax_orbit`, con la regla de empate del código), y después se pesan los mismos
grupos de dos formas:

- **hipercubo** — cada estado pesa `2^-N`, como `enumerar_exhaustivo`;
- **`sample_s0`** — un estado con `a` activos pesa `P(a)/C(N,a)`
  (`margen_exacto_14W.pesos_medida_codigo`), que es la medida del instrumento.

De cada una: `N_eff` (`1/Σm²`), la masa de la órbita mayor, el top-10, y **κ**,
la masa autoconjugada (las órbitas con `O = −O`, los puntos fijos de la
involución σ → −σ del teorema del texto 20, punto 2).

Dos controles, los dos sobre la W de hoy, que es lo único que se puede controlar
sin las W de entonces:

1. contra `orbit_analytics.enumerar_exhaustivo`, que es **el productor de §10**:
   tiene que dar el mismo número de órbitas y los mismos volúmenes bajo el
   hipercubo;
2. contra `relax_orbit` real, 500 estados estratificados por W
   (`margen_exacto_14W.verificar_contra_relax_orbit`).

## (c) El error del muestreo del instrumento, bajo la medida del instrumento

`landscape_engine.basin_masses` (uniforme, `seed = 0`) contra la verdad exacta
**bajo `sample_s0`**, con:

- `n_runs = 200`, **leído de la Config** (`ckm_landscape_config.N_RUNS_DEFAULT`),
  que es el default de hoy — *"los defaults definidos por razones de cómputo son
  n_runs 200"* (delamor, 4 nov);
- `n_runs = 1000`, que **lo declara este driver**, con su razón: es el
  presupuesto que cita §4.3.1. No 100.000 (delamor, 4 nov).

Se reporta el error del **conteo de órbitas** (cuántas encuentra contra cuántas
hay, y su cobertura de masa) y el error de **N_eff**, relativo y absoluto.

## Condiciones

- `seed = 0` leída de la Config. La distribución es la uniforme sobre nodos
  (`sampling_mode "uniform"`), que es la que usa el instrumento.
- El `commit` y la máquina quedan en la salida; los tiempos de pared por W, en
  `tiempos` (texto 23, punto 4), con `maquina_y_tiempos`.

Salida: `experiments/validacion_bajo_la_medida_de_referencia_resultado.json`
(escritura atómica) y un resumen por stdout.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "services"))
sys.path.insert(0, str(ROOT / "experiments"))

from ckm_landscape_config import N_RUNS_DEFAULT, SEED_DEFAULT   # noqa: E402
from landscape_engine import basin_masses, n_eff                # noqa: E402
from w_version import sha256_W                                  # noqa: E402

import margen_exacto_14W as ME                                  # noqa: E402
import orbit_analytics as OA                                    # noqa: E402
from maquina_y_tiempos import Reloj, maquina                    # noqa: E402

SALIDA = (ROOT / "experiments"
          / "validacion_bajo_la_medida_de_referencia_resultado.json")
SECCION_A_8SEP = (ROOT / "process/experiments/orbitas"
                  / "orbit_analytics_20260908T170850.json")
# Las tres de la tabla de §10. `W_ckm_corpus_v2` no está en esa tabla y además
# es N=32: entra sólo como control de identidad, sin enumerar.
DE_LA_TABLA = ("WARMUP", "caso09 natural", "caso09 forzado")
N_RUNS_DEL_PAPER = 1000      # declarado por este driver: el de §4.3.1


def invariantes(W: np.ndarray) -> dict:
    """N, valores distintos, diádico y densidad — los de la sección A."""
    N = W.shape[0]
    nz = W[W != 0]
    return {"N": N, "valores": int(np.unique(nz).size),
            "diadico": OA.es_diadico(W),
            "densidad": float(nz.size / (N * N - N)) if N > 1 else None,
            "w_sha": sha256_W(W)}


def masas_por_medida(W: np.ndarray) -> dict:
    """
    Las masas exactas por órbita bajo las dos medidas, de **una** partición.

    La partición sale del paso del código (`ME.siguiente(W, "codigo")`), así que
    es la dinámica del instrumento; las dos medidas sólo cambian el peso de cada
    estado. `kappa` es la masa de las órbitas autoconjugadas bajo cada medida.
    """
    N = W.shape[0]
    nxt, info = ME.siguiente(W, "codigo")
    orb, per, per_max = ME.orbitas(nxt)
    orb64 = orb.astype(np.int64)
    comp = np.arange(1 << N, dtype=np.uint32) ^ np.uint32((1 << N) - 1)

    out = {"n_orbitas": None, "periodo_max": per_max, "empates": info}
    for nombre, pesos in (("hipercubo",
                           np.full(1 << N, 2.0 ** (-N))),
                          ("sample_s0", ME.pesos_medida_codigo(N))):
        masa = np.bincount(orb64, weights=pesos, minlength=1 << N)
        vivos = np.nonzero(masa)[0]
        m = masa[vivos] / masa[vivos].sum()
        auto = orb[comp[vivos]] == vivos
        orden = np.argsort(-m)
        out[nombre] = {
            "n_orbitas_con_masa": int(vivos.size),
            "n_eff": float(n_eff(m)),
            "masa_maxima": float(m.max()),
            "top_3": float(m[orden][:3].sum()),
            "top_10": float(m[orden][:10].sum()),
            "kappa": float(m[auto].sum()),
            "n_orbitas_autoconjugadas": int(auto.sum()),
            "pesos_suman": float(pesos.sum()),
        }
        out["n_orbitas"] = int(vivos.size)
    a, b = out["hipercubo"], out["sample_s0"]
    out["diferencia_entre_las_dos_medidas"] = {
        "n_eff_hipercubo_menos_sample_s0": a["n_eff"] - b["n_eff"],
        "n_eff_dif_relativa": ((a["n_eff"] - b["n_eff"]) / b["n_eff"]
                               if b["n_eff"] else None),
        "masa_maxima_dif_relativa": ((a["masa_maxima"] - b["masa_maxima"])
                                     / b["masa_maxima"]
                                     if b["masa_maxima"] else None),
        "top_10_dif_relativa": ((a["top_10"] - b["top_10"]) / b["top_10"]
                                if b["top_10"] else None),
        "kappa_hipercubo": a["kappa"], "kappa_sample_s0": b["kappa"],
    }
    return out


def control_contra_el_productor(W: np.ndarray, mio: dict) -> dict:
    """
    Contra `orbit_analytics.enumerar_exhaustivo`, que produjo §10: mismo número
    de órbitas y mismos volúmenes bajo el hipercubo, sobre la **misma** W de hoy.
    """
    n_orb, vol, L = OA.enumerar_exhaustivo(W)
    h = mio["hipercubo"]
    return {
        "n_orbitas_del_productor": int(n_orb),
        "n_orbitas_mio": h["n_orbitas_con_masa"],
        "coincide_el_conteo": int(n_orb) == h["n_orbitas_con_masa"],
        "L_del_productor": L,
        "vol_max_del_productor": float(vol[0]),
        "vol_max_mio": h["masa_maxima"],
        "dif_vol_max": float(vol[0]) - h["masa_maxima"],
        "top_10_del_productor": float(vol[:10].sum()),
        "dif_top_10": float(vol[:10].sum()) - h["top_10"],
        "n_eff_del_productor": float(OA.n_eff(vol)),
        "dif_n_eff": float(OA.n_eff(vol)) - h["n_eff"],
    }


def error_del_muestreo(W: np.ndarray, verdad: dict, n_runs: int) -> dict:
    """
    `basin_masses` (uniforme, seed de la Config) contra la verdad exacta **bajo
    `sample_s0`**: el error del conteo de órbitas y el de N_eff.

    El conteo que encuentra un muestreo es una cota inferior del real y no
    converge (REG_orbitas §10); N_eff sí. Acá sólo se mide la diferencia.
    """
    m = basin_masses(W, n_runs=n_runs, seed=SEED_DEFAULT)
    ne = float(n_eff(m))
    real_k = verdad["sample_s0"]["n_orbitas_con_masa"]
    real_ne = verdad["sample_s0"]["n_eff"]
    return {
        "n_runs": n_runs, "seed": SEED_DEFAULT, "sampling_mode": "uniform",
        "orbitas_halladas": int(m.size),
        "orbitas_reales_bajo_sample_s0": real_k,
        "fraccion_de_orbitas_halladas": m.size / real_k if real_k else None,
        "masa_maxima_muestreada": float(m.max()),
        "masa_maxima_real": verdad["sample_s0"]["masa_maxima"],
        "error_relativo_masa_maxima": (
            (float(m.max()) - verdad["sample_s0"]["masa_maxima"])
            / verdad["sample_s0"]["masa_maxima"]
            if verdad["sample_s0"]["masa_maxima"] else None),
        "top_10_muestreado": float(np.sort(m)[::-1][:10].sum()),
        "top_10_real": verdad["sample_s0"]["top_10"],
        "n_eff_muestreado": ne,
        "n_eff_real": real_ne,
        "error_absoluto_n_eff": ne - real_ne,
        "error_relativo_n_eff": (ne - real_ne) / real_ne if real_ne else None,
    }


def main() -> None:
    rel = Reloj()
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                            capture_output=True, text=True).stdout.strip()
    a_8sep = json.load(open(SECCION_A_8SEP, encoding="utf-8"))["A"]

    with rel.tramo("reconstruir_corpora"):
        C = OA.corpora()

    salida = {
        "que": "M1: la validacion de §4.3.1 bajo la medida que usa el "
               "instrumento (texto 23, punto 2)",
        "commit": commit,
        "maquina": maquina(),
        "defaults_leidos_de_la_Config": {"n_runs": N_RUNS_DEFAULT,
                                         "seed": SEED_DEFAULT,
                                         "sampling_mode": "uniform"},
        "declarado_por_este_driver": {
            "n_runs": N_RUNS_DEL_PAPER,
            "razon": "es el presupuesto que cita §4.3.1; no 100.000 "
                     "(delamor, 4 nov)"},
        "a_las_W_no_estan_congeladas": {
            "buscado_en": ["process/condiciones_paper_freeze_20261015/",
                           "process/ (find -iname '*W*.json')",
                           "registers/REG_orbitas_conjuntos_invariantes_v1.md"],
            "sha_en_el_REG": None,
            "la_seccion_A_del_8_sep_guarda": ["N", "valores", "diadico",
                                              "densidad", "h_cero"],
            "fuente_del_8_sep": str(SECCION_A_8SEP.relative_to(ROOT)),
            "conclusion": "se reconstruyen con orbit_analytics.corpora() y la "
                          "extraccion de hoy: son OTRAS W, de otra extraccion "
                          "(v2, 18 oct). Los numeros de §10 no se comparan con "
                          "los de aca.",
        },
        "W": {},
    }

    print("(a) los invariantes de hoy contra los que archivó la sección A del "
          "8 sep\n")
    print(f"{'corpus':<18}{'N hoy':>6}{'N 8sep':>7}{'val hoy':>8}"
          f"{'val 8sep':>9}{'dens hoy':>10}{'dens 8sep':>11}{'misma W?':>10}")
    comparacion = {}
    for nombre, v in C.items():
        W = v["W"]
        if W is None:
            comparacion[nombre] = {"sin_W": True}
            continue
        inv = invariantes(W)
        viejo = a_8sep.get(nombre, {})
        igual = (inv["N"] == viejo.get("N")
                 and inv["valores"] == viejo.get("valores")
                 and abs((inv["densidad"] or 0)
                         - (viejo.get("densidad") or -1)) < 1e-12)
        comparacion[nombre] = {"hoy": inv, "8_sep": viejo,
                               "mismos_invariantes": bool(igual),
                               "en_la_tabla_de_§10": nombre in DE_LA_TABLA}
        print(f"{nombre:<18}{inv['N']:>6}{viejo.get('N', '—'):>7}"
              f"{inv['valores']:>8}{viejo.get('valores', '—'):>9}"
              f"{inv['densidad']:>10.4f}"
              f"{(viejo.get('densidad') or float('nan')):>11.4f}"
              f"{('si' if igual else 'NO'):>10}")
    salida["a_invariantes_hoy_contra_8_sep"] = comparacion

    print("\n(b) y (c) por W de la tabla de §10, con la W de hoy\n")
    for nombre in DE_LA_TABLA:
        W = C[nombre]["W"]
        inv = invariantes(W)
        if inv["N"] > 22:
            salida["W"][nombre] = {"invariantes": inv,
                                   "sin_enumeracion": "N > 22"}
            continue
        with rel.tramo("enumerar_particion", corpus=nombre, N=inv["N"]):
            verdad = masas_por_medida(W)
        with rel.tramo("control_productor", corpus=nombre, N=inv["N"]):
            ctrl = control_contra_el_productor(W, verdad)
        with rel.tramo("control_relax_orbit", corpus=nombre, N=inv["N"]):
            ctrl_ro = ME.verificar_contra_relax_orbit(W, "codigo")
        muestreos = []
        for nr in (N_RUNS_DEFAULT, N_RUNS_DEL_PAPER):
            with rel.tramo("muestreo", corpus=nombre, n_runs=nr):
                muestreos.append(error_del_muestreo(W, verdad, nr))
        salida["W"][nombre] = {
            "invariantes": inv,
            "b_dos_medidas": verdad,
            "control_contra_el_productor_de_§10": ctrl,
            "control_contra_relax_orbit": ctrl_ro,
            "c_error_del_muestreo": muestreos,
        }
        h, s = verdad["hipercubo"], verdad["sample_s0"]
        print(f"  {nombre}  (N={inv['N']}, sha {inv['w_sha'][:8]}, "
              f"{verdad['n_orbitas']} órbitas, período máx "
              f"{verdad['periodo_max']})")
        print(f"    N_eff   hipercubo {h['n_eff']:>10.4f} · sample_s0 "
              f"{s['n_eff']:>10.4f} · dif rel "
              f"{verdad['diferencia_entre_las_dos_medidas']['n_eff_dif_relativa']:+.4f}")
        print(f"    masa máx hipercubo {h['masa_maxima']:>9.6f} · sample_s0 "
              f"{s['masa_maxima']:>9.6f} · κ {h['kappa']:.6f} / "
              f"{s['kappa']:.6f}")
        print(f"    control §10: conteo coincide {ctrl['coincide_el_conteo']} "
              f"({ctrl['n_orbitas_del_productor']} vs "
              f"{ctrl['n_orbitas_mio']}) · dif vol máx {ctrl['dif_vol_max']:+.2e}"
              f" · relax_orbit {ctrl_ro['coincide']}")
        for m in muestreos:
            print(f"    muestreo n_runs={m['n_runs']:>5}: órbitas "
                  f"{m['orbitas_halladas']:>5} de {m['orbitas_reales_bajo_sample_s0']:>5}"
                  f" ({m['fraccion_de_orbitas_halladas']:.1%}) · N_eff "
                  f"{m['n_eff_muestreado']:>9.4f} vs {m['n_eff_real']:>9.4f}"
                  f" · error rel {m['error_relativo_n_eff']:+.4f}")

    salida["tiempos"] = rel.resumen()
    tmp = SALIDA.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(salida, indent=1, ensure_ascii=False),
                   encoding="utf-8")
    os.replace(tmp, SALIDA)
    t = salida["tiempos"]
    print(f"\ntotal del driver: {t['total_del_driver_s']:.1f} s · "
          f"por tramo: " + " · ".join(
              f"{k} {v['segundos']:.1f}s ({v['fraccion_del_total']:.0%})"
              for k, v in t["por_nombre"].items()))
    print(f"-> {SALIDA}")


if __name__ == "__main__":
    main()
