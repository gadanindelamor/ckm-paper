"""Compara la regla de disparo de COCO contra lo que registró un vivo.

El criterio es de delamor (16 nov 2026): COCO tiene que comprimir *"cuando
corresponda, según los umbrales y criterios de su fórmula"*. Este comando
responde eso sobre **la traza de cualquier vivo**, evaluación por evaluación.

Lo pidió Opus el 17 nov 2026 (`BANDEJA_opus`, 02:05 UTC), después de que la
misma medición se hiciera a mano sobre el vivo del 16: *"que esa verificación
sea un comando… Así delamor no depende de acordarse de pedirla"*.

**La regla no se reescribe:** `tracking/coco_rule.py` llama a
`COCO._classify_zone`, el método real, con los umbrales **que la traza registró
en esa evaluación**, y verifica que la línea que dispara en `observe()` siga
diciendo lo mismo. Acá sólo se imprime.

**Vive en `tools/measure/` y no en `tools/verify/`**, como el medidor de P38:
`verify/` son las comparaciones del mecanismo, que frenan. Éste **reporta y
sale con 0** aunque encuentre desacuerdos — lo que encuentra se lee, no corta
una corrida que ya terminó. *(Decisión operativa, 17 nov 2026, WORKFLOW §5.1;
se revierte moviéndolo.)*

**No regula nada** y no toca la carpeta de la corrida: sólo la lee.

Uso:
    python3 tools/measure/measure_coco_firing_rule.py <carpeta de la corrida>
    python3 tools/measure/measure_coco_firing_rule.py process/serie2_caso0_*/
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from tracking.coco_rule import check_firing_rule  # noqa: E402

TRAYECTORIA = "monitor_trajectory.jsonl"


def leer(carpeta: Path) -> list:
    """Las líneas de la trayectoria, salteando lo ilegible (una a medio escribir)."""
    archivo = carpeta / TRAYECTORIA
    if not archivo.is_file():
        return []
    salida = []
    for linea in archivo.read_text(encoding="utf-8", errors="replace").splitlines():
        linea = linea.strip()
        if not linea:
            continue
        try:
            salida.append(json.loads(linea))
        except ValueError:
            continue
    return salida


def informar(carpeta: Path, detalle: bool) -> None:
    registros = leer(carpeta)
    print(f"\n=== {carpeta} ===")
    if not registros:
        print(f"  {TRAYECTORIA} no está o no tiene registros legibles — no se midió")
        return

    r = check_firing_rule(registros)
    fuente = r["fuente_de_la_regla"]
    if not fuente["coincide"]:
        print(f"  ALTO: {fuente['causa']}")
        print(f"        esperaba: {fuente['linea_esperada']}")

    print(f"  evaluaciones        : {r['n_evaluaciones']}")
    print(f"  disparos registrados: {r['n_disparos']}")
    print(f"  sin datos para decidir: {r['n_sin_datos']}")
    print(f"  DESACUERDOS         : {r['n_desacuerdos']}")

    disparos = [f for f in r["filas"] if f.get("disparo_registrado")]
    if disparos:
        print("\n    t     D_ckm    umbral  frac_rec    fr_min   zona")
        for f in disparos:
            print(f"  {f['t']:>3} {f['D_ckm']:9.4f} {f['D_CKM_THRESHOLD']:9.4f} "
                  f"{f['frac_rec']:9.3f} {f['FRAC_REC_MIN']:9.3f}   {f['zona_registrada']}")
    else:
        print("\n  ningún disparo en esta corrida.")
        medibles = [f for f in r["filas"] if "D_ckm" in f and f["D_ckm"] is not None]
        if medibles:
            cerca = max(medibles, key=lambda f: f["D_ckm"] - f["D_CKM_THRESHOLD"])
            print(f"  lo más cerca que estuvo: t={cerca['t']}, "
                  f"D_ckm {cerca['D_ckm']:.4f} contra umbral {cerca['D_CKM_THRESHOLD']:.4f} "
                  f"({cerca['D_ckm'] - cerca['D_CKM_THRESHOLD']:+.4f})")

    for f in r["desacuerdos"]:
        print(f"\n  DESACUERDO en t={f['t']}: registrado {f['zona_registrada']}/"
              f"{f['disparo_registrado']} · esperado {f['zona_esperada']}/{f['disparo_esperado']}")
        print(f"     D_ckm {f['D_ckm']} umbral {f['D_CKM_THRESHOLD']} · "
              f"frac_rec {f['frac_rec']} min {f['FRAC_REC_MIN']}")

    if detalle:
        print("\n    t     D_ckm    umbral  frac_rec    fr_min      zona  disparo")
        for f in r["filas"]:
            if "D_ckm" not in f:
                print(f"  {f['t']:>3}  {f.get('causa')}")
                continue
            print(f"  {f['t']:>3} {f['D_ckm']:9.4f} {f['D_CKM_THRESHOLD']:9.4f} "
                  f"{f['frac_rec']:9.3f} {f['FRAC_REC_MIN']:9.3f} {f['zona_registrada']:>9} "
                  f"{str(f['disparo_registrado']):>8}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("carpetas", nargs="+", help="carpetas de corrida (sólo se leen)")
    ap.add_argument("--detalle", action="store_true",
                    help="una línea por evaluación, no sólo los disparos")
    args = ap.parse_args(argv)
    for c in args.carpetas:
        informar(Path(c), args.detalle)
    print()
    return 0          # reporta; no frena


if __name__ == "__main__":
    raise SystemExit(main())
