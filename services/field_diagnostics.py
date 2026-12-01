"""
field_diagnostics.py — los criterios de **W sola** (D.1–D.5 de CRITERIOS)

De `docs/CRITERIOS_diversidad_formulacion_v1.md`, Parte II, sección D. Son las
cantidades que dependen **sólo de W**: no muestrean, no relajan, no dependen
del presupuesto ni de la medida de referencia. Por eso no arrastran ninguna de
las condiciones de la sección C.

    D.1  frustration_index         — índice de frustración, topológico, O(N³)
    D.2  negative_weight_fraction  — peso negativo relativo, métrico
    D.3  spectrum                  — λ_min, λ_max y la brecha
    D.4  marginal_cv               — heterogeneidad de las marginales
    D.5  exactness_diagnostics     — el diagnóstico de exactitud

**Todo acá reporta y nada regula.** Entran al panel con
`usado_para_regular: False` (`TASK_metrics_integration_v1`, 17 nov 2026,
decisión de delamor del mismo día). COCO, `calibrate` y el gate no cambian.

**Dos cosas medidas el 17 nov 2026, que cambian cómo se leen D.1 y D.2.** La
TASK decía que `frac_neg` *"con W ≥ 0 da 0 por teorema"*. Eso vale para la
`W_pos` del driver y para el snapshot del paper. La W de un vivo **no es ésa**:
la del 16 nov (N = 20) tiene **100 entradas negativas**, mínimo −0,4, y
`frac_neg` = 0,216. Lo mismo con D.1: sobre una W sin negativos la frustración
es 0 por construcción, y sobre la del vivo no lo es. Las dos miden, acá, algo
que no es trivial.

**D.5 no sortea.** Recibe las `sigma` que el instrumento ya tiene y cuenta
sobre ellas: el diagnóstico no puede costar otro muestreo, porque su razón de
ser es ser barato (§4 de CRITERIOS: *"baratos, y condicionan la confiabilidad
de todo lo demás"*).

Escrito el 17 nov 2026 por Code (Opus 5), `TASK_metrics_integration_v1`,
unidad 1.
"""

from __future__ import annotations

from typing import Iterable, Optional

import numpy as np

from landscape_engine import epsilon_empate

#: El `k` de la prueba diádica de D.5: un peso es diádico si `w · 2^k` es
#: entero. Declarado, no calibrado: con `k = 20`, 0,25 pasa y 0,1 no.
DYADIC_K = 20


def frustration_index(W: np.ndarray) -> dict:
    """
    **D.1** — fracción de triángulos completos que están frustrados.

    Un triángulo `(i, j, k)` con los tres signos distintos de cero está
    **frustrado** si `S_ij · S_jk · S_ik < 0`. El grafo con signos es
    balanceado si y sólo si el índice es 0: existe una partición en dos grupos
    con todo lo interno positivo y todo lo cruzado negativo.

    - **Depende sólo de los signos:** amplificar los negativos no lo mueve.
    - **Es O(N³)** por enumeración; a N = 20 son 1140 triples.
    - **No es lo que mide `check_orientability`,** que mide orientabilidad
      simplicial y declara orientable un triángulo frustrado (su propio
      `xfail` lo muestra).

    `index` es `None` cuando no hay ningún triángulo completo: no hay
    denominador, y eso no es un 0.
    """
    S = np.sign(np.asarray(W, dtype=float))
    np.fill_diagonal(S, 0.0)
    N = S.shape[0]
    frustrated = 0
    complete = 0
    for i in range(N):
        for j in range(i + 1, N):
            if S[i, j] == 0:
                continue
            for k in range(j + 1, N):
                if S[j, k] == 0 or S[i, k] == 0:
                    continue
                complete += 1
                if S[i, j] * S[j, k] * S[i, k] < 0:
                    frustrated += 1
    return {
        "index": (frustrated / complete) if complete else None,
        "frustrated": frustrated,
        "complete_triangles": complete,
        "n_triples": N * (N - 1) * (N - 2) // 6,
        "scale_invariant": True,
        "complexity": "O(N^3)",
        "usado_para_regular": False,
    }


def negative_weight_fraction(W: np.ndarray) -> dict:
    """
    **D.2** — cuánto del peso total está en oposición.

        frac_neg = Σ_{i<j, W_ij<0} |W_ij| / Σ_{i<j} |W_ij|

    Escala con la amplitud de los negativos, y por eso complementa a D.1, que
    no la ve. `frac_neg` es `None` si W es toda cero: no hay denominador.

    Al lado va **la condición del corpus**, que es lo que la vuelve legible:
    cuántos pares negativos tiene esta W. Con W ≥ 0 da 0 **por teorema**, y en
    ese caso el número no mide nada del campo: mide cómo se construyó W.
    """
    A = np.asarray(W, dtype=float)
    iu = np.triu_indices_from(A, k=1)
    pares = A[iu]
    total = float(np.abs(pares).sum())
    negativos = pares[pares < 0]
    return {
        "frac_neg": (float(np.abs(negativos).sum()) / total) if total > 0 else None,
        "n_negative_pairs": int(negativos.size),
        "n_pairs": int(pares.size),
        "abs_total": total,
        "w_is_non_negative": bool(negativos.size == 0),
        "usado_para_regular": False,
    }


def spectrum(W: np.ndarray) -> dict:
    """
    **D.3** — el espectro de W.

    `lambda_min` se hace más negativo con la amplitud de la frustración;
    `lambda_max` domina el modo cohesivo; la brecha entre los dos dice cuánto
    compite la tensión con la cohesión.

    **Entra sin criterio, y se declara así.** Hoy el proyecto no tiene ningún
    umbral ni ninguna referencia para estos tres números: es lo que el
    inventario anotó en §6.7 punto 5 (*"barato de calcular y caro de leer"*).
    Van al panel para mirarlos, no para decidir con ellos.

    Supone W simétrica (lo es en el instrumento): se usa `eigvalsh`.
    """
    A = np.asarray(W, dtype=float)
    simetrica = bool(np.allclose(A, A.T))
    valores = np.linalg.eigvalsh(A) if simetrica else np.linalg.eigvals(A).real
    return {
        "lambda_min": float(valores.min()),
        "lambda_max": float(valores.max()),
        "gap": float(valores.max() - valores.min()),
        "symmetric": simetrica,
        "threshold_declared": None,
        "nota": "sin umbral ni referencia en el proyecto: se muestra, no decide",
        "complexity": "O(N^3)",
        "usado_para_regular": False,
    }


def marginal_cv(W: np.ndarray) -> dict:
    """
    **D.4** — heterogeneidad de las frecuencias marginales.

        f_i = Σ_j |W_ij|        CV = desvío(f) / media(f)

    CV alto indica estructura bimodal: un núcleo fuertemente acoplado y una
    periferia. Predice que lo promediado sobre todos los nodos va a estar
    dominado por el núcleo — que es una advertencia sobre **cómo leer** las
    demás cantidades, no una cantidad más.

    `cv` es `None` si la media es 0 (W toda cero).
    """
    A = np.abs(np.asarray(W, dtype=float))
    np.fill_diagonal(A, 0.0)
    f = A.sum(axis=1)
    media = float(f.mean())
    return {
        "cv": (float(f.std()) / media) if media > 0 else None,
        "mean": media,
        "std": float(f.std()),
        "min": float(f.min()),
        "max": float(f.max()),
        "usado_para_regular": False,
    }


def exactness_diagnostics(
    W: np.ndarray,
    sigmas: Optional[Iterable[np.ndarray]] = None,
) -> dict:
    """
    **D.5** — el diagnóstico de exactitud. Va al lado de los números, no en vez.

    CRITERIOS lo llama *"diagnóstico obligatorio antes de reportar cualquier
    número"*, y hoy el instrumento tiene ε —que **resuelve** el empate— y no
    tiene lo que dice **si el empate hacía falta resolverlo en esta W**.

        distinct_values  — |{W_ij ≠ 0}| distintos
        dyadic           — todo peso no nulo exactamente diádico (`DYADIC_K`)
        tie_fraction     — fracción de h_i que dan exactamente 0
        fragile          — fracción de pasos cuyo sucesor cambia al sumar el
                           producto en la otra orientación

    **Dos decisiones de implementación, declaradas:**

    1. **No sortea.** `sigmas` son las muestras que el que llama ya tiene. Sin
       `sigmas`, los dos últimos valen `None` y se dice por qué: un
       diagnóstico que cuesta un muestreo deja de ser un diagnóstico.
    2. **"La otra orientación"** se implementa sumando los mismos términos en
       orden invertido (`W[:, ::-1] @ s[::-1]`). Es el mismo número en
       aritmética exacta y puede no serlo en punto flotante: eso es
       exactamente lo que `frágil` mide.

    Se reporta además `tie_fraction_epsilon`, con el ε que el instrumento usa
    de verdad (`epsilon_empate`), porque el 0 exacto y "dentro de ε" no son la
    misma pregunta y el código decide con el segundo.
    """
    A = np.asarray(W, dtype=float)
    no_cero = A[A != 0]
    escalados = no_cero * (2 ** DYADIC_K)
    diadico = bool(np.all(escalados == np.round(escalados)))
    salida = {
        "distinct_values": int(np.unique(no_cero).size),
        "dyadic": diadico,
        "dyadic_k": DYADIC_K,
        "tie_fraction": None,
        "tie_fraction_epsilon": None,
        "fragile": None,
        "epsilon": float(epsilon_empate(A)),
        "n_sigmas": 0,
        "causa": "sin sigmas: D.5 no sortea, usa las muestras que ya hay",
        "usado_para_regular": False,
    }
    if sigmas is None:
        return salida

    muestras = [np.asarray(s, dtype=float) for s in sigmas]
    if not muestras:
        return salida

    eps = salida["epsilon"]
    A_rev = A[:, ::-1]
    empates = 0
    empates_eps = 0
    fragiles = 0
    total = 0
    for s in muestras:
        h = A @ s
        h_rev = A_rev @ s[::-1]
        empates += int(np.count_nonzero(h == 0.0))
        empates_eps += int(np.count_nonzero(np.abs(h) <= eps))
        fragiles += int(np.count_nonzero(np.sign(h) != np.sign(h_rev)))
        total += h.size
    salida.update(
        {
            "tie_fraction": empates / total,
            "tie_fraction_epsilon": empates_eps / total,
            "fragile": fragiles / total,
            "n_sigmas": len(muestras),
            "causa": None,
        }
    )
    return salida
