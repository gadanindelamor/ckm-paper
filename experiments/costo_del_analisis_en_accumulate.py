"""
costo_del_analisis_en_accumulate.py — cuánto cuesta el análisis por texto

Texto para Code 24, punto 4b (5 nov 2026). **Mide y registra**, y decide una
sola cosa con lo medido: si vale guardar el análisis por `(texto, sha de la
declaración)`. No toca `services/` ni `iap_chatroom/`.

## Qué se mide, y por qué ahí

`NodeExtractorService.accumulate` construye el vectorizador con **su propio
analizador** (`TfidfVectorizer(analyzer=self.analizar)`, `node_extractor.py:
427`), así que sklearn llama a `analizar(texto)` **una vez por texto y por
`fit_transform`**. Y `analizar` es **función pura de `(texto, perfil,
ngram_max)`** —normaliza a NFC, baja a minúsculas, tokeniza, saca stopwords y
arma los n-gramas— y eso es exactamente `(texto, declaración)`: no mira el
corpus.

Lo que **no** es por texto, y por eso no se puede cachear por texto: el TF-IDF.
`fit_transform` calcula el IDF sobre **todo** el corpus, y `min_df` y
`max_features` también son del corpus. El mismo texto en dos corpus distintos
da otra fila, otro vocabulario sobreviviente y otros nodos. Así que la unidad
cacheable es `analizar`, **no** "el análisis de un texto dentro de accumulate".

Se mide, por corpus:

- el tiempo de `accumulate(texts)` entero;
- el tiempo de `analizar` sobre los mismos textos, sumado (lo que sklearn le
  pide adentro), y su **fracción** del total;
- cuántas veces se llama a `analizar` por `accumulate` (tiene que ser
  `len(texts)`), medido envolviéndolo y contando;
- y **la repetición que un cache ahorraría en un vivo**: cada rebuild vuelve a
  ajustar sobre **todos** los textos acumulados, así que con R rebuilds sobre
  un corpus que crece de a `k` textos, `analizar` corre `Σ` veces sobre textos
  que ya analizó. Se simula el crecimiento del intento 5 (30 → 40) y se cuenta.

## Los corpus

Los tres independientes del repo que fijó A.3 (A24, D12, E7) más el del intento
5, con su cantidad real de textos. Si alguno no está, se declara y se sigue.

Salida: `experiments/costo_del_analisis_en_accumulate_resultado.json`
(escritura atómica) y un resumen por stdout.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "services"))
sys.path.insert(0, str(ROOT / "experiments"))

from node_extractor import NodeExtractorService                 # noqa: E402
from maquina_y_tiempos import maquina                           # noqa: E402

SALIDA = (ROOT / "experiments"
          / "costo_del_analisis_en_accumulate_resultado.json")

CORPUS = {
    "A24": ROOT / "process/experiments/wmixta_paso2_natural/corpus_natural_uniform.json",
    "D12": ROOT / "iap_chatroom/_state/corpus_state.json",
    "E7": ROOT / "process/iap/corpus_state.json",
    "intento5": ROOT / "experiments/_state_S2-C0/corpus_state.json",
}


def textos_de(p: Path) -> list:
    return [t for t in json.loads(p.read_text())["texts"] if t and t.strip()]


def medir(textos: list, *, top_k: int = 20, ngram_max: int = 2) -> dict:
    """
    `accumulate` entero contra la suma de `analizar`, y cuántas veces se la
    llama adentro.

    El contador envuelve `analizar` **sin cambiarlo**: la envoltura llama al
    original y devuelve lo mismo, así que lo medido es el código de hoy.
    """
    ex = NodeExtractorService(top_k=top_k, ngram_max=ngram_max)

    original = ex.analizar
    llamadas = {"n": 0, "segundos": 0.0}

    def contada(texto):
        t = time.perf_counter()
        r = original(texto)
        llamadas["segundos"] += time.perf_counter() - t
        llamadas["n"] += 1
        return r

    ex.analizar = contada
    t0 = time.perf_counter()
    res = ex.accumulate(textos)
    total = time.perf_counter() - t0
    ex.analizar = original

    # el análisis solo, sobre los mismos textos, una vez cada uno
    t1 = time.perf_counter()
    for t in textos:
        original(t)
    solo_analisis = time.perf_counter() - t1

    return {
        "n_textos": len(textos),
        "nodos": len(res.get("nodes", [])),
        "accumulate_s": total,
        "analizar_dentro_s": llamadas["segundos"],
        "analizar_dentro_llamadas": llamadas["n"],
        "llamadas_por_texto": (llamadas["n"] / len(textos)) if textos else None,
        "fraccion_del_total": (llamadas["segundos"] / total) if total else None,
        "analizar_suelto_s": solo_analisis,
        "us_por_texto": (solo_analisis / len(textos) * 1e6) if textos else None,
    }


def repeticion_de_un_vivo(textos: list, k: int = 10, desde: int = 30) -> dict:
    """
    Cuántas veces `analizar` corre sobre un texto **que ya analizó**, si el
    corpus crece de a `k` textos y cada rebuild reajusta sobre todos.

    Es la cuenta del intento 5 (30 → 40 textos, dos rebuilds) y la de un vivo
    más largo: con prefijos `desde, desde+k, …`, el total de llamadas es la
    suma de los tamaños, y lo que un cache ahorraría es todo menos el máximo.
    """
    tamanos = list(range(desde, len(textos) + 1, k)) or [len(textos)]
    if tamanos[-1] != len(textos):
        tamanos.append(len(textos))
    total = sum(tamanos)
    unicos = max(tamanos)
    return {
        "prefijos": tamanos,
        "llamadas_sin_cache": total,
        "textos_distintos": unicos,
        "llamadas_evitables": total - unicos,
        "fraccion_evitable": (total - unicos) / total if total else None,
    }


def main() -> None:
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                            capture_output=True, text=True).stdout.strip()
    salida = {
        "que": "cuanto cuesta el analisis por texto dentro de accumulate "
               "(texto 24, punto 4b)",
        "commit": commit,
        "maquina": maquina(),
        "por_que_la_unidad_cacheable_es_analizar": (
            "accumulate construye TfidfVectorizer(analyzer=self.analizar), asi "
            "que sklearn llama a analizar una vez por texto; analizar es pura "
            "en (texto, perfil, ngram_max) = (texto, declaracion). El TF-IDF "
            "NO es por texto: el IDF, min_df y max_features son del corpus."),
        "corpus": {},
    }
    print(f"{'corpus':<10}{'textos':>7}{'accumulate':>12}{'analizar':>10}"
          f"{'frac':>7}{'llam/texto':>11}{'us/texto':>10}")
    for nombre, p in CORPUS.items():
        if not p.exists():
            salida["corpus"][nombre] = {"no_esta": str(p)}
            print(f"{nombre:<10}  NO ESTÁ ({p})")
            continue
        textos = textos_de(p)
        m = medir(textos)
        m["repeticion_en_un_vivo"] = repeticion_de_un_vivo(textos)
        salida["corpus"][nombre] = m
        print(f"{nombre:<10}{m['n_textos']:>7}{m['accumulate_s']:>12.4f}"
              f"{m['analizar_dentro_s']:>10.4f}"
              f"{m['fraccion_del_total']:>7.1%}"
              f"{m['llamadas_por_texto']:>11.1f}"
              f"{m['us_por_texto']:>10.1f}")

    usables = [m for m in salida["corpus"].values() if "fraccion_del_total" in m]
    salida["resumen"] = {
        "fraccion_min": min(m["fraccion_del_total"] for m in usables),
        "fraccion_max": max(m["fraccion_del_total"] for m in usables),
        "us_por_texto_max": max(m["us_por_texto"] for m in usables),
        "llamadas_por_texto": sorted({round(m["llamadas_por_texto"], 3)
                                      for m in usables}),
    }
    r = salida["resumen"]
    print(f"\nfracción de accumulate que es analizar: {r['fraccion_min']:.1%} "
          f"a {r['fraccion_max']:.1%} · {r['us_por_texto_max']:.0f} µs por "
          f"texto como máximo · llamadas por texto: {r['llamadas_por_texto']}")
    for nombre, m in salida["corpus"].items():
        if "repeticion_en_un_vivo" not in m:
            continue
        rep = m["repeticion_en_un_vivo"]
        print(f"  {nombre}: en un vivo que crece de a 10, "
              f"{rep['llamadas_sin_cache']} llamadas sobre "
              f"{rep['textos_distintos']} textos distintos → "
              f"{rep['fraccion_evitable']:.0%} evitable")

    tmp = SALIDA.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(salida, indent=1, ensure_ascii=False),
                   encoding="utf-8")
    os.replace(tmp, SALIDA)
    print(f"-> {SALIDA}")


if __name__ == "__main__":
    main()
