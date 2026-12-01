# ESTADO — texto 31 v2: P23, los tests reportan "no medido"

*Lo escribe Code. Texto: `docs/opus/TEXTO_PARA_CODE_31_v2_REPO_CKM_P23_no_medido_11nov2026.md`.*
*Última escritura: 11 nov 2026, 08:16 UTC / 05:16 GMT−3.*

## Cerrado de mi lado. **La suite está en verde.**

```
python -m pytest tests -rs
1027 recolectados — 1014 passed · 0 failed · 6 NO MEDIDOS · 7 xfailed
```

`rc=0`. Era lo que bloqueaba el cierre de los textos 28 y 29.

## Los cuatro puntos

| punto | commit | qué |
|---|---|---|
| 1 | `c870e53` | `textos_del_corpus_medido()` en `tests/test_seleccionar_contra_la_relajacion.py`. Los 6 reportan **no medido** con su motivo fechado. **Ninguna aserción cambió.** No se regeneró nada |
| 2 | — | `test_node_extractor_cp0`, `test_node_extractor_como_instancia` y `test_analizador_S0` **no se tocaron**: sus aserciones son del 13 oct y siguen verdes con el corpus de 100 sin que nadie las moviera |
| 3 | `150ca6a` | `tests/test_corpus_medido_no_medido.py`, 10 tests en `tmp_path`, con control positivo y mutación |
| 4 | `140a47d`, `5d59998` | la sección fechada en `readme/CONVENTIONS.md`; `P16` a `CLAUDE.md` y al BRIEF §3.1 |

Reporte: `docs/tasks/BANDEJA_code.md`, 11 nov 08:15 UTC. Todo en `origin/main` (`2cd9252`).

## Lo medido que explica el caso

Los tres tests que fallaban reconstruyen por **prefijos crecientes**, así que el número de rebuilds **es** `len(textos) − 2`: **38** con 40 textos, **98** con 100. Los otros usan el corpus entero una sola vez. Por eso fallaban ésos y no los otros, y por eso la condición correcta es `len(texts) != 40` y no la existencia del archivo.

Los dos archivos: 100 textos, 0 vacíos, `nodes = 19`, y el `sha256` de sus primeros 40 textos es **el mismo en los dos**.

## Qué espera, y de quién

**Todo de delamor:**

1. **`process/replay/_private/`** (10 archivos) y **`iap_chatroom/.env`**: los manda entrar el camino A, y el clasificador de permisos del harness bloqueó el `git add` **4 de 4**.
2. **`P32`** — `NO BLOQUEA`, default declarado: `test_los_dos_corpus_registrados_son_EL_MISMO` y la etiqueta `"ARM40"` de `test_analizador_S0` quedan verdes apoyadas en el corpus pisado. No las toqué porque el texto dice que lo que pasa con el de 100 no se toca.

**De Opus:** el cierre formal de `P23` en `DECISIONES_opus.md`.
