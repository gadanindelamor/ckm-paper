# Glosario de términos y objetos — primer borrador

*13 nov 2026, 03:55 UTC / 00:55 GMT−3, en `c021950`. Punto (2) del texto 34. Lo escribe Code. **Primer borrador
declarado como tal.** La base es la DEFS v21 (`docs/defs/DEFS_CKM_estado_actual_v21.md`), §OP y §N
con sus bloques v21.*

**Qué es, y qué no.** Una fila por objeto: **una frase**, dónde se define (DEFS y sección · código y
función), su estado, y desde cuándo. **No repite la DEFS:** si una fila necesita la fórmula, la
derivación o el matiz, está en la DEFS y la fila dice en qué sección. Si una fila empieza a copiar
la DEFS, esa fila tiene que **salir de la fuente** (generada), no escribirse a mano — condición de
delamor del 12 nov.

**Para qué se armó, además de para leerlo.** Para la pasada de W del paper, que espera (delamor, 13
nov): cada "W" suelta del paper tiene que poder reemplazarse por la que corresponde **sin otro
review**. Esa es la tabla 1.

**Lo que verifiqué para cada fila del código:** que el identificador exista hoy, con `grep` sobre
`services/` e `iap_chatroom/` en el commit de arriba. Donde no existe como identificador y es un
nombre del modelo, la fila lo dice: **es nombre conceptual, no símbolo del código.** Eso es lo que
más se confunde en la pasada de W.

---

## 1. Las W — siete objetos con el mismo nombre

delamor, 13 nov: *"W depende del contexto… está al borde de BABEL, es como decir W"*.

| nombre | una frase | dónde se define | en el código | estado |
|---|---|---|---|---|
| **W** (W_pos) | la matriz de co-ocurrencia normalizada del corpus; el "suelo" simétrico | DEFS §1 y §OP (fila `W_ij`) | `services/corpus_service.py` la construye (`build_first_W`); su identidad es el `w_sha` (`services/w_version.py`) | vigente |
| **W_eff** | W más la deformación acumulada: lo que la dinámica ve de verdad | DEFS §9 | `services/monitor_service.py`, `_combine_W_Delta` (recibe Δ_r, nunca Δ_r_torsion); se usa como parámetro `W_eff` en `services/coco.py` | vigente |
| **W_λ** | el camino entre dos W, parametrizado por λ ∈ [0,1]; sobre él se mide el margen y `se_para` | DEFS §OP (fila "margen, `se_para`"); paper §4.3.2 | **no existe como identificador**: es el camino que arman los drivers del margen (`experiments/margen_exacto_14W.py`, `epsilon_del_empate_16W.py`) | nombre del modelo |
| **W_Monitor** | la representación de W que mantiene Monitor | DEFS §OP (v21) y Modelo Conceptual v21 | **no existe como identificador**: es la W_eff que vive en `MonitorService` | nombre conceptual, v21 |
| **W_COCO** | la representación propia de COCO, que se recalcula cuando se mueve Δ | DEFS §OP (v21) | `services/coco.py` (en comentarios y en `D_vertical`), `services/landscape_engine.py:659` | nombre conceptual con huella en el código |
| **W_calibrate** | la W sobre la que corre `calibrate` cuando se declara el umbral | DEFS §OP (v21) | **no existe como identificador**: `services/calibrate.py` recibe una W y la ata a su `w_sha` | nombre conceptual, v21 |
| **la W de cada rebuild** | la W que nace en un rebuild; se distingue **por su `w_sha`**, no por su nombre | DEFS §OP; §N (el par nombre–fecha) | `services/w_version.py` (el sha), `services/corpus_service.py:235` (`w_sha`) | vigente; **es la que vuelve ambigua cualquier "W" sin fecha** |

**Regla de lectura para la pasada del paper:** si la frase habla del corpus, es **W**; si habla de
lo que la dinámica recorre, es **W_eff**; si compara dos estados del campo, es **W_λ**; si dice de
quién es la representación, es **W_Monitor**, **W_COCO** o **W_calibrate**; y si identifica una
corrida, es **el `w_sha`**.

## 2. Los Δ_r — tres objetos, dos dueños

| nombre | una frase | dónde se define | en el código | estado |
|---|---|---|---|---|
| **Δ_r** (familia) | el acumulador de lo metabolizado por el campo: lo que queda como deformación | DEFS §9 y §OP | el docstring de `services/monitor_service.py` lo explica entero | vigente como **nombre de familia** |
| **Δ_r_pares** | el Δ_r de **Monitor**: los pares declarados activos que la relajación expulsa **en todas las fases** de la órbita | DEFS §OP (v21) y §214 (la definición que reencuadra D3) | `services/monitor_service.py`; los pares salen de `landscape_engine.pares_por_orbita` | vigente; es el que entra a W_eff |
| **Δ_r_compresiones** | el Δ_r de **COCO**, sobre su propia representación: `Δ_r_compresiones ← α · Δ_r_compresiones` | DEFS §12 y §OP (v21) | `services/coco.py` (líneas 27–28, 64, 293–297) | vigente; **COCO no toca el Δ_r de Monitor** |
| **Δ_r_torsion** | los pares expulsados en **una** fase y sostenidos en la otra; "paridad" ahí es la de la fase, no la de N | DEFS §OP (fila Δ_r_torsion, con la corrección v21) y §N | `services/monitor_service.py` (`n_torsion`, `pares_torsion`); **no entra a W_eff** | vigente, y lo escribe sólo Monitor |

**La traza del rótulo:** los pares ya no se llaman "rejected" sino **expelled**, y el sujeto es la
relajación (delamor, 12 nov). Las claves del código (`_rejected_pairs`, `n_rejected_pairs`) **se
conservan** como nombres del código, y el paper lo dice. Fuente: DEFS §N, bloque v21.

## 3. Las medidas

| objeto | una frase | dónde se define | en el código | estado |
|---|---|---|---|---|
| **N_eff** | la diversidad efectiva del landscape: `1 / Σ mᵢ²` sobre masas de cuenca | DEFS §11 y §OP | `services/landscape_engine.py`, `count_attractors` / `_count_attractors` (devuelve N_eff por órbita, `float`, desde `dabd1ed`) | vigente |
| **N_eff Simpson** | el estimador insesgado que va **al lado** del plug-in, y **no regula** | DEFS §OP (v21) | `services/coco.py` (`n_eff_simpson`, `A_current_simpson`, con su causa) | vigente |
| **N_eff^vertical, D_vertical** | la diversidad respecto del **presente vertical**, sobre W, W_Monitor o W_COCO | DEFS §OP (v21) | `services/landscape_engine.py:659`, `services/coco.py:814` | vigente |
| **D_ckm** | `1 − ln N_eff / ln N_eff0`: el cambio relativo de la diversidad | DEFS §10 y §OP | `services/landscape_engine.py`; lo anterior quedó como `deprecated_d_ckm` | vigente desde la v15 (5 oct, `dabd1ed`) |
| **A, A0** | el conteo de atractores de antes de N_eff | DEFS §OP (fila "Atractores") | `deprecated_d_ckm` en `landscape_engine.py` y `calibrate.py` | **anterior**; se conserva como traza |
| **D_masa_cuencas** | la misma forma de D_ckm sobre masas de cuenca, en el panel | DEFS §OP | `services/landscape_engine.py`, `d_masa_cuencas`; `services/monitor_service.py` lo emite | vigente |
| **T(W)** / **`frac_neg`** | la fracción de la energía de acoplamiento que está en tensión. **Son el mismo objeto con dos nombres** | DEFS §OP (v21, y CRITERIOS D.2); la fórmula, en `docs/CRITERIOS_diversidad_formulacion_v1.md:423` | **no existe como identificador**: `frac_neg` no está en `services/` ni en `iap_chatroom/` (medido el 13 nov por el generador). En drivers hay `frac_negativos` y `observed_frac_negative_undirected`, que son otros nombres | declarado, **no implementado en `services/`** |
| **ε** | la tolerancia de la regla de empate: `2·N·u·max_i Σ_j \|W_ij\|` | DEFS §4 (v21) y §OP | `services/landscape_engine.py`, `epsilon_empate` (lo usan `calibrate`, `ckm_trust_rule`, `ckm_landscape_config`) | vigente desde el 6 nov |
| **margen, `se_para`** | margen = D_ckm(λ=1) − D_ckm(λ=0) sobre W_λ; se para **si y sólo si** N_eff(W) > F(N) | DEFS §OP (v21); paper §4.3.1–§4.3.2 | los drivers del margen en `experiments/` | vigente; `se_para` reemplaza a "separa" (delamor, 4 nov) |
| **F(N)** | el N_eff del extremo colapsado bajo la medida de referencia; F(20) = 2,612244 | DEFS §OP (v21); paper §4.3.1 y §6.5 | demostrado por enumeración; los drivers, en `experiments/` | vigente |
| **κ** | la masa de las órbitas autoconjugadas {σ, −σ}; da la cota de N_eff | DEFS §OP (v21); paper §4.3.1 | — | vigente |
| **c(S), r** | la cohesión del estado con W, y su versión relativa al peso medio | DEFS §3 y §OP | `services/` | vigente |
| **coercividad** | el gradiente de resistencia al cruce de una frontera entre clusters | DEFS §14 y §OP (`cluster_frontier_density`) | `services/`; **un cluster de un nodo da intra = 0 y se lee como poroso** (anotado) | vigente, con esa salvedad |
| **UNKNOWN** | la ausencia de medición: es estado **del que observa**, no un grado de la escala | DEFS §OP (v15) | `services/` | vigente |
| **"no medido"** | lo mismo, en la suite: un skip con su motivo fechado. Un skip **no borra** lo que ese test midió antes | DEFS (v21) y `readme/CONVENTIONS.md` | `tests/test_seleccionar_contra_la_relajacion.py:101` | vigente desde el texto 31 v2 |

## 4. Los participantes del instrumento

| objeto | una frase | dónde | estado |
|---|---|---|---|
| **Monitor** (`MonitorService`) | el que mide y emite el panel; dueño de Δ_r_pares y Δ_r_torsion | `services/monitor_service.py` | vigente |
| **COCO** | el **regulador** colectivo: comprime su propia representación | `services/coco.py`; DEFS §12 | vigente. **"thermostat" es el nombre anterior**, sigue en el código (incluido el parámetro `thermostat=`) y no se usa en texto nuevo |
| **calibrate** | el que declara el umbral: MEASURED si lo mide, DECLARED con su causa si no | `services/calibrate.py`; DEFS §OP | vigente |
| **Gatekeeper** | un **juez** que dicta válida / no válida con fundamentos: no abre ni admite | `services/gatekeeper_c1.py`; DEFS §N | vigente; el nombre engaña y está declarado |
| **Firma_CKM** | la firma de una medición | `services/firma_ckm.py`; `iap_chatroom/ckm_monitor.py` la llama | vigente, corre **sólo a pedido** |
| **la regla TRUST del CKM** | que ninguna decisión pase por campo sin serlo; donde el dato no decide, que se vea quién decidió | `services/ckm_trust_rule.py`; `registers/REG_regla_ckm_trust_v1.md` | I1–I5 **propuestos** |
| **CKMlandscapeConfig** | la config del landscape; no lee W, recibe el sha | `services/ckm_landscape_config.py` | vigente |
| **el presente vertical** | el presente del corpus leído de una vez, no por acumulación | DEFS (v21); `presente_vertical` en `coco.py`, `monitor_service.py`, `landscape_engine.py` | vigente |
| **el segmento** | la unidad de tiempo del Monitor sobre la que se cierran los contadores | DEFS; `services/monitor_service.py`, `services/ckm_landscape_config.py` | vigente |
| **el oneshot** | una carpeta por corrida: nueva siempre, y copiada a `process/` al terminar | `iap_chatroom/run_dir.py` | vigente desde el 11 nov |

## 5. Lo archivado, lo renombrado y lo que no está donde se lo busca

| objeto | qué pasó | dónde está hoy |
|---|---|---|
| **FabricationService** | salió de `services/` el 5 oct (`f8e0783`); se conserva como testigo de una pérdida de memoria, y se reescribe sobre la base de MonitorService | `process/fabrication_service.py`. **La DEFS v21 sigue citándolo en `services/`** (lo encontró el verificador de rutas hoy) |
| **`analytics.py`** | vive sólo offline; sus clusters **no** son stances | DEFS §OP, "Distinciones que no viajan" |
| **CKMGraph** | no está en `services/` | — |
| **`deprecated_d_ckm`** | la D_ckm anterior a la v15 | `services/landscape_engine.py`, `services/calibrate.py` |
| **OPERADOR_STOP_COCO / "operadorstop"** | nombres históricos del operador de compresión de COCO | DEFS §N |
| **`MonitorService.stop_signal`** | **otro objeto**, no el operador. Marcado UNKNOWN en la DEFS | `services/monitor_service.py`; DEFS §N |
| **`preservar_estado()`** | el mecanismo de "nada se pisa" | dentro de un driver: `iap_chatroom/tests/test_caso_serie2_caso0.py:499`, que la suite no ve |
| **"thermostat"** | el nombre anterior de COCO; sigue como identificador en el código | `services/`; la regla de no usarlo en texto nuevo, en el proyecto |
| **"agregar un nodo"** | **Babel**: puede ser *activar* (en σ) o *incorporar* (N ± 1) | DEFS §N |

## 6. Lo que este borrador no cubre, y por qué (M.M.)

- **No verifiqué la DEFS v21 pasaje por pasaje.** Leí §OP y §N con sus bloques v21, el índice de
  secciones, y el código de cada identificador. Las secciones §1–§20 las cito por número, sin
  releerlas enteras.
- **No decidí ningún estado "abandonado".** Eso es de delamor (E1/E6). Donde no hay decisión
  escrita, la fila dice dónde está el objeto, no que esté abandonado.
- **Las fórmulas no están acá.** Están en la DEFS, y cada fila dice en qué sección.
- **Una fila de la tabla 3 estaba mal, y la encontró el mecanismo el mismo día.** La fila de
  **T(W) / \`frac_neg\`** decía *"el panel lo emite como \`frac_neg\`"*, y **\`frac_neg\` no está en
  \`services/\` ni en \`iap_chatroom/\`**: está como fórmula en
  \`docs/CRITERIOS_diversidad_formulacion_v1.md:423\` y en la DEFS §OP. Lo que hay en el código son
  otros nombres, en drivers (\`frac_negativos\`, \`observed_frac_negative_undirected\`). La fila quedó
  corregida arriba, y queda dicho acá: **la escribí a mano y la desmintió la columna medida** del
  generador (\`tools/mecanismo/generar_listados.py --medir\`). Es la prueba de generación de textos
  que pidió delamor el 13 nov, dando su primer resultado.
- **Las FICHAS del 6 oct** (`docs/opus/FICHAS_elementos_ckm_v1_copia_06oct2026.md`) las miré como
  forma posible, y **no las usé**: su plantilla (a quién sirve, origen, definición, qué hace,
  régimen, ubicación, si el nombre dice lo que hace) tiene siete campos por elemento, y seis de los
  siete ya están en la DEFS. Copiarlos acá sería repetir la fuente, que es justo lo que delamor
  pidió no hacer. **Lo que sí tomé de las FICHAS es una sola columna: "si el nombre dice lo que
  hace"** — y es la que generó la tabla 5 (Gatekeeper, thermostat, stop_signal, "agregar un nodo").
