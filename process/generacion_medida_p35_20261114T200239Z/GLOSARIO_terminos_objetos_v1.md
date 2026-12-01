# Glosario de términos y objetos — primer borrador

<!-- GENERADO de fuente/objetos.toml por tools/mecanismo/generar_listados.py. No se edita a mano. -->

<!-- A MANO: el encabezado con la fecha, el commit, la declaración de borrador y la regla de lectura. La fuente no los lleva. -->

## 1. Las W — siete objetos con el mismo nombre

| nombre | una frase | dónde se define | en el código | nota | estado |
|---|---|---|---|---|---|
| **W** (W_pos) | la matriz de co-ocurrencia normalizada del corpus; el "suelo" simétrico | DEFS §1 y §OP (fila `W_ij`) | `services/corpus_service.py` existe · `build_first_W` en iap_chatroom/ckm_monitor.py, services/corpus_service.py · `w_sha` en iap_chatroom/ckm_monitor.py, services/calibrate.py, services/ckm_landscape_config.py, services/ckm_trust_rule.py, services/coco.py, services/corpus_service.py, services/firma_ckm.py, services/monitor_service.py · `services/w_version.py` existe | `services/corpus_service.py` la construye (`build_first_W`); su identidad es el `w_sha` (`services/w_version.py`) | vigente |
| **W_eff** | W más la deformación acumulada: lo que la dinámica ve de verdad | DEFS §9 | `services/monitor_service.py` existe · `_combine_W_Delta` en services/landscape_engine.py, services/monitor_service.py · `W_eff` en services/coco.py, services/landscape_engine.py, services/monitor_service.py · `services/coco.py` existe | `services/monitor_service.py`, `_combine_W_Delta` (recibe Δ_r, nunca Δ_r_torsion); se usa como parámetro `W_eff` en `services/coco.py` | vigente |
| **W_λ** | el camino entre dos W, parametrizado por λ ∈ [0,1]; sobre él se mide el margen y `se_para` | DEFS §OP (fila "margen, `se_para`"); paper §4.3.2 | `experiments/margen_exacto_14W.py` existe · `epsilon_del_empate_16W.py` en experiments/epsilon_del_empate_16W.py | **no existe como identificador**: es el camino que arman los drivers del margen (`experiments/margen_exacto_14W.py`, `epsilon_del_empate_16W.py`) | nombre del modelo |
| **W_Monitor** | la representación de W que mantiene Monitor | DEFS §OP (v21) y Modelo Conceptual v21 | `MonitorService` en iap_chatroom/ckm_monitor.py, services/coco.py, services/corpus_service.py, services/landscape_engine.py, services/monitor_service.py, services/node_extractor.py | **no existe como identificador**: es la W_eff que vive en `MonitorService` | nombre conceptual, v21 |
| **W_COCO** | la representación propia de COCO, que se recalcula cuando se mueve Δ | DEFS §OP (v21) | `services/coco.py` existe · `D_vertical` en services/coco.py | `services/coco.py` (en comentarios y en `D_vertical`), `services/landscape_engine.py:659` | nombre conceptual con huella en el código |
| **W_calibrate** | la W sobre la que corre `calibrate` cuando se declara el umbral | DEFS §OP (v21) | `services/calibrate.py` existe · `w_sha` en iap_chatroom/ckm_monitor.py, services/calibrate.py, services/ckm_landscape_config.py, services/ckm_trust_rule.py, services/coco.py, services/corpus_service.py, services/firma_ckm.py, services/monitor_service.py | **no existe como identificador**: `services/calibrate.py` recibe una W y la ata a su `w_sha` | nombre conceptual, v21 |
| **la W de cada rebuild** | la W que nace en un rebuild; se distingue **por su `w_sha`**, no por su nombre | DEFS §OP; §N (el par nombre–fecha) | `services/w_version.py` existe · `w_sha` en iap_chatroom/ckm_monitor.py, services/calibrate.py, services/ckm_landscape_config.py, services/ckm_trust_rule.py, services/coco.py, services/corpus_service.py, services/firma_ckm.py, services/monitor_service.py | `services/w_version.py` (el sha), `services/corpus_service.py:235` (`w_sha`) | vigente; **es la que vuelve ambigua cualquier "W" sin fecha** |

## 2. Los Δ_r — tres objetos, dos dueños

| nombre | una frase | dónde se define | en el código | nota | estado |
|---|---|---|---|---|---|
| **Δ_r** (familia) | el acumulador de lo metabolizado por el campo: lo que queda como deformación | DEFS §9 y §OP | `services/monitor_service.py` existe | el docstring de `services/monitor_service.py` lo explica entero | vigente como **nombre de familia** |
| **Δ_r_pares** | el Δ_r de **Monitor**: los pares declarados activos que la relajación expulsa **en todas las fases** de la órbita | DEFS §OP (v21) y §214 (la definición que reencuadra D3) | `services/monitor_service.py` existe · `landscape_engine.pares_por_orbita` en services/monitor_service.py | `services/monitor_service.py`; los pares salen de `landscape_engine.pares_por_orbita` | vigente; es el que entra a W_eff |
| **Δ_r_compresiones** | el Δ_r de **COCO**, sobre su propia representación: `Δ_r_compresiones ← α · Δ_r_compresiones` | DEFS §12 y §OP (v21) | `services/coco.py` existe | `services/coco.py` (líneas 27–28, 64, 293–297) | vigente; **COCO no toca el Δ_r de Monitor** |
| **Δ_r_torsion** | los pares expulsados en **una** fase y sostenidos en la otra; "paridad" ahí es la de la fase, no la de N | DEFS §OP (fila Δ_r_torsion, con la corrección v21) y §N | `services/monitor_service.py` existe · `n_torsion` en services/monitor_service.py · `pares_torsion` en services/monitor_service.py | `services/monitor_service.py` (`n_torsion`, `pares_torsion`); **no entra a W_eff** | vigente, y lo escribe sólo Monitor |

## 3. Las medidas

| objeto | una frase | dónde se define | en el código | nota | estado |
|---|---|---|---|---|---|
| **N_eff** | la diversidad efectiva del landscape: `1 / Σ mᵢ²` sobre masas de cuenca | DEFS §11 y §OP | `services/landscape_engine.py` existe · `count_attractors` en services/calibrate.py, services/ckm_landscape_config.py, services/coco.py, services/landscape_engine.py, services/monitor_service.py · `_count_attractors` en services/coco.py, services/landscape_engine.py, services/monitor_service.py · `float` en iap_chatroom/autonomous_device.py, iap_chatroom/channel.py, iap_chatroom/ckm_monitor.py, iap_chatroom/local_criterion.py, iap_chatroom/mcp_server.py, services/analytics.py, services/behavior_graph.py, services/calibrate.py, services/ckm_landscape_config.py, services/ckm_trust_rule.py, services/cluster_frontier_density.py, services/coco.py, services/corpus_service.py, services/firma_ckm.py, services/gatekeeper_c1.py, services/landscape_engine.py, services/monitor_service.py, services/node_extractor.py, services/w_version.py | `services/landscape_engine.py`, `count_attractors` / `_count_attractors` (devuelve N_eff por órbita, `float`, desde `dabd1ed`) | vigente |
| **N_eff Simpson** | el estimador insesgado que va **al lado** del plug-in, y **no regula** | DEFS §OP (v21) | `services/coco.py` existe · `n_eff_simpson` en services/coco.py, services/landscape_engine.py, services/monitor_service.py · `A_current_simpson` en services/coco.py, services/monitor_service.py | `services/coco.py` (`n_eff_simpson`, `A_current_simpson`, con su causa) | vigente |
| **N_eff^vertical, D_vertical** | la diversidad respecto del **presente vertical**, sobre W, W_Monitor o W_COCO | DEFS §OP (v21) | **nada medible declarado** | `services/landscape_engine.py:659`, `services/coco.py:814` | vigente |
| **D_ckm** | `1 − ln N_eff / ln N_eff0`: el cambio relativo de la diversidad | DEFS §10 y §OP | `services/landscape_engine.py` existe · `deprecated_d_ckm` en services/calibrate.py, services/landscape_engine.py | `services/landscape_engine.py`; lo anterior quedó como `deprecated_d_ckm` | vigente desde la v15 (5 oct, `dabd1ed`) |
| **A, A0** | el conteo de atractores de antes de N_eff | DEFS §OP (fila "Atractores") | `deprecated_d_ckm` en services/calibrate.py, services/landscape_engine.py · `landscape_engine.py` en process/condiciones_paper_freeze_20261015/services/landscape_engine.py, services/landscape_engine.py · `calibrate.py` en services/calibrate.py | `deprecated_d_ckm` en `landscape_engine.py` y `calibrate.py` | **anterior**; se conserva como traza |
| **D_masa_cuencas** | la misma forma de D_ckm sobre masas de cuenca, en el panel | DEFS §OP | `services/landscape_engine.py` existe · `d_masa_cuencas` en services/landscape_engine.py, services/monitor_service.py · `services/monitor_service.py` existe | `services/landscape_engine.py`, `d_masa_cuencas`; `services/monitor_service.py` lo emite | vigente |
| **T(W)** / **`frac_neg`** | la fracción de la energía de acoplamiento que está en tensión. **Son el mismo objeto con dos nombres** | DEFS §OP (v21, y CRITERIOS D.2); la fórmula, en `docs/CRITERIOS_diversidad_formulacion_v1.md:423` | `frac_neg` **no aparece** · `services/` en iap_chatroom/ckm_monitor.py, iap_chatroom/local_criterion.py, iap_chatroom/mcp_server.py, services/ckm_trust_rule.py, services/coco.py, services/monitor_service.py · `iap_chatroom/` en iap_chatroom/autonomous_device.py, iap_chatroom/ckm_monitor.py, iap_chatroom/groq_research_agent.py, iap_chatroom/mcp_server.py, iap_chatroom/providers/registry.py, iap_chatroom/run_dir.py, iap_chatroom/server.py, iap_chatroom/startup.py, services/ckm_landscape_config.py, services/ckm_trust_rule.py, services/coco.py, services/corpus_service.py · `frac_negativos` **no aparece** · `observed_frac_negative_undirected` **no aparece** | **no existe como identificador**: `frac_neg` no está en `services/` ni en `iap_chatroom/` (medido el 13 nov por el generador). En drivers hay `frac_negativos` y `observed_frac_negative_undirected`, que son otros nombres | declarado, **no implementado en `services/`** |
| **ε** | la tolerancia de la regla de empate: `2·N·u·max_i Σ_j \|W_ij\|` | DEFS §4 (v21) y §OP | `services/landscape_engine.py` existe · `epsilon_empate` en services/calibrate.py, services/ckm_landscape_config.py, services/ckm_trust_rule.py, services/landscape_engine.py · `calibrate` en iap_chatroom/ckm_monitor.py, iap_chatroom/run_dir.py, iap_chatroom/server.py, services/calibrate.py, services/ckm_landscape_config.py, services/ckm_trust_rule.py, services/corpus_service.py, services/landscape_engine.py, services/monitor_service.py · `ckm_trust_rule` en iap_chatroom/local_criterion.py, services/ckm_trust_rule.py, services/monitor_service.py · `ckm_landscape_config` en iap_chatroom/ckm_monitor.py, services/calibrate.py, services/ckm_landscape_config.py, services/monitor_service.py | `services/landscape_engine.py`, `epsilon_empate` (lo usan `calibrate`, `ckm_trust_rule`, `ckm_landscape_config`) | vigente desde el 6 nov |
| **margen, `se_para`** | margen = D_ckm(λ=1) − D_ckm(λ=0) sobre W_λ; se para **si y sólo si** N_eff(W) > F(N) | DEFS §OP (v21); paper §4.3.1–§4.3.2 | `experiments/` en iap_chatroom/mcp_server.py, iap_chatroom/run_dir.py, iap_chatroom/startup.py, services/analytics.py, services/calibrate.py, services/coco.py, services/landscape_engine.py, services/monitor_service.py | los drivers del margen en `experiments/` | vigente; `se_para` reemplaza a "separa" (delamor, 4 nov) |
| **F(N)** | el N_eff del extremo colapsado bajo la medida de referencia; F(20) = 2,612244 | DEFS §OP (v21); paper §4.3.1 y §6.5 | `experiments/` en iap_chatroom/mcp_server.py, iap_chatroom/run_dir.py, iap_chatroom/startup.py, services/analytics.py, services/calibrate.py, services/coco.py, services/landscape_engine.py, services/monitor_service.py | demostrado por enumeración; los drivers, en `experiments/` | vigente |
| **κ** | la masa de las órbitas autoconjugadas {σ, −σ}; da la cota de N_eff | DEFS §OP (v21); paper §4.3.1 | **nada medible declarado** | — | vigente |
| **c(S), r** | la cohesión del estado con W, y su versión relativa al peso medio | DEFS §3 y §OP | `services/` en iap_chatroom/ckm_monitor.py, iap_chatroom/local_criterion.py, iap_chatroom/mcp_server.py, services/ckm_trust_rule.py, services/coco.py, services/monitor_service.py | `services/` | vigente |
| **coercividad** | el gradiente de resistencia al cruce de una frontera entre clusters | DEFS §14 y §OP (`cluster_frontier_density`) | `services/` en iap_chatroom/ckm_monitor.py, iap_chatroom/local_criterion.py, iap_chatroom/mcp_server.py, services/ckm_trust_rule.py, services/coco.py, services/monitor_service.py | `services/`; **un cluster de un nodo da intra = 0 y se lee como poroso** (anotado) | vigente, con esa salvedad |
| **UNKNOWN** | la ausencia de medición: es estado **del que observa**, no un grado de la escala | DEFS §OP (v15) | `services/` en iap_chatroom/ckm_monitor.py, iap_chatroom/local_criterion.py, iap_chatroom/mcp_server.py, services/ckm_trust_rule.py, services/coco.py, services/monitor_service.py | `services/` | vigente |
| **"no medido"** | lo mismo, en la suite: un skip con su motivo fechado. Un skip **no borra** lo que ese test midió antes | DEFS (v21) y `readme/CONVENTIONS.md` | **nada medible declarado** | `tests/test_seleccionar_contra_la_relajacion.py:101` | vigente desde el texto 31 v2 |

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
| **landscape_engine** | un solo engine, compartido: Monitor y COCO relajan por él, y los tres (Monitor, COCO, `calibrate`) muestrean y estiman con sus funciones. Es un componente, no un servicio (FICHAS, 6 oct: "es biblioteca") | `services/landscape_engine.py`; paper v41.7 §4.2.3 | vigente |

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

## 6. Términos del trabajo — no son objetos del instrumento

| término | una frase | dónde | estado |
|---|---|---|---|
| **sesión** | Babel, cinco acepciones: la ventana de uso, la conversación, el contexto de una instancia, el entorno de cómputo y el identificador técnico (`Claude-Session`, el Codespace). Sin la acepción dicha, no se entiende | `docs/opus/WORKFLOW_TRUST_v1.md` §9, punto 14 | vigente, Babel declarado (13 nov) |
| **la regla TRUST** | general hasta cierto punto; se instancia en cada caso | `docs/opus/WORKFLOW_TRUST_v1.md` §1 | vigente (13 nov) |

<!-- A MANO: la sección final de qué no cubre este listado (M.M.). La fuente no la lleva. -->
