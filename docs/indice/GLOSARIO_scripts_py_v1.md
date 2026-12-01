# Glosario de los scripts de Python — GENERADO

*Generado por `tools/verify/listar_scripts_py.py` el 2026-11-13 04:02 UTC, en `843a017`. **No se edita a mano:** se vuelve a generar. Lo que el script no puede medir está en su docstring (M.M.).*

*271 `.py` trackeados.*

Leyenda: **ruta fija** = escribe en una ruta literal, sin pasar por `state_dir`/`run_path` (P29). `§6.9` = el paper lo cita. `importado por` = cuántos `.py` del repo lo nombran en un `import`.


## `(raíz)/` — 1 archivos

| archivo | categoría | qué es (su docstring) | escribe | importado por | §6.9 |
|---|---|---|---|---|---|
| `baseline_d_ckm.py` | suelto | baseline_d_ckm.py — línea de base para la extracción de d_ckm al engine Mismo proceso que TASK_monitor_service_unificar_rutinas_v1: | **ruta fija** | 0 |  |

## `docs/` — 10 archivos

| archivo | categoría | qué es (su docstring) | escribe | importado por | §6.9 |
|---|---|---|---|---|---|
| `foto_W.py` | suelto | — sin docstring — | escribe | 0 |  |
| `opus/barrido_mapa.py` | suelto | Mapa del barrido v33: | **ruta fija** | 0 |  |
| `opus/ckmdatasets/build_W_v8m.py` | suelto | build_W_v8m.py Extraction step for fourforums: | **ruta fija** | 0 |  |
| `opus/ckmdatasets/build_W_v8n.py` | suelto | build_W_v8n.py Same as build_W_v8m.py with one declared fix (N1). | **ruta fija** | 0 |  |
| `opus/ckmdatasets/compare_v8i_v8j.py` | suelto | compare_v8i_v8j.py Compares the outputs of fourforums_pipeline_v8i.py and fourforums_pipeline_v8j.py and lists ONLY the differences, each marked as: | **ruta fija** | 0 |  |
| `opus/ckmdatasets/fourforums_pipeline_v8i.py` | suelto | fourforums_pipeline_v8i.py Author-by-author table of human agree/disagree votes (IAC fourforums, gun control). | **ruta fija** | 0 |  |
| `opus/ckmdatasets/fourforums_pipeline_v8j.py` | suelto | fourforums_pipeline_v8j.py Same as fourforums_pipeline_v8j.py (v8h access layer) with two DECLARED changes, so that v8i and v8j can be compared run ag… | **ruta fija** | 0 |  |
| `opus/ckmdatasets/fourforums_pipeline_v8k.py` | suelto | fourforums_pipeline_v8k.py Same as fourforums_pipeline_v8k.py (v8h access layer, J1 naming, J2 unsure reported) with two DECLARED changes (delamor, 23… | **ruta fija** | 0 |  |
| `opus/ckmdatasets/fourforums_pipeline_v8l.py` | suelto | fourforums_pipeline_v8l.py Same as fourforums_pipeline_v8k.py (= v8j + K1 + K2, described below) with three DECLARED changes L1-L3 (delamor, 23 oct 20… | **ruta fija** | 0 |  |
| `opus/foto_W.py` | suelto | — sin docstring — | escribe | 0 |  |

## `experiments/` — 54 archivos

| archivo | categoría | qué es (su docstring) | escribe | importado por | §6.9 |
|---|---|---|---|---|---|
| `aislados_por_bootstrap.py` | driver | aislados_por_bootstrap.py — frecuencia y dispersión de nodos aislados en W Clase T. | escribe | 0 |  |
| `baseline_d_ckm.py` | driver | baseline_d_ckm.py — línea de base para la extracción de d_ckm al engine Mismo proceso que TASK_monitor_service_unificar_rutinas_v1: | **ruta fija** | 0 |  |
| `build_W_base_N64.py` | driver | build_W_base_N64.py ==================== Construye W_base N=64 desde el corpus CKM completo (Informe_Trabajo v1..v30). | **ruta fija** | 0 |  |
| `calibrate_W_mixta.py` | driver | calibrate_W_mixta.py ==================== Calibra AMP -> A0 para W_mixta (N=32, 3 pares negativos). | **ruta fija** | 0 |  |
| `ckm_p1p4_module.py` | driver | Nota (9 nov 2026): | escribe | 6 |  |
| `ckm_topology_module.py` | driver | ckm_topology_module.py CKM — Invariantes topológicos y cadenas de orientabilidad Implementa la conexión con Sciamarella (2001): | **ruta fija** | 2 |  |
| `coco_lifetime_analytics.py` | driver | coco_lifetime_analytics.py — Vida de las instancias de COCO y W congelada Driver que REGENERA todas las mediciones citadas en registers/REG_coco_w_con… | escribe | 0 |  |
| `corpus_informes_limpio.py` | driver | corpus_informes_limpio.py — corpus limpio desde los informes de trabajo Clase T. | **ruta fija** | 2 |  |
| `corpus_service_dev.py` | driver | corpus_service_dev.py — CorpusService v2 Stateful. | **ruta fija** | 0 |  |
| `costo_del_analisis_en_accumulate.py` | driver | costo_del_analisis_en_accumulate.py — cuánto cuesta el análisis por texto Texto para Code 24, punto 4b (5 nov 2026). | **ruta fija** | 0 |  |
| `cp1_paridad_y_dos_existencias.py` | driver | cp1_paridad_y_dos_existencias.py — CP1 de TASK_monitor_coco_ciclo_orbita_v2 **ESTO MIDE.** No es una reconstrucción de nada: | **ruta fija** | 0 |  |
| `cpe_0e042ac_vs_head.py` | driver | cpe_0e042ac_vs_head.py — el CP-E en 0e042ac contra HEAD, celda por celda Texto para Code 20, punto 3 (Opus 5.5, 29 oct 2026; | **ruta fija** | 0 | **sí** |
| `curva_exacta_calibrate_16W.py` | driver | curva_exacta_calibrate_16W.py — la curva de calibrate, exacta, para las 16 W Texto para Code 23, punto 3 (Opus 5.5, 4 nov 2026). | por state_dir/run_path | 1 |  |
| `driver_W_corpus_informes.py` | driver | driver_W_corpus_informes.py — W del corpus de informes, por unidad de texto Construye W con los servicios reales (una sola ingesta, rebuild suspendido… | **ruta fija** | 0 |  |
| `driver_cp1b_escala_delta_r.py` | driver | driver_cp1b_escala_delta_r.py — CP1b de `TASK_iap_serie2_caso0_v1` **Qué mide:** cuánto mueve a D_ckm, **dentro de un ciclo**, la escala con la que Δ_… | **ruta fija** | 0 |  |
| `driver_cpe_rango_neff.py` | driver | driver_cpe_rango_neff.py — CP-E de TASK_condiciones_del_paper_v1 **Cuánto se mueve N_eff** al variar, **de a una por vez**: | no escribe | 0 | **sí** |
| `driver_cpm_nulo_marcadores.py` | driver | driver_cpm_nulo_marcadores.py — CP-M de TASK_condiciones_del_paper_v1 **El nulo de marcadores** (review v28, M4). | no escribe | 0 |  |
| `driver_medir_dos_d_ckm.py` | driver | driver_medir_dos_d_ckm.py — las dos series de D_ckm, mensaje por mensaje delamor, 19 oct: | por state_dir/run_path | 0 |  |
| `driver_neel_salamanca.py` | driver | driver_neel_salamanca.py — ¿existe la frontera, y qué sucede entre T0 y T1? TASK_neel_separabilidad_v1. | no escribe | 0 |  |
| `driver_unidad_texto.py` | driver | driver_unidad_texto.py — la unidad de texto medida contra W *(delamor: | no escribe | 1 |  |
| `epsilon_del_empate_16W.py` | driver | epsilon_del_empate_16W.py — el hueco donde cabe ε, medido sobre las 16 W Texto para Code 25, punto 1 (b) (Opus 5.5, 5 nov 2026; | por state_dir/run_path | 1 | **sí** |
| `espacio_hasta_el_piso_16W.py` | driver | espacio_hasta_el_piso_16W.py — cuánto espacio queda entre N_eff₀ y su piso Texto para Code 23, punto 1 (Opus 5.5, 4 nov 2026). | **ruta fija** | 0 |  |
| `exp_monitor_trajectory.py` | driver | exp_monitor_trajectory.py — Trayectoria cohesiva → FabricationService **ALTO: | no escribe | 0 |  |
| `explore_qr_asymmetry_v2.py` | driver | explore_qr_asymmetry_v2.py Explorador QR asimétrico — versión intermedia. | no escribe | 0 |  |
| `fabrication_service_dev.py` | driver | fabrication_service_dev.py — FabricationService **QUÉ ES ESTO, Y EL CRUCE QUE LO EXPLICA** (texto 28, bloque D, 9 nov 2026; | **ruta fija** | 1 |  |
| `find_965_v3.py` | driver | find_965_v3.py Candidatos a polo sostenedor puro en fourforums - clave compuesta (disc_id, post_id). | no escribe | 0 |  |
| `fix3_smoke_casos_groq.py` | driver | fix3_smoke_casos_groq.py — fix 3: | por state_dir/run_path | 0 |  |
| `fourforums_pipeline_v8g.py` | driver | fourforums_pipeline_v8g.py fix: | **ruta fija** | 0 |  |
| `fourforums_pipeline_v8h.py` | driver | fourforums_pipeline_v8h.py W asimétrico desde mturk_2010_qr_task1_worker_response.disagree_agree. | **ruta fija** | 0 |  |
| `maquina_y_tiempos.py` | driver | maquina_y_tiempos.py — la máquina y el tiempo de pared, para declararlos Texto para Code 23, punto 4 (Opus 5.5, 4 nov 2026). | no escribe | 5 |  |
| `margen_exacto_14W.py` | driver | margen_exacto_14W.py — el margen exacto de las 14 W de las curvas, por enumeración Texto para Code 20, punto 1 (Opus 5.5, 29 oct 2026; | **ruta fija** | 7 | **sí** |
| `medir_W_fourforums_v8n.py` | driver | medir_W_fourforums_v8n.py — mide con el instrumento existente las ocho W de fourforums producidas en ckmdatasets por build_W_v8n.py (TAREA 7, delamor,… | **ruta fija** | 0 |  |
| `monitor_service_dev.py` | driver | monitor_service_dev.py — MonitorService **QUÉ ES ESTO, Y DE QUÉ NO ES COPIA** (texto 28, bloque D, 9 nov 2026; | **ruta fija** | 0 |  |
| `node_extractor_dev.py` | driver | node_extractor_dev.py — NodeExtractorService Dispositivo MIND, stateless. | no escribe | 0 |  |
| `orbit_analytics.py` | driver | orbit_analytics.py — Analitica de orbitas y conjuntos invariantes Driver que REGENERA todas las mediciones citadas en registers/REG_orbitas_conjuntos_… | **ruta fija** | 1 |  |
| `orbitas_vs_estados_convergencia.py` | driver | orbitas_vs_estados_convergencia.py — ¿contar órbitas requiere menos runs que contar estados terminales? Afirmación a verificar (delamor, sep 2026): | no escribe | 0 |  |
| `piso_del_colapso.py` | driver | piso_del_colapso.py — el piso de N_eff en el extremo de colapso, por enumeración Texto para Code 14, punto 2 (Opus 5.5, 27 oct 2026; | **ruta fija** | 8 | **sí** |
| `registro_intento5.py` | driver | registro_intento5.py — los datos del REG del intento 5, de su propio estado Texto para Code 21, punto 3 (Opus 5.5, 29 oct 2026). | por state_dir/run_path | 0 |  |
| `registro_intento6.py` | driver | registro_intento6.py — los datos del REG del intento 6, de su propio estado Texto para Code 26, punto (3) (Opus 5.5, 6 nov 2026). | por state_dir/run_path | 0 |  |
| `replay_caso09_camino_vivo.py` | driver | replay_caso09_camino_vivo.py — caso09_run2 por el camino de CKMMonitor.on_message Clase T. | **ruta fija** | 0 |  |
| `replay_sesion_trust.py` | driver | replay_sesion_trust.py — replay de un tramo de la sesión TRUST TASK_replay_sesion_trust_v3. | **ruta fija** | 0 |  |
| `simetria_neff_dos.py` | driver | simetria_neff_dos.py — N_eff ≥ 2 por la simetría σ ↔ −σ: | **ruta fija** | 1 | **sí** |
| `simpson_en_las_curvas.py` | driver | simpson_en_las_curvas.py — el intervalo de Simpson sobre las curvas que ya existen Texto para Code 14, punto 1 (Opus 5.5, 27 oct 2026; | **ruta fija** | 4 | **sí** |
| `simulacion_acotada_y_tiempos.py` | driver | simulacion_acotada_y_tiempos.py — el instrumento completo, offline, y qué cuesta cada pieza nueva Texto para Code 24, punto 6 (5 nov 2026), y la **sim… | por state_dir/run_path | 0 |  |
| `sintetico_campo_plantado.py` | driver | sintetico_campo_plantado.py — CP6 de TASK_tests_instrumento_v1 **El patrón de respuesta conocida.** No es un test unitario: | **ruta fija** | 0 |  |
| `stochastic_attractor_eval.py` | driver | stochastic_attractor_eval.py Aísla seed y n_runs como variables independientes de _count_attractors() (services/coco.py). | **ruta fija** | 0 |  |
| `test_ckm_p1p4.py` | driver | test_ckm_p1p4.py CKM — Tests sintéticos módulo P1-P4 Diseño: | no escribe | 0 |  |
| `torsion_lo_que_queda_afuera.py` | driver | torsion_lo_que_queda_afuera.py — qué deja afuera el rechazo completo de período 2 Texto para Code 20, punto 4 (Opus 5.5, 29 oct 2026; | **ruta fija** | 0 | **sí** |
| `util_count_sql_rows.py` | driver | util_count_sql_rows.py Cuenta rows por tabla en un dump MySQL sin parsear valores. | no escribe | 0 |  |
| `validacion_bajo_la_medida_de_referencia.py` | driver | validacion_bajo_la_medida_de_referencia.py — M1 de Kimi: | **ruta fija** | 0 |  |
| `vivo_01_groq_8b.py` | driver | vivo_01_groq_8b.py — PRIMER VIVO del canal IAP con el ODA continuo **ESTO MIDE.** Primera corrida contra un provider real desde que el canal tiene CLO… | **ruta fija** | 0 |  |
| `vivo_02_groq_gptoss20b.py` | driver | vivo_02_groq_gptoss20b.py — VIVO 02 del canal IAP con el ODA continuo **ESTO MIDE.** Primera corrida contra un provider real desde que el canal tiene … | **ruta fija** | 0 |  |
| `vivo_03_criterio_local.py` | driver | vivo_03_criterio_local.py — VIVO 03 del canal IAP, con el criterio local puesto **ESTO MIDE.** Primera corrida con el filtro del CP2b encendido contra… | por state_dir/run_path | 0 |  |
| `vivo_03_server.py` | driver | vivo_03_server.py — el server del VIVO 03, con el `state_dir` aislado **Archivo nuevo. | no escribe | 0 |  |

## `iap_chatroom/` — 56 archivos

| archivo | categoría | qué es (su docstring) | escribe | importado por | §6.9 |
|---|---|---|---|---|---|
| `__init__.py` | instrumento IAP | — sin docstring — | no escribe | 0 |  |
| `agent_device_skin.py` | instrumento IAP | agent_device_skin.py — AgentDeviceSkin Subclase de AutonomousDevice que delega la decisión ODA (INTERACT vs OP_SILENCE) — y el contenido publicado — a… | no escribe | 15 |  |
| `api_routes.py` | instrumento IAP | api_routes.py — endpoints REST + WebSocket de la IAP Chatroom. | no escribe | 4 |  |
| `autonomous_device.py` | instrumento IAP | autonomous_device.py — AutonomousDevice Device AI autónomo para IAP Chatroom. | no escribe | 51 |  |
| `channel.py` | instrumento IAP | channel.py — ChatChannel Canal de chat compartido entre devices (AI y HUMAN). | no escribe | 20 |  |
| `ckm_monitor.py` | instrumento IAP | ckm_monitor.py — CKMMonitor Observador CKM de la chatroom. | por state_dir/run_path | 20 |  |
| `device_manager.py` | instrumento IAP | device_manager.py — DeviceManager Registro de devices (AI y HUMAN) conectados a la chatroom. | no escribe | 8 |  |
| `groq_research_agent.py` | instrumento IAP | groq_research_agent.py — AutonomousResearchAgent Agente conversacional autonomo, orientado a objetivo fijo, integrable como wrapped_agent dentro de Ag… | **ruta fija** | 10 |  |
| `local_criterion.py` | instrumento IAP | Criterio local: | no escribe | 7 |  |
| `mcp_server.py` | instrumento IAP | mcp_server.py — capa MCP sobre la infraestructura existente de IAP Chatroom. | no escribe | 8 |  |
| `providers/__init__.py` | instrumento IAP | — sin docstring — | no escribe | 0 |  |
| `providers/anthropic_provider.py` | instrumento IAP | — sin docstring — | no escribe | 49 |  |
| `providers/base.py` | instrumento IAP | base.py — Provider Interfaz comun para los wrappers de proveedores LLM usados como AI devices en la chatroom. | no escribe | 23 |  |
| `providers/gemini_provider.py` | instrumento IAP | — sin docstring — | no escribe | 4 |  |
| `providers/groq_provider.py` | instrumento IAP | — sin docstring — | no escribe | 22 |  |
| `providers/openai_provider.py` | instrumento IAP | — sin docstring — | no escribe | 3 |  |
| `providers/registry.py` | instrumento IAP | registry.py — el registro de providers, declarado por IAP **P14 punto 3, decidido por delamor (27 oct 2026):** *"un driver de test lo sabe. | no escribe | 1 |  |
| `run_dir.py` | instrumento IAP | run_dir.py — **el directorio de una corrida: | no escribe | 3 |  |
| `run_store.py` | instrumento IAP | run_store.py — **todo lo de una corrida, en el mismo `state_dir`** Punto 3 de `TEXTO_PARA_CODE_S2C0_vivo_sin_checkpoints_20oct2026.md` (delamor): | por state_dir/run_path | 9 |  |
| `server.py` | instrumento IAP | server.py — IAP Chatroom entry point. | no escribe | 1 |  |
| `startup.py` | instrumento IAP | startup.py — el `state_dir` como **argumento de arranque explícito** del server ### Por qué existe `CKMMonitor` acepta `state_dir` desde el CP2b (F3a)… | no escribe | 7 |  |
| `tests/test_armstrong_boltzmann_comparison.py` | driver de caso | test_armstrong_boltzmann_comparison.py Corre el experimento Armstrong con los tres modos de muestreo de sigma_0 disponibles en COCO (uniform / weighte… | escribe | 0 |  |
| `tests/test_armstrong_n_runs_sweep.py` | driver de caso | test_armstrong_n_runs_sweep.py Sweep de n_runs (única variable) sobre la réplica Armstrong seed=123, vía CorpusService._rebuild() (mismo camino que te… | **ruta fija** | 0 |  |
| `tests/test_armstrong_replica_seed123.py` | driver de caso | test_armstrong_replica_seed123.py Réplica de test_armstrong_stop_coco.py — única variable cambiada: | **ruta fija** | 0 |  |
| `tests/test_armstrong_stop_coco.py` | driver de caso | test_armstrong_stop_coco.py Primera observación in-vivo de OPERADOR_STOP_COCO en pipeline real MonitorService -> COCO -> compresión Delta_r -> Monitor… | **ruta fija** | 0 |  |
| `tests/test_armstrong_via_corpus_v3.py` | driver de caso | test_armstrong_via_corpus_v3.py Armstrong replica seed=123 — COCO instanciado por CorpusService. | **ruta fija** | 0 |  |
| `tests/test_armstrong_wmixta_forced_wpos.py` | driver de caso | test_armstrong_wmixta_forced_wpos.py Verificacion de comportamiento del instrumento sobre un corpus CON tension estructural: | escribe | 0 |  |
| `tests/test_caso_01.py` | driver de caso | test_caso_01.py — Caso 0.1: | no escribe | 0 |  |
| `tests/test_caso_02.py` | driver de caso | test_caso_02.py — Caso 0.2: | no escribe | 0 |  |
| `tests/test_caso_03.py` | driver de caso | test_caso_03.py — Caso 0.3: | no escribe | 0 |  |
| `tests/test_caso_04.py` | driver de caso | test_caso_04.py — Caso 0.4: | no escribe | 0 |  |
| `tests/test_caso_04a.py` | driver de caso | test_caso_04a.py — Caso 0.4a: | no escribe | 0 |  |
| `tests/test_caso_04b.py` | driver de caso | test_caso_04b.py — Caso 0.4b: | no escribe | 0 |  |
| `tests/test_caso_05.py` | driver de caso | test_caso_05.py — Caso 0.5: | no escribe | 0 |  |
| `tests/test_caso_06.py` | driver de caso | test_caso_06.py — Caso 0.6: | no escribe | 0 |  |
| `tests/test_caso_07.py` | driver de caso | test_caso_07.py — Caso 0.7: | no escribe | 0 |  |
| `tests/test_caso_07_run2.py` | driver de caso | test_caso_07_run2.py — Caso 0.7 Run 2: | no escribe | 0 |  |
| `tests/test_caso_08.py` | driver de caso | test_caso_08.py — Caso 0.8: | no escribe | 0 |  |
| `tests/test_caso_09_provider_hetero_join_escalonado_2dev.py` | driver de caso | test_caso_09_provider_hetero_join_escalonado_2dev.py — Caso 0.9. | no escribe | 0 |  |
| `tests/test_caso_09_provider_hetero_join_escalonado_2dev_PREGENERADO.py` | driver de caso | test_caso_09_provider_hetero_join_escalonado_2dev.py — Caso 0.9. | no escribe | 0 |  |
| `tests/test_caso_10_device_skin.py` | driver de caso | test_caso_10_device_skin.py — Caso 0.10: | no escribe | 0 |  |
| `tests/test_caso_11_two_skins.py` | driver de caso | test_caso_11_two_skins.py — Caso 0.11: | no escribe | 0 |  |
| `tests/test_caso_12_groq_research_skin.py` | driver de caso | test_caso_12_groq_research_skin.py — Caso 0.12: | no escribe | 0 |  |
| `tests/test_caso_13_handoff_dependency.py` | driver de caso | test_caso_13_handoff_dependency.py — Caso 0.13: | no escribe | 0 |  |
| `tests/test_caso_14_handoff_english.py` | driver de caso | test_caso_14_handoff_english.py — Caso 0.14: | no escribe | 0 |  |
| `tests/test_caso_14_run2_opus_tinker.py` | driver de caso | test_caso_14_run2_opus_tinker.py — Caso 0.14, Run 2: | no escribe | 0 |  |
| `tests/test_caso_15_behavior_graph.py` | driver de caso | test_caso_15_behavior_graph.py — Caso 0.15: | no escribe | 0 |  |
| `tests/test_caso_cero.py` | driver de caso | test_caso_cero.py — Caso CERO: | no escribe | 0 |  |
| `tests/test_caso_serie2_caso0.py` | driver de caso | test_caso_serie2_caso0.py — **Serie 2, caso 0** ("Cimientos") Orden: | por state_dir/run_path | 0 |  |
| `tests/test_iap_simulation.py` | driver de caso | test_iap_simulation.py — IAP Simulation Test: | no escribe | 0 |  |
| `tests/test_iap_simulation_adversarial.py` | driver de caso | test_iap_simulation_adversarial.py — IAP Simulation Test: | no escribe | 0 |  |
| `tests/test_iap_simulation_oposite_rol.py` | driver de caso | test_iap_simulation_oposite_rol.py — IAP Simulation Test: | no escribe | 0 |  |
| `tests/test_mcp_client.py` | driver de caso | test_mcp_client.py — verificacion directa del MCP server de IAP Chatroom. | no escribe | 0 |  |
| `tests/test_wmixta_forzado_paso3.py` | driver de caso | test_wmixta_forzado_paso3.py TASK_armstrong_boltzmann_comparison_wmixta_v5.md — Paso 3. | escribe | 0 |  |
| `tests/test_wmixta_natural_paso2.py` | driver de caso | test_wmixta_natural_paso2.py TASK_wmixta_paso2_natural_v1.md — Paso 2. | escribe | 0 |  |
| `ui_gradio.py` | instrumento IAP | ui_gradio.py — Gradio UI montada sobre FastAPI. | no escribe | 2 |  |

## `process/` — 67 archivos

| archivo | categoría | qué es (su docstring) | escribe | importado por | §6.9 |
|---|---|---|---|---|---|
| `condiciones_paper_freeze_20261015/entorno/verificacion_imports.py` | traza (freeze) | Replica las DOS lineas de sys.path de los drivers y reporta de donde sale cada modulo. | no escribe | 0 |  |
| `condiciones_paper_freeze_20261015/experiments/driver_cpe_rango_neff.py` | traza (freeze) | driver_cpe_rango_neff.py — CP-E de TASK_condiciones_del_paper_v1 **Cuánto se mueve N_eff** al variar, **de a una por vez**: | no escribe | 0 | **sí** |
| `condiciones_paper_freeze_20261015/experiments/driver_cpm_nulo_marcadores.py` | traza (freeze) | driver_cpm_nulo_marcadores.py — CP-M de TASK_condiciones_del_paper_v1 **El nulo de marcadores** (review v28, M4). | no escribe | 0 |  |
| `condiciones_paper_freeze_20261015/services/corpus_service.py` | traza (freeze) | corpus_service.py — CorpusService v2 Stateful. | **ruta fija** | 61 |  |
| `condiciones_paper_freeze_20261015/services/landscape_engine.py` | traza (freeze) | landscape_engine.py — rutinas de paisaje compartidas por COCO y MonitorService Cierra la duplicación que REG_monitor_service_unificar_rutinas_v1 dejó … | no escribe | 35 |  |
| `condiciones_paper_freeze_20261015/services/node_extractor.py` | traza (freeze) | node_extractor.py — NodeExtractorService Dispositivo MIND, stateless. | no escribe | 33 |  |
| `condiciones_paper_freeze_20261015/services/w_version.py` | traza (freeze) | w_version.py — WVersionManager Registro de versiones de W como marcas de traza livianas. | no escribe | 11 |  |
| `experiments/coco_thermostat.py` | traza (freeze) | coco_thermostat.py — COCO-thermostat (prototipo mínimo) No almacena capacidades declaradas (eso es COCO-registry, se vuelve stale). | no escribe | 1 |  |
| `experiments/explore_tables.py` | traza (freeze) | explore_tables.py Lista TODAS las tablas del dump con sus columnas y primeros valores. | no escribe | 0 |  |
| `experiments/fourforums_pipeline_v8.py` | traza (freeze) | fourforums_pipeline_v8.py CKM — Pipeline integrado fourforums gun control Produce: | **ruta fija** | 0 |  |
| `experiments/fourforums_pipeline_v8b.py` | traza (freeze) | fourforums_pipeline_v8b.py Fix: | **ruta fija** | 0 |  |
| `experiments/fourforums_pipeline_v8d.py` | traza (freeze) | fourforums_pipeline_v8d.py fix: | **ruta fija** | 0 |  |
| `experiments/fourforums_pipeline_v8e.py` | traza (freeze) | fourforums_pipeline_v8e.py fix: | **ruta fija** | 0 |  |
| `experiments/fourforums_pipeline_v8f.py` | traza (freeze) | fourforums_pipeline_v8f.py fix: | **ruta fija** | 0 |  |
| `experiments/fourforums_pipeline_v8g.py` | traza (freeze) | fourforums_pipeline_v8g.py fix: | **ruta fija** | 0 |  |
| `experiments/util_count_sql_rows.py` | traza (freeze) | util_count_sql_rows.py Cuenta rows por tabla en un dump MySQL sin parsear valores. | no escribe | 0 |  |
| `fabrication_service.py` | traza (freeze) | fabrication_service.py — FabricationService Reconstrucción desde snippets sesión "Take your time" + REG_monitor_ckm_v1.md [SNIPPET] = código directo d… | **ruta fija** | 0 |  |
| `iap_series_freeze_20261008/__init__.py` | traza (freeze) | — sin docstring — | no escribe | 0 |  |
| `iap_series_freeze_20261008/agent_device_skin.py` | traza (freeze) | agent_device_skin.py — AgentDeviceSkin Subclase de AutonomousDevice que delega la decisión ODA (INTERACT vs OP_SILENCE) — y el contenido publicado — a… | no escribe | 15 |  |
| `iap_series_freeze_20261008/api_routes.py` | traza (freeze) | api_routes.py — endpoints REST + WebSocket de la IAP Chatroom. | no escribe | 4 |  |
| `iap_series_freeze_20261008/autonomous_device.py` | traza (freeze) | autonomous_device.py — AutonomousDevice Device AI autónomo para IAP Chatroom. | no escribe | 51 |  |
| `iap_series_freeze_20261008/channel.py` | traza (freeze) | channel.py — ChatChannel Canal de chat compartido entre devices (AI y HUMAN). | no escribe | 20 |  |
| `iap_series_freeze_20261008/ckm_monitor.py` | traza (freeze) | ckm_monitor.py — CKMMonitor Observador CKM de la chatroom. | no escribe | 20 |  |
| `iap_series_freeze_20261008/device_manager.py` | traza (freeze) | device_manager.py — DeviceManager Registro de devices (AI y HUMAN) conectados a la chatroom. | no escribe | 8 |  |
| `iap_series_freeze_20261008/groq_research_agent.py` | traza (freeze) | groq_research_agent.py — AutonomousResearchAgent Agente conversacional autonomo, orientado a objetivo fijo, integrable como wrapped_agent dentro de Ag… | **ruta fija** | 10 |  |
| `iap_series_freeze_20261008/mcp_server.py` | traza (freeze) | mcp_server.py — capa MCP sobre la infraestructura existente de IAP Chatroom. | no escribe | 8 |  |
| `iap_series_freeze_20261008/providers/__init__.py` | traza (freeze) | — sin docstring — | no escribe | 0 |  |
| `iap_series_freeze_20261008/providers/anthropic_provider.py` | traza (freeze) | — sin docstring — | no escribe | 49 |  |
| `iap_series_freeze_20261008/providers/base.py` | traza (freeze) | base.py — Provider Interfaz comun para los wrappers de proveedores LLM usados como AI devices en la chatroom. | no escribe | 23 |  |
| `iap_series_freeze_20261008/providers/gemini_provider.py` | traza (freeze) | — sin docstring — | no escribe | 4 |  |
| `iap_series_freeze_20261008/providers/groq_provider.py` | traza (freeze) | — sin docstring — | no escribe | 22 |  |
| `iap_series_freeze_20261008/providers/openai_provider.py` | traza (freeze) | — sin docstring — | no escribe | 3 |  |
| `iap_series_freeze_20261008/server.py` | traza (freeze) | server.py — IAP Chatroom entry point. | no escribe | 1 |  |
| `iap_series_freeze_20261008/tests/test_caso_01.py` | traza (freeze) | test_caso_01.py — Caso 0.1: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_02.py` | traza (freeze) | test_caso_02.py — Caso 0.2: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_03.py` | traza (freeze) | test_caso_03.py — Caso 0.3: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_04.py` | traza (freeze) | test_caso_04.py — Caso 0.4: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_04a.py` | traza (freeze) | test_caso_04a.py — Caso 0.4a: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_04b.py` | traza (freeze) | test_caso_04b.py — Caso 0.4b: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_05.py` | traza (freeze) | test_caso_05.py — Caso 0.5: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_06.py` | traza (freeze) | test_caso_06.py — Caso 0.6: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_07.py` | traza (freeze) | test_caso_07.py — Caso 0.7: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_07_run2.py` | traza (freeze) | test_caso_07_run2.py — Caso 0.7 Run 2: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_08.py` | traza (freeze) | test_caso_08.py — Caso 0.8: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_09_provider_hetero_join_escalonado_2dev.py` | traza (freeze) | test_caso_09_provider_hetero_join_escalonado_2dev.py — Caso 0.9. | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_09_provider_hetero_join_escalonado_2dev_PREGENERADO.py` | traza (freeze) | test_caso_09_provider_hetero_join_escalonado_2dev.py — Caso 0.9. | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_10_device_skin.py` | traza (freeze) | test_caso_10_device_skin.py — Caso 0.10: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_11_two_skins.py` | traza (freeze) | test_caso_11_two_skins.py — Caso 0.11: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_12_groq_research_skin.py` | traza (freeze) | test_caso_12_groq_research_skin.py — Caso 0.12: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_13_handoff_dependency.py` | traza (freeze) | test_caso_13_handoff_dependency.py — Caso 0.13: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_14_handoff_english.py` | traza (freeze) | test_caso_14_handoff_english.py — Caso 0.14: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_14_run2_opus_tinker.py` | traza (freeze) | test_caso_14_run2_opus_tinker.py — Caso 0.14, Run 2: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_15_behavior_graph.py` | traza (freeze) | test_caso_15_behavior_graph.py — Caso 0.15: | no escribe | 0 |  |
| `iap_series_freeze_20261008/tests/test_caso_cero.py` | traza (freeze) | test_caso_cero.py — Caso CERO: | no escribe | 0 |  |
| `iap_series_freeze_20261008/ui_gradio.py` | traza (freeze) | ui_gradio.py — Gradio UI montada sobre FastAPI. | no escribe | 2 |  |
| `initial_static_model/core.py` | traza (freeze) | ckm/core.py — CKM Core Graph W+Δ, cohesion function c(S), and Gatekeeper R15. | escribe | 4 |  |
| `initial_static_model/hopfield.py` | traza (freeze) | ckm/hopfield.py — Hopfield Dynamics Asynchronous deterministic and stochastic update. | no escribe | 1 |  |
| `initial_static_model/kcore.py` | traza (freeze) | ckm/kcore.py — k-core Decomposition and Cascade Analysis k-core structural stability, cascade distribution (P2), temporal asymmetry (P3), critical zon… | no escribe | 0 |  |
| `initial_static_model/mcp_adapter.py` | traza (freeze) | ckm/mcp_adapter.py — MCP Agent Domain Adapter CKM layer over MCP agent graphs. | no escribe | 0 |  |
| `model_properties_front_20261004/nulo_fuerza.py` | traza (freeze) | — sin docstring — | no escribe | 0 |  |
| `model_properties_front_20261004/p1_nulo_fuerza.py` | traza (freeze) | p1_nulo_fuerza.py — corrección del 4 oct (Opus 5.5). | escribe | 0 |  |
| `model_properties_front_20261004/replica_aiyappa_04oct/replica_fig5.py` | traza (freeze) | replica_fig5.py — Replicación independiente de la "modularidad óptima" de Aiyappa, Flammini & Ahn (Sci. | escribe | 0 |  |
| `model_properties_front_20261004/replica_fig5.py` | traza (freeze) | replica_fig5.py — Replicación independiente de la "modularidad óptima" de Aiyappa, Flammini & Ahn (Sci. | escribe | 0 |  |
| `model_properties_front_20261004/run_conteo_vs_masa_04oct/conteo_vs_masa.py` | traza (freeze) | conteo_vs_masa.py — Opus 5.5 (Cowork), 4 oct 2026. | **ruta fija** | 0 |  |
| `model_properties_front_20261004/run_p1_relajado_04oct/p1_relajado.py` | traza (freeze) | p1_relajado.py — Opus 5.5 (Cowork), 4 oct 2026. | **ruta fija** | 0 |  |
| `model_properties_front_20261004/verificacion_p1_p3.py` | traza (freeze) | verificacion_p1_p3.py — Opus 5.5 (Cowork), 4 oct 2026. | **ruta fija** | 0 |  |
| `monitor_service_copia_08jul2026/monitor_service.py` | traza (freeze) | monitor_service.py — MonitorService Stateful. | **ruta fija** | 35 |  |

## `services/` — 14 archivos

| archivo | categoría | qué es (su docstring) | escribe | importado por | §6.9 |
|---|---|---|---|---|---|
| `analytics.py` | servicio | ckm/analytics.py — Attractor Analytics Co-presence clustering, attractor hierarchy, optimal density (P4). | no escribe | 2 |  |
| `behavior_graph.py` | servicio | behavior_graph.py — BehaviorGraph (G) Grafo de comportamiento en paralelo a W (CorpusService). | **ruta fija** | 5 |  |
| `calibrate.py` | servicio | calibrate.py — la calibración como **mecanismo**, no como constantes `TASK_calibrate_mecanismo_v1`, CP1. | no escribe | 14 |  |
| `ckm_landscape_config.py` | servicio | ckm_landscape_config.py — CKMlandscapeConfig (con ciclos) y Ciclo Contrato vivo del instrumento (DEFS v11 §0 Modelo Conceptual). | no escribe | 24 |  |
| `ckm_trust_rule.py` | servicio | ckm_trust_rule.py — la regla CKM TRUST como **un solo corazón** `TASK_ckm_trust_rule_v1`, CP1. | no escribe | 6 |  |
| `cluster_frontier_density.py` | servicio | cluster_frontier_density — Cluster Frontier Coercivity Función propuesta para analytics.py (CKM). | no escribe | 2 |  |
| `coco.py` | servicio | coco.py — Collective COCO-Regulator ex thermostat (prototipo mínimo) ex registry (BE Framework) No almacena capacidades declaradas (eso es COCO-regist… | no escribe | 26 |  |
| `corpus_service.py` | servicio | corpus_service.py — CorpusService v2 Stateful. | **ruta fija** | 61 |  |
| `firma_ckm.py` | servicio | firma_ckm.py — FirmaService Registra la forma del campo en un momento dado. | no escribe | 5 |  |
| `gatekeeper_c1.py` | servicio | gatekeeper_c1.py — C1 del gatekeeper, con theta_W declarado Único criterio del gatekeeper que decide algo hoy (D1). | no escribe | 1 |  |
| `landscape_engine.py` | servicio | landscape_engine.py — rutinas de paisaje compartidas por COCO y MonitorService Cierra la duplicación que REG_monitor_service_unificar_rutinas_v1 dejó … | no escribe | 35 |  |
| `monitor_service.py` | servicio | monitor_service.py — Collective MonitorService Stateful. | por state_dir/run_path | 35 |  |
| `node_extractor.py` | servicio | node_extractor.py — NodeExtractorService Dispositivo MIND, stateless. | no escribe | 33 |  |
| `w_version.py` | servicio | w_version.py — WVersionManager Registro de versiones de W como marcas de traza livianas. | no escribe | 11 |  |

## `tests/` — 64 archivos

| archivo | categoría | qué es (su docstring) | escribe | importado por | §6.9 |
|---|---|---|---|---|---|
| `conftest.py` | test (suite) | conftest.py — **la suite no escribe en el `state_dir` del repo** ### Por qué existe El punto 3 de `serie2_caso0` hizo que `ChatChannel` y `AutonomousD… | no escribe | 1 |  |
| `test_analizador_S0.py` | test (suite) | S0 — el analizador propio reproduce el de sklearn **bit a bit** `TASK_node_extractor_regla_v1`, CP-S, S0. | no escribe | 0 |  |
| `test_basin_distance.py` | test (suite) | test_basin_distance.py — verificación de TASK_distancia_frontera_d_sigma_v1 Ejecutar: | no escribe | 0 |  |
| `test_beta_no_va_al_device.py` | test (suite) | test_beta_no_va_al_device.py — **el β de cada device no va a ningún device** Punto 2 de `TEXTO_PARA_CODE_S2C0_vivo_sin_checkpoints_20oct2026.md` (dela… | no escribe | 0 |  |
| `test_bootstrap_calibra_y_registra.py` | test (suite) | test_bootstrap_calibra_y_registra.py — CP1 de `TASK_calibrate_en_el_build_v2` **D1 + D2 + D5, 27 oct 2026.** El nacimiento de W tiene su condición pro… | no escribe | 0 |  |
| `test_calibrate_mecanismo.py` | test (suite) | test_calibrate_mecanismo.py — TASK_calibrate_mecanismo_v1, CP1 `calibrate` como función: | no escribe | 0 |  |
| `test_calibrate_reusa_A0_en_lambda_cero.py` | test (suite) | test_calibrate_reusa_A0_en_lambda_cero.py — el 17% de `calibrate`, verificado 27 oct 2026, CP2 de `TASK_calibrate_en_el_build_v2`, commit aparte. | no escribe | 0 |  |
| `test_caso_serie2_caso0_diseno.py` | test (suite) | test_caso_serie2_caso0_diseno.py — **el diseño del caso, verificado sin red** Punto 4 de `TEXTO_PARA_CODE_S2C0_vivo_sin_checkpoints_20oct2026.md`. | por state_dir/run_path | 0 |  |
| `test_ckm_landscape_config_ciclos.py` | test (suite) | test_ckm_landscape_config_ciclos.py — verificación de TASK_CKMlandscapeConfig_v2 (criterio, I1–I7, transición única) y v3 (D1–D3). | no escribe | 0 |  |
| `test_ckm_trust_rule.py` | test (suite) | tests de `services/ckm_trust_rule.py` — la regla CKM TRUST como un solo corazón `TASK_ckm_trust_rule_v1`, CP1. | no escribe | 0 |  |
| `test_clock_del_canal.py` | test (suite) | test_clock_del_canal.py — CP1 de TASK_canal_iap_clock_iniciativa_v2 Las tres decisiones de delamor (8 oct, E3): | no escribe | 0 |  |
| `test_coco.py` | test (suite) | test_coco.py CKM — Tests suite: | no escribe | 0 |  |
| `test_coco_renace_con_el_ciclo.py` | test (suite) | test_coco_renace_con_el_ciclo.py — CP2b de TASK_monitor_coco_ciclo_orbita_v2 Una sola existencia: | no escribe | 0 |  |
| `test_conftest_guarda_los_dirs_de_corrida.py` | test (suite) | test_conftest_guarda_los_dirs_de_corrida.py — el guardia de `tests/conftest.py` Punto (2) del texto 30 v3.1: | **ruta fija** | 0 |  |
| `test_contadores_de_extraccion_persistidos.py` | test (suite) | test_contadores_de_extraccion_persistidos.py — las extracciones salen del proceso Texto para Code 27, punto 3 (7 nov 2026). | no escribe | 0 |  |
| `test_corpus_del_repo_A3.py` | test (suite) | A.3 — las dos mediciones de hoy sobre los corpus **trackeados** del repo Pedido de delamor/Opus. | no escribe | 0 |  |
| `test_corpus_medido_no_medido.py` | test (suite) | test_corpus_medido_no_medido.py — la condición de "no medido" de P23 Punto 3 del texto 31 v2 (11 nov 2026). | **ruta fija** | 0 |  |
| `test_corpus_suelta_a_coco.py` | test (suite) | test_corpus_suelta_a_coco.py — CP4 de TASK_monitor_coco_ciclo_orbita_v2 delamor: | no escribe | 0 |  |
| `test_declaracion_ejecutable.py` | test (suite) | test_declaracion_ejecutable.py — CP2 de TASK_declaracion_extraccion_v1 **Un test por operador, con ejemplos chicos fijados acá**, que muestra que el c… | no escribe | 0 |  |
| `test_declaracion_extraccion.py` | test (suite) | test_declaracion_extraccion.py — CP1 de TASK_declaracion_extraccion_v1 **CKM no extrae nodos ni tokeniza** (delamor, 14 oct): | **ruta fija** | 0 |  |
| `test_delta_compresiones_coco.py` | test (suite) | test_delta_compresiones_coco.py — verificación de TASK_delta_compresiones_coco_v1 (D3) Ejecutar: | no escribe | 0 |  |
| `test_duracion_de_la_evaluacion.py` | test (suite) | test_duracion_de_la_evaluacion.py — `evaluation_seconds` en la línea de Monitor Texto para Code 27, punto 2 (7 nov 2026). | no escribe | 0 |  |
| `test_epsilon_del_empate.py` | test (suite) | test_epsilon_del_empate.py — la regla de empate con ε declarado (P19 A) Texto para Code 25, punto 1 (e). | no escribe | 0 |  |
| `test_extraccion_fallida_no_borra.py` | test (suite) | test_extraccion_fallida_no_borra.py — divergencia (a) del CP0 Una extracción que falla **no puede borrar la declaración de la W que sigue viva**. | no escribe | 0 |  |
| `test_extraccion_una_rama.py` | test (suite) | test_extraccion_una_rama.py — paridad accumulate / evaluate (TASK_extraccion_una_rama_v1) Las dos ramas de NodeExtractorService deben reconocer los mi… | no escribe | 0 |  |
| `test_firma_ckm.py` | test (suite) | test_firma_ckm.py — Tests: | no escribe | 0 |  |
| `test_fixes_vivos.py` | test (suite) | test_fixes_vivos.py — los cinco fixes medidos en los vivos 01 y 02 F1 el endpoint REST y la tool MCP devuelven lo mismo (no era bug: | no escribe | 0 |  |
| `test_gatekeeper_c1.py` | test (suite) | test_gatekeeper_c1.py — verificación de TASK_gatekeeper_C1_theta_W_v1 (D1) Condiciones declaradas: | no escribe | 0 |  |
| `test_generacion_vacia.py` | test (suite) | test_generacion_vacia.py — el fix del hallazgo del vivo 03 En el vivo 03 un device decidió INTERACT, el provider devolvió `""`, y **se publicó un mens… | no escribe | 0 |  |
| `test_invalidacion_delta_r.py` | test (suite) | test_invalidacion_delta_r.py — verificación de TASK_invalidacion_delta_r_v1 (D2) Ejecutar: | no escribe | 0 |  |
| `test_landscape_config_en_runs.py` | test (suite) | test_landscape_config_en_runs.py — verificación de TASK_landscape_config_en_runs_v1 Migrado a la config con ciclos en el CP2 de TASK_CKMlandscapeConfi… | no escribe | 0 |  |
| `test_local_criterion.py` | test (suite) | test_local_criterion.py — CP2b de TASK_canal_iap_clock_iniciativa_v2 El criterio local: | no escribe | 0 |  |
| `test_local_criterion_como_instancia.py` | test (suite) | `LocalCriterion` expresado como **instancia** de `CkmTrustRule` — CP2 `TASK_ckm_trust_rule_v1`, CP2. | no escribe | 0 |  |
| `test_local_criterion_cp3.py` | test (suite) | CP3 — `local_criterion` instancia el engine, y lo que cambia se mide `TASK_ckm_trust_rule_v1`, CP3 (orden de delamor, 13 oct). | no escribe | 0 |  |
| `test_los_dos_estimadores_en_el_panel.py` | test (suite) | test_los_dos_estimadores_en_el_panel.py — Simpson al lado, en los dos paneles Texto para Code 24, punto 2 (d). | no escribe | 0 |  |
| `test_monitor_abre_ciclos.py` | test (suite) | test_monitor_abre_ciclos.py — verificación del CP2 de TASK_CKMlandscapeConfig_v3 D4: | no escribe | 0 |  |
| `test_monitor_services.py` | test (suite) | test_monitor_services.py CKM — Tests suite: | escribe | 0 |  |
| `test_neff_y_frontera.py` | test (suite) | test_neff_y_frontera.py — verificación de TASK_neff_y_frontera_logica_v1 Lógica antes que datos: | no escribe | 0 |  |
| `test_no_repetir_la_extraccion.py` | test (suite) | test_no_repetir_la_extraccion.py — el reuso no cambia ni un bit Texto para Code 24, punto 4a (delamor, 4 nov: | no escribe | 0 |  |
| `test_node_extractor.py` | test (suite) | test_node_extractor.py — suite de NodeExtractorService El servicio que decide qué existe (los N nodos que se vuelven el espacio). | no escribe | 0 |  |
| `test_node_extractor_como_instancia.py` | test (suite) | `_seleccionar` y el pool como **instancia** de `CkmTrustRule` — CP1 `TASK_node_extractor_regla_v1`, CP1. | no escribe | 0 |  |
| `test_node_extractor_cp0.py` | test (suite) | CP0 de `TASK_node_extractor_regla_v1` — correctitud de **C** Qué llega como **candidato** a la decisión de `_seleccionar`. | no escribe | 0 |  |
| `test_oda_continuo.py` | test (suite) | test_oda_continuo.py — CP2a de TASK_canal_iap_clock_iniciativa_v2 El ODA continuo, **sin criterio local** (eso es el CP2b). | no escribe | 5 |  |
| `test_orientability_no_mide_balance.py` | test (suite) | check_orientability no mide balance de grafo con signo — xfail por CONCEPTO CP6 de `TASK_tests_instrumento_v1`, punto 2 del agregado del 11-12 oct. | no escribe | 0 |  |
| `test_pares_por_orbita.py` | test (suite) | test_pares_por_orbita.py — CP2a de TASK_monitor_coco_ciclo_orbita_v2 La órbita es el objeto, no la fase que cae en max_iter. | no escribe | 0 |  |
| `test_persistencia_state_dir.py` | test (suite) | test_persistencia_state_dir.py — **todo junto en el mismo directorio** Punto 3 de `TEXTO_PARA_CODE_S2C0_vivo_sin_checkpoints_20oct2026.md` (delamor): | por state_dir/run_path | 0 |  |
| `test_presente_vertical.py` | test (suite) | test_presente_vertical.py — el presente vertical, medido y sin regular nada Texto para Code 24, punto 5 (decisión (d) del 4 nov; | no escribe | 0 |  |
| `test_preservar_estado_lleva_el_segmento.py` | test (suite) | `preservar_estado()` se lleva `calibrate_segment.json` del `state_dir`. | por state_dir/run_path | 0 |  |
| `test_prompt_solo_ingles.py` | test (suite) | test_prompt_solo_ingles.py — **nada de lo que llega al modelo está en castellano** Punto 1 de `TEXTO_PARA_CODE_S2C0_vivo_sin_checkpoints_20oct2026.md`… | no escribe | 1 |  |
| `test_providers_registry.py` | test (suite) | test_providers_registry.py — el registro de providers que declara IAP **P14 punto 3** (delamor, 27 oct 2026: | no escribe | 0 |  |
| `test_rebuild_consulta_w_version.py` | test (suite) | test_rebuild_consulta_w_version.py — verificación de TASK_rebuild_consulta_w_version_v1 (D7) Ejecutar: | no escribe | 0 |  |
| `test_run_dir_oneshot.py` | test (suite) | test_run_dir_oneshot.py — el mecanismo oneshot de `iap_chatroom/run_dir.py` Punto (2) del texto 30 v3.1. | por state_dir/run_path | 0 |  |
| `test_se_para_nombres.py` | test (suite) | test_se_para_nombres.py — `se_para`: | no escribe | 0 |  |
| `test_segmento_de_calibrate.py` | test (suite) | test_segmento_de_calibrate.py — el segmento guarda TODAS, sobrevive a la recarga, y Monitor lo lee sin regular nada Texto para Code 24, punto 3. | por state_dir/run_path | 0 |  |
| `test_seleccionar_contra_la_relajacion.py` | test (suite) | ¿`_seleccionar` cumple la regla de la relajación? — verificación previa al CP2 Pedido de delamor/Opus, 13 oct. | no escribe | 1 |  |
| `test_serie2_caso0_cp1.py` | test (suite) | test_serie2_caso0_cp1.py — CP1 de `TASK_iap_serie2_caso0_v1` **Un test por punto del CP1, y cada uno falla si el punto falta.** Ésa es la consigna de … | no escribe | 2 |  |
| `test_should_rebuild_conectado.py` | test (suite) | test_should_rebuild_conectado.py — TASK_should_rebuild_conectado_v1 CP1: | por state_dir/run_path | 0 |  |
| `test_simpson_al_lado_del_plugin.py` | test (suite) | test_simpson_al_lado_del_plugin.py — los dos estimadores de N_eff, a mano Texto para Code 24, punto 2 (a, b y c). | no escribe | 0 |  |
| `test_state_dir_desde_el_server.py` | test (suite) | test_state_dir_desde_el_server.py — fix 2: | no escribe | 0 |  |
| `test_teorema_presencia.py` | test (suite) | test_teorema_presencia.py — CP-T de TASK_condiciones_del_paper_v1 **El teorema de presencia es un teorema** (`DEFS_CKM_estado_actual_v16.md` §1.1 h): | no escribe | 0 |  |
| `test_un_solo_muestreo_para_los_tres.py` | test (suite) | test_un_solo_muestreo_para_los_tres.py — n_runs y seed en un solo lugar Verifica el punto 1 del texto 13 (27 oct 2026), dirección de delamor: | no escribe | 0 |  |
| `test_vacio_y_orbita_en_el_panel.py` | test (suite) | test_vacio_y_orbita_en_el_panel.py — CP2c de TASK_monitor_coco_ciclo_orbita_v2 Dos cosas: | no escribe | 0 |  |
| `test_vara_del_coco_caso1.py` | test (suite) | test_vara_del_coco_caso1.py — D4 de `TASK_calibrate_en_el_build_v2` **La vara de COCO sale del lugar de la calibración en el estado, y nunca de otra W… | no escribe | 0 |  |
| `test_w_version.py` | test (suite) | test_w_version.py — Tests: | no escribe | 0 |  |

## `tools/` — 5 archivos

| archivo | categoría | qué es (su docstring) | escribe | importado por | §6.9 |
|---|---|---|---|---|---|
| `verify/comparar_arbol_sha256.py` | herramienta | Compara dos árboles de archivos por sha256, ruta por ruta. | no escribe | 0 |  |
| `verify/detectar_escritura_al_importar.py` | herramienta | Marca los .py que escriben o borran al importarse — el patrón de P23. | no escribe | 0 |  |
| `verify/listar_scripts_py.py` | herramienta | Genera el glosario de los .py del repo, desde el repo. | no escribe | 0 |  |
| `verify/verificar_citas_por_linea.py` | herramienta | Verifica las citas `archivo:linea` de un .md contra el archivo de hoy. | no escribe | 0 |  |
| `verify/verificar_rutas_en_md.py` | herramienta | Verifica las rutas que un .md cita, contra el repo. | no escribe | 0 |  |
