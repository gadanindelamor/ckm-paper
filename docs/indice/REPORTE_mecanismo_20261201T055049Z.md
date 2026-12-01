# Reporte del mecanismo — 20261201T055049Z

*2026-12-01, 05:51:23 UTC / 02:51:23 GMT−3, en `d7b17d9`. Momento: `todas`. Lo escribe `tools/mecanismo/correr.py` (paso 1, TASK_mecanismo_v1).*

**Sin veredicto global** (PROTOCOLO §2): tres listas. Y la forma de reportar del §10.8: lo que sí, lo que no y lo que no sé.

## Revisé

| # | compara | código | segundos |
|---|---|---|---|
| 1 | las rutas que un .md cita, contra git ls-files y el filesystem | `1` | 0.86 |
| 2 | cada cita archivo.py:N con su nombre al lado, contra el archivo de hoy | `1` | 10.03 |
| 3 | qué .py escribe, borra o corre al importarse (P23) | `1` | 0.71 |
| 5 | lo que un docstring afirma del comportamiento, contra el código | `0` | 0.49 |
| 7 | lo que el paper cita como verificable, contra el código o el JSON | `1` | 0.33 |
| 8 | la versión citada de un documento, contra el archivo de número más alto | `1` | 12.20 |
| 9 | qué test lee un archivo que no está trackeado, contra git ls-files | `0` | 0.55 |
| 10 | los .py que escriben con ruta fija, contra los drivers habilitados | `1` | 0.48 |
| 12 | el repo público nuevo en frío, contra el mapa afirmación → comando | `0` | 7.55 |

**3 salieron con 0** (no encontraron nada), **6 con 1** (encontraron algo), **0 con otro código** (no se pudo revisar).

## Encontré

### Comparación 1 — las rutas que un .md cita, contra git ls-files y el filesystem

`python3 tools/verify/verificar_rutas_en_md.py --vivos` → salió con `1` en 0.86 s.

```
Traceback (most recent call last):
  File "/workspaces/ckm/tools/verify/verificar_rutas_en_md.py", line 290, in <module>
    sys.exit(main())
             ^^^^^^
  File "/workspaces/ckm/tools/verify/verificar_rutas_en_md.py", line 286, in main
    return verificar(paths)
           ^^^^^^^^^^^^^^^^
  File "/workspaces/ckm/tools/verify/verificar_rutas_en_md.py", line 237, in verificar
    if not existe(objetivo, indice):
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspaces/ckm/tools/verify/verificar_rutas_en_md.py", line 161, in existe
    return (RAIZ / ruta).exists()
           ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/codespace/.python/current/lib/python3.12/pathlib.py", line 860, in exists
    self.stat(follow_symlinks=follow_symlinks)
  File "/home/codespace/.python/current/lib/python3.12/pathlib.py", line 840, in stat
    return os.stat(self, follow_symlinks=follow_symlinks)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
PermissionError: [Errno 13] Permission denied: '/root/run/ckm-paper'
```

### Comparación 2 — cada cita archivo.py:N con su nombre al lado, contra el archivo de hoy

`python3 tools/verify/verificar_citas_por_linea.py --vivos` → salió con `1` en 10.03 s.

```
VENCIDA  PROPUESTA_capa_analisis_services_v1.md  `core.py:360`  -> el archivo no existe o es ambiguo (0 candidatos)
VENCIDA  REVISION_docstrings_texto28.md  `monitor_service.py:1040` (_renacer_coco)  -> hoy aparece en [709, 1194, 1197]; se recupera por el nombre
VENCIDA  VERIF_repo_boltzmann_paso0_v1.md  `core.py:66`  -> el archivo no existe o es ambiguo (0 candidatos)
VENCIDA  VERIF_repo_boltzmann_paso0_v1.md  `hopfield.py:57`  -> el archivo no existe o es ambiguo (0 candidatos)
VENCIDA  VERIF_repo_boltzmann_paso0_v1.md  `hopfield.py:51`  -> el archivo no existe o es ambiguo (0 candidatos)
VENCIDA  VERIF_repo_boltzmann_paso0_v1.md  `hopfield.py:51`  -> el archivo no existe o es ambiguo (0 candidatos)
VENCIDA  DEFS_CKM_estado_actual_v21.md  `services/corpus_service.py:410` (build_first_W)  -> hoy aparece en [24, 32, 541, 556, 557]; se recupera por el nombre
VENCIDA  DEFS_CKM_estado_actual_v21.md  `iap_chatroom/ckm_monitor.py:628` (_calibrar_antes_de_instalar)  -> hoy aparece en [528, 543, 684, 731, 802]; se recupera por el nombre
VENCIDA  GLOSARIO_terminos_objetos_v1.md  `services/corpus_service.py:235` (w_sha)  -> hoy aparece en [280, 304, 356]; se recupera por el nombre
VENCIDA  REVISION_DEFS_v20_OP_N_neel_salamanca_criterios_30oct2026.md  `analytics.py:129` (attractor_stats)  -> hoy aparece en [24, 48, 241]; se recupera por el nombre
VENCIDA  X_representacion_del_campo_monitor_coco_28oct2026.md  `monitor_service.py:874` (w_sha)  -> hoy aparece en [383, 387, 885, 886, 1011, 1038] …; se recupera por el nombre
VENCIDA  X_representacion_del_campo_monitor_coco_28oct2026.md  `coco.py:424` (beta_i)  -> hoy aparece en [648, 661, 670, 672, 1198, 1203] …; se recupera por el nombre
VENCIDA  decisiones_en_el_acto.md  `monitor_service.py:158` (MonitorService)  -> hoy aparece en [2, 153, 328, 1233, 1947, 1957]; se recupera por el nombre
VENCIDA  nodo_y_W_desde_abajo_13oct2026.md  `corpus_service.py:298` (seleccion_anterior)  -> hoy aparece en [510, 521, 718]; se recupera por el nombre
VENCIDA  BANDEJA_code.md  `services/corpus_service.py:235` (w_sha)  -> hoy aparece en [280, 304, 356]; se recupera por el nombre
VENCIDA  DECISIONES_opus.md  `criterio_local.py:267`  -> el archivo no existe o es ambiguo (0 candidatos)
VENCIDA  DECISIONES_opus.md  `iap_chatroom/criterio_local.py:353`  -> el archivo no existe o es ambiguo (0 candidatos)
VENCIDA  ESTADO_texto28_docstrings_contra_codigo.md  `iap_chatroom/tests/test_caso_serie2_caso0.py:689` (asimetria_declarada)  -> hoy aparece en [757]; se recupera por el nombre
VENCIDA  INVENTARIO_defaults_v1.md  `server.py:86` (abajo)  -> hoy aparece en [49]; se recupera por el nombre
VENCIDA  REPORT_defaults_dependencies_v1.md  `monitor_service.py:1429` (_D_ckm)  -> hoy aparece en [356, 512, 859, 1420, 1517, 1793]; se recupera por el nombre
VENCIDA  TASK_tests_instrumento_v1.md  `corpus_service.py:267` (max_abs)  -> hoy aparece en [754, 756, 757]; se recupera por el nombre

461 citas por línea revisadas · 21 VENCIDAS
```

### Comparación 3 — qué .py escribe, borra o corre al importarse (P23)

`python3 tools/verify/detectar_escritura_al_importar.py` → salió con `1` en 0.71 s.

```
CORRE                  experiments/coco_lifetime_analytics.py
    CORRE: ImportError(), _textos()
    RUTA_FIJA: experiments/fabrication_service_dev.py, experiments/monitor_service.py, experiments/monitor_service_dev.py, experiments/orbit_analytics.py
CORRE                  experiments/driver_cpe_rango_neff.py
    CORRE: perfil_con()
    RUTA_FIJA: iap_chatroom/_state/corpus_state.json, process/experiments/wmixta_paso2_natural/corpus_natural_uniform.json, process/iap/corpus_state.json
CORRE                  experiments/epsilon_del_empate_16W.py
    CORRE: finfo()
    RUTA_FIJA: experiments/epsilon_del_empate_16W_resultado.json
BORRA+CORRE            experiments/exp_monitor_trajectory.py
    BORRA: rmtree()
    CORRE: FabricationService(), array(), choice(), copy(), full(), load() …
CORRE                  experiments/explore_qr_asymmetry_v2.py
    CORRE: add(), col_index(), extract_col(), extract_cols(), fast_count(), group() …
CORRE                  experiments/find_965_v3.py
    CORRE: Counter(), group(), match(), max(), min(), rstrip() …
CORRE                  experiments/util_count_sql_rows.py
    CORRE: group(), items(), match(), startswith()
CORRE                  experiments/vivo_03_server.py
    CORRE: CKMMonitor()
CORRE                  iap_chatroom/tests/test_armstrong_boltzmann_comparison.py
    CORRE: exec_module(), module_from_spec(), spec_from_file_location()
    RUTA_FIJA: iap_chatroom/tests/test_armstrong_stop_coco.py
CORRE                  iap_chatroom/tests/test_armstrong_n_runs_sweep.py
    CORRE: exec_module(), module_from_spec(), spec_from_file_location()
    RUTA_FIJA: iap_chatroom/tests/test_armstrong_stop_coco.py
ESCRIBE+CORRE          iap_chatroom/tests/test_armstrong_replica_seed123.py
    ESCRIBE: write_text()
    CORRE: COCO(), CorpusService(), MonitorService(), dumps(), evaluate(), exec_module() …
    RUTA_FIJA: iap_chatroom/tests/test_armstrong_stop_coco.py, process/experiments/armstrong_replica_seed123.jsonl, process/experiments/armstrong_replica_seed123_corpus_state.json, process/experiments/armstrong_replica_seed123_summary.json
ESCRIBE+CORRE          iap_chatroom/tests/test_armstrong_via_corpus_v3.py
    ESCRIBE: write_text()
    CORRE: COCO(), CorpusService(), MonitorService(), beta_c_corpus(), dumps(), evaluate() …
    RUTA_FIJA: iap_chatroom/tests/test_armstrong_stop_coco.py, process/experiments/armstrong_via_corpus_v3.jsonl, process/experiments/armstrong_via_corpus_v3_state.json, process/experiments/armstrong_via_corpus_v3_summary.json
CORRE                  iap_chatroom/tests/test_caso_01.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_02.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_03.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_04.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_04a.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_04b.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_05.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_06.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_07.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_07_run2.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_08.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_09_provider_hetero_join_escalonado_2dev.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_09_provider_hetero_join_escalonado_2dev_PREGENERADO.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_10_device_skin.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_11_two_skins.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_12_groq_research_skin.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_13_handoff_dependency.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_14_handoff_english.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_14_run2_opus_tinker.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_15_behavior_graph.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_cero.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_caso_serie2_caso0.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_iap_simulation.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_iap_simulation_adversarial.py
    CORRE: load_dotenv()
CORRE                  iap_chatroom/tests/test_iap_simulation_oposite_rol.py
    CORRE: load_dotenv()

88 .py mirados · 3 escriben o borran al importarse
```

### Comparación 7 — lo que el paper cita como verificable, contra el código o el JSON

`python3 tools/verify/verificar_afirmaciones.py` → salió con `1` en 0.33 s.

```
DIVERGENTE  margen_rango_14W
            afirmación: el margen exacto es negativo en las 14 W, de −0.361 a −0.065, con el paso de relajación del código
            donde     : §7.4 ("Exact margins"), l. 622 del print v41.7, 14 nov; [Source: experiments/margen_exacto_14W.py]
            comando   : python -c "import json;m=json.load(open('experiments/margen_exacto_14W_resultado.json'))['W'];v=[w['m_exacto_paso_del_codigo'] for w in m];print(f'{min(v):.3f} {max(v):.3f}')"
            esperaba  : -0.361 -0.065
            salió (cola): -0.373 -0.065
DIVERGENTE  margen_bdb98f5b
            afirmación: para bdb98f5b el margen exacto es −0.064897, contra +0.011418 registrado por muestreo
            donde     : §7.4 ("Exact margins"), l. 622 del print v41.7, 14 nov
            comando   : python -c "import json;m=json.load(open('experiments/margen_exacto_14W_resultado.json'))['W'];w=[x for x in m if x['w_sha'].startswith('bdb98f5b')][0];print(f\"{w['m_exacto_paso_del_codigo']:.6f} {w['margen_registrado']:+.6f}\")"
            esperaba  : -0.064897 +0.011418
            salió (cola): -0.065339 +0.011418

SIN_COMANDO — lo declarado que no se puede reproducir desde el repo. **No es un hallazgo: es el dato de la Fase D.**
  enumeracion_exacta_3_corpus: N_eff contra los volúmenes exactos de cuenca de los 2^20 estados, tres corpus N = 20 (§6.9, tabla, primera fila; §4.3.1; [Verified: REG_orbitas_conjuntos_invariantes_v1 §10; CRITERIOS_diversidad_formulacion_v1 §C.2])
  periodo2_141_136: 141/200 y 136/200 trayectorias terminan en órbitas en los dos corpus IAP N = 20 (§4.1.2, l. 201 del print v41.7, 14 nov)
  enumeracion_16W_80: el camino de calibración de las 16 W se enumeró exacto, 5 valores de λ cada una, 80 enumeraciones (§4.3.2 ("The collapsed end is not the floor"), l. 424 del print v41.7, 14 nov)
  simpson_curvas: el sesgo plug-in de N_eff y el intervalo del margen, contra Simpson y el método delta (§6.9, tabla, fila simpson_en_las_curvas.py)
  cota_simetria: la cota N_eff ≥ 1/(κ² + (1 − κ)²/2) y la paridad de n_runs (§6.9, tabla, fila simetria_neff_dos.py; §4.3.1, l. 309 del print v41.7, 14 nov)
  torsion_pares: qué pares entran a Δ_r_pares sobre una órbita (§6.9, tabla, fila torsion_lo_que_queda_afuera.py; §4.2, l. 274 del print v41.7, 14 nov)
  verified_REG_seleccion_nodos: lo que §5 apoya en REG_seleccion_nodos_desempate_v1 §8 (l. 725 del print v41.7, 14 nov)
  auto8_auto9_intento3: la separación del intento 3 (bdb98f5b, n_runs = 200) cae dentro del ruido (§7.4, l. 620 del print v41.7, 14 nov; [AUTO-8, AUTO-9])
  sin_medir_coercividad_frontera: la coercividad de frontera de cluster como dimensión del campo (§8.4 y §8.5 (l. 743, 774, 779 del print v41.7, 14 nov); review 21)
  sin_medir_flujos_direccionales: los flujos direccionales de la estructura de co-dependencias (§8.1 (l. 669 del print v41.7, 14 nov); review 22)
  sin_medir_histeresis: la histéresis como propiedad del campo más allá de F1 sobre W ≥ 0 (§8 y §9.1 (F1, l. 224 y 834 del print v41.7, 14 nov); review 24)
  sin_medir_LDD: el encuadre Landscape Driven Devices como algo que el instrumento sostiene (§8.5 (l. 755 del print v41.7, 14 nov); review 25)
  sin_medir_convergencia_IAID_MCP: la convergencia por independencia IAID → MCP (§9.4 (l. 891 del print v41.7, 14 nov); review 26)
  sin_medir_convergencia_J_space: la convergencia por independencia con J-space (§9.4 (l. 891 del print v41.7, 14 nov); review 26)

44 afirmaciones · 28 VERIFICADAS · 2 DIVERGENTES · 14 SIN_COMANDO · 0 NO_PUDE
```

### Comparación 8 — la versión citada de un documento, contra el archivo de número más alto

`python3 tools/verify/verificar_version_citada.py --vivos` → salió con `1` en 12.20 s.

```
VENCIDA  DEFS_CKM_estado_actual_v11.md  cita `NOTAS_proxima_sesion_paper_v11.md`  -> la más alta es `NOTAS_proxima_sesion_paper_v12.md` (1 versión(es) más arriba)
         en docs/DEFS_CKM_estado_actual_v11.md
VENCIDA  DEFS_CKM_estado_actual_v11.md  cita `MAPA_REG_corpus_v3.md`  -> la más alta es `MAPA_REG_corpus_v4.md` (1 versión(es) más arriba)
         en docs/DEFS_CKM_estado_actual_v11.md
VENCIDA  NOTAS_proxima_sesion_paper_v12.md  cita `REG_stochastic_eval_v1.md`  -> la más alta es `REG_stochastic_eval_v2.md` (1 versión(es) más arriba)
         en docs/NOTAS_proxima_sesion_paper_v12.md
VENCIDA  VERIF_repo_boltzmann_paso0_v1.md  cita `REG_stochastic_eval_v1.md`  -> la más alta es `REG_stochastic_eval_v2.md` (1 versión(es) más arriba)
         en docs/VERIF_repo_boltzmann_paso0_v1.md
VENCIDA  DEFS_CKM_estado_actual_v21.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/defs/DEFS_CKM_estado_actual_v21.md
VENCIDA  DEFS_CKM_estado_actual_v21.md  cita `NOTAS_proxima_sesion_paper_v11.md`  -> la más alta es `NOTAS_proxima_sesion_paper_v12.md` (1 versión(es) más arriba)
         en docs/defs/DEFS_CKM_estado_actual_v21.md
VENCIDA  DEFS_CKM_estado_actual_v21.md  cita `MAPA_REG_corpus_v3.md`  -> la más alta es `MAPA_REG_corpus_v4.md` (1 versión(es) más arriba)
         en docs/defs/DEFS_CKM_estado_actual_v21.md
VENCIDA  GLOSARIO_scripts_py_v1.md  cita `DEFS_CKM_estado_actual_v16.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (5 versión(es) más arriba)
         en docs/indice/GLOSARIO_scripts_py_v1.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `PAPER_Landscape_Driven_Device_v10_2.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (18 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `MAPA_REG_corpus_v3.md`  -> la más alta es `MAPA_REG_corpus_v4.md` (1 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `NOTAS_proxima_sesion_paper_v11.md`  -> la más alta es `NOTAS_proxima_sesion_paper_v12.md` (1 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  COMPARACION_review_v34_contra_v28_v32_30oct2026.md  cita `PEDIDO_REVIEW_paper_v30_22oct2026.md`  -> la más alta es `PEDIDO_REVIEW_paper_v32_22oct2026.md` (2 versión(es) más arriba)
         en docs/opus/COMPARACION_review_v34_contra_v28_v32_30oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v1.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (29 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v2.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (28 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v3.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (27 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v4.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (26 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v6.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (25 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v7.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (24 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v8.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (23 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v9.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (22 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v10.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (20 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v10_0.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (20 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v10_1.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (19 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v10_2.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (18 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v11.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (17 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v12.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (16 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v12_1.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (15 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v13.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (14 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v14.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (13 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v15.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (12 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v15_borrador.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v28_borrador.md` (1 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v16.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (11 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v17.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (10 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v18.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (9 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v19.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (8 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v20.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (7 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v21.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (6 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v22.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (5 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v23.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (4 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v24.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (3 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v25.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (2 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v26.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (1 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  PAPER_Landscape_Driven_Device_v46_borrador_opus.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/opus/PAPER_Landscape_Driven_Device_v46_borrador_opus.md
VENCIDA  decisiones_en_el_acto_13a15oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/opus/decisiones_en_el_acto_13a15oct2026.md
VENCIDA  PAPER_section_9_draft_v1.md  cita `CKM_Informe_Trabajo_v31.md`  -> la más alta es `CKM_Informe_Trabajo_v32.md` (1 versión(es) más arriba)
         en docs/paper/PAPER_section_9_draft_v1.md
VENCIDA  PAPER_section_9_draft_v1.md  cita `MAPA_REG_corpus_v3.md`  -> la más alta es `MAPA_REG_corpus_v4.md` (1 versión(es) más arriba)
         en docs/paper/PAPER_section_9_draft_v1.md
VENCIDA  PROPUESTA_estructura_modelo_formal_paper_v27_antes_regimenes.md  cita `PAPER_Landscape_Driven_Device_v26.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (1 versión(es) más arriba)
         en docs/paper/_traza_paper_v27/PROPUESTA_estructura_modelo_formal_paper_v27_antes_regimenes.md
VENCIDA  BANDEJA_code.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `TASK_CKMlandscapeConfig_v2.md`  -> la más alta es `TASK_CKMlandscapeConfig_v3.md` (1 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `TASK_criterios_diversidad_services_v1.md`  -> la más alta es `TASK_criterios_diversidad_services_v6.md` (5 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `META_REG_consolidado_v2.md`  -> la más alta es `META_REG_consolidado_v6.md` (4 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  ESTADO_TASK_mecanismo_v1.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/tasks/ESTADO_TASK_mecanismo_v1.md
VENCIDA  PROTOCOLO_code_continuidad_v1.md  cita `TASK_CKMlandscapeConfig_v2.md`  -> la más alta es `TASK_CKMlandscapeConfig_v3.md` (1 versión(es) más arriba)
         en docs/tasks/PROTOCOLO_code_continuidad_v1.md
VENCIDA  REPORT_metrics_inventory_v1.md  cita `META_REG_consolidado_v2.md`  -> la más alta es `META_REG_consolidado_v6.md` (4 versión(es) más arriba)
         en docs/tasks/REPORT_metrics_inventory_v1.md
VENCIDA  REPORT_metrics_inventory_v1.md  cita `TASK_criterios_diversidad_services_v1.md`  -> la más alta es `TASK_criterios_diversidad_services_v6.md` (5 versión(es) más arriba)
         en docs/tasks/REPORT_metrics_inventory_v1.md
VENCIDA  TASK_traza_gatekeeper_c1_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> la más alta es `PROPUESTA_ckm_landscape_dynamics_v5.md` (1 versión(es) más arriba)
         en docs/tasks/TASK_traza_gatekeeper_c1_v1.md

ERA_LA_MAS_ALTA — 53 citas que eran correctas cuando se escribieron, y la versión nueva apareció después (NEWTON: no son hallazgos):
  README.md  cita `PAPER_Landscape_Driven_Device_v45_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/BRIEF_TRUST_para_Code_v1.md  cita `PAPER_Landscape_Driven_Device_v41_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/NOTAS_proxima_sesion_paper_v12.md  cita `PAPER_Landscape_Driven_Device_v11.md`  -> `PAPER_Landscape_Driven_Device_v27.md` nació el 2026-10-11
  docs/REVISION_docstrings_texto28.md  cita `PAPER_Landscape_Driven_Device_v41_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/VERIF_repo_boltzmann_paso0_v1.md  cita `TASK_boltzmann_sampling_count_attractors_v1.md`  -> `TASK_boltzmann_sampling_count_attractors_v3_1.md` nació el 2026-09-15
  docs/VERIF_repo_boltzmann_paso0_v1.md  cita `DEFS_CKM_estado_actual_v7.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/indice/GLOSARIO_codigos_v1.md  cita `PAPER_Landscape_Driven_Device_v41.5_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `DEFS_CKM_estado_actual_v2.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `DEFS_CKM_estado_actual_v7.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/opus/ESTADO_al_cortar_12nov2026.md  cita `PAPER_Landscape_Driven_Device_v41.4_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/opus/INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v29_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` nació el 2026-11-09
  docs/opus/KIMI_REVIEW_REPORT_PAPER_v39_print.md  cita `PAPER_Landscape_Driven_Device_v39_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v40.2_print_opus.md` nació el 2026-11-09
  docs/opus/NECESIDADES_v33_y_tareas_repo_29oct2026.md  cita `PAPER_Landscape_Driven_Device_v33_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` nació el 2026-11-09
  docs/opus/PEDIDO_REVIEW_paper_v32_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v32_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` nació el 2026-11-09
  docs/opus/PLAN_v33_28oct2026.md  cita `PAPER_Landscape_Driven_Device_v32_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` nació el 2026-11-09
  docs/opus/REVIEW_PAPER_Landscape_Driven_Device_v34_print_30oct2026.md  cita `PAPER_Landscape_Driven_Device_v34_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v40.2_print_opus.md` nació el 2026-11-09
  docs/opus/REVIEW_PAPER_v31_2026-10-22.md  cita `PAPER_Landscape_Driven_Device_v31_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` nació el 2026-11-09
  docs/opus/REVIEW_REPORT_PAPER_Landscape_Driven_Device_v28.md  cita `DEFS_CKM_estado_actual_v15.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/opus/REVIEW_REPORT_PAPER_v29_and_CKM_basal_ganglia.md  cita `DEFS_CKM_estado_actual_v15.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/opus/TEXTO_PARA_CODE_30_v2_REPO_CKM_mecanismo_relevar_glosarios_contrastar_final_10nov2026.md  cita `DEFS_CKM_estado_actual_v20.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/opus/TEXTO_PARA_CODE_45_REPO_CKM_secretos_documentacion_v45_27nov2026.md  cita `PAPER_Landscape_Driven_Device_v45_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/opus/VERIF_PLAN_v33_contra_mapa_29oct2026.md  cita `PAPER_Landscape_Driven_Device_v32_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` nació el 2026-11-09
  docs/opus/decisiones_en_el_acto.md  cita `PAPER_Landscape_Driven_Device_v41.2_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/opus/decisiones_en_el_acto.md  cita `PAPER_Landscape_Driven_Device_v42_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_borrador_opus.md` nació el 2026-11-27
  docs/opus/decisiones_en_el_acto_sin_PC_21nov2026.md  cita `PAPER_Landscape_Driven_Device_v42_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_borrador_opus.md` nació el 2026-11-27
  docs/opus/nodo_y_W_desde_abajo_13oct2026.md  cita `DEFS_CKM_estado_actual_v16.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/opus/textos_para_code/TEXTO_PARA_CODE_CP0_ckmdatasets_15oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> `DECLARACION_extraccion_W_v2.md` nació el 2026-10-18
  docs/opus/textos_para_code/TEXTO_PARA_CODE_CP1_declaracion_14oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> `DECLARACION_extraccion_W_v2.md` nació el 2026-10-18
  docs/opus/textos_para_code/TEXTO_PARA_CODE_barrido_DEFS_paper_22oct2026.md  cita `DEFS_CKM_estado_actual_v17.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/opus/textos_para_code/TEXTO_PARA_CODE_barrido_DEFS_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v29_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` nació el 2026-11-09
  docs/opus/textos_para_code/TEXTO_PARA_CODE_retomar_CPE_15oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> `DECLARACION_extraccion_W_v2.md` nació el 2026-10-18
  docs/tasks/BANDEJA_code.md  cita `DEFS_CKM_estado_actual_v20.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/tasks/BANDEJA_code.md  cita `PAPER_Landscape_Driven_Device_v41.7_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_borrador_opus.md` nació el 2026-11-27
  docs/tasks/BANDEJA_code.md  cita `PAPER_Landscape_Driven_Device_v44_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/tasks/BANDEJA_code.md  cita `PAPER_Landscape_Driven_Device_v41.4_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/tasks/BANDEJA_opus.md  cita `TEXTO_PARA_CODE_30_v3_REPO_CKM_respaldo_y_mecanismo_oneshot_11nov2026.md`  -> `TEXTO_PARA_CODE_30_v3_1_REPO_CKM_respaldo_y_mecanismo_oneshot_11nov2026.md` nació el 2026-11-11
  docs/tasks/DECISIONES_opus.md  cita `DEFS_CKM_estado_actual_v15.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/tasks/DECISIONES_opus.md  cita `PAPER_Landscape_Driven_Device_v15_borrador.md`  -> `PAPER_Landscape_Driven_Device_v28_borrador.md` nació el 2026-10-10
  docs/tasks/DECISIONES_opus.md  cita `DECLARACION_extraccion_W_v1.md`  -> `DECLARACION_extraccion_W_v2.md` nació el 2026-10-18
  docs/tasks/ESTADO_declaracion_y_condiciones_15oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> `DECLARACION_extraccion_W_v2.md` nació el 2026-10-18
  docs/tasks/ESTADO_texto28_docstrings_contra_codigo.md  cita `PAPER_Landscape_Driven_Device_v41_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27
  docs/tasks/REPORT_defaults_dependencies_v1.md  cita `PAPER_Landscape_Driven_Device_v41.8_borrador_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_borrador_opus.md` nació el 2026-11-27
  docs/tasks/SUPERTASK_ckm_salamanca_v3.md  cita `PAPER_Landscape_Driven_Device_v26.md`  -> `PAPER_Landscape_Driven_Device_v27.md` nació el 2026-10-11
  docs/tasks/TASK_count_attractors_bias_v1.md  cita `REG_stochastic_eval_v1.md`  -> `REG_stochastic_eval_v2.md` nació el 2026-09-04
  docs/tasks/TASK_declaracion_extraccion_v1.md  cita `DECLARACION_extraccion_W_v1.md`  -> `DECLARACION_extraccion_W_v2.md` nació el 2026-10-18
  docs/tasks/TASK_delta_compresiones_coco_v1.md  cita `DEFS_CKM_estado_actual_v12.md`  -> `DEFS_CKM_estado_actual_v21.md` nació el 2026-11-13
  docs/tasks/TASK_distancia_frontera_d_sigma_v1.md  cita `REG_hipotesis_distancia_contextual_v2.md`  -> `REG_hipotesis_distancia_contextual_v4.md` nació el 2026-09-18
  docs/tasks/TASK_gatekeeper_C1_theta_W_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> `PROPUESTA_ckm_landscape_dynamics_v5.md` nació el 2026-09-16
  docs/tasks/TASK_invalidacion_delta_r_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> `PROPUESTA_ckm_landscape_dynamics_v5.md` nació el 2026-09-16
  docs/tasks/TASK_landscape_config_en_runs_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> `PROPUESTA_ckm_landscape_dynamics_v5.md` nació el 2026-09-16
  docs/tasks/TASK_rebuild_consulta_w_version_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> `PROPUESTA_ckm_landscape_dynamics_v5.md` nació el 2026-09-16
  docs/work_reports/CKM_Informe_Trabajo_v32.md  cita `TASK_rewrite_coco_docstrings_v1.md`  -> `TASK_rewrite_coco_docstrings_v3.md` nació el 2026-09-15
  readme/THEORY.md  cita `PAPER_Landscape_Driven_Device_v41_print_opus.md`  -> `PAPER_Landscape_Driven_Device_v46_print_opus.md` nació el 2026-11-27

VENCIDAS por archivo que cita (la concentración es el dato: un archivo cuyo tema son las versiones las nombra todas):
   30  docs/opus/INVENTARIO_versiones_paper_22oct2026.md
    4  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
    4  docs/tasks/BANDEJA_code.md
    3  docs/defs/DEFS_CKM_estado_actual_v21.md
    2  docs/DEFS_CKM_estado_actual_v11.md
    2  docs/paper/PAPER_section_9_draft_v1.md
    2  docs/tasks/REPORT_metrics_inventory_v1.md
    1  docs/NOTAS_proxima_sesion_paper_v12.md
    1  docs/VERIF_repo_boltzmann_paso0_v1.md
    1  docs/indice/GLOSARIO_scripts_py_v1.md
    1  docs/opus/COMPARACION_review_v34_contra_v28_v32_30oct2026.md
    1  docs/opus/PAPER_Landscape_Driven_Device_v46_borrador_opus.md
    1  docs/opus/decisiones_en_el_acto_13a15oct2026.md
    1  docs/paper/_traza_paper_v27/PROPUESTA_estructura_modelo_formal_paper_v27_antes_regimenes.md
    1  docs/tasks/ESTADO_TASK_mecanismo_v1.md
    1  docs/tasks/PROTOCOLO_code_continuidad_v1.md
    1  docs/tasks/TASK_traza_gatekeeper_c1_v1.md

803 citas con versión revisadas en 343 archivo(s) · 57 VENCIDAS · 53 ERA_LA_MAS_ALTA · 650 AL_DIA · 43 de la familia propia (no se cuentan)
Una cita a una versión anterior puede ser traza deliberada incluso cuando la versión nueva ya existía: eso lo decide el lector (M.M.).
```

### Comparación 10 — los .py que escriben con ruta fija, contra los drivers habilitados

`python3 tools/verify/verificar_gate_vivos.py` → salió con `1` en 0.48 s.

```
RUTA_FIJA  experiments/build_W_base_N64.py:156  write_text -> `Path(__file__).resolve().parent / W_base_N64.json`
RUTA_FIJA  experiments/stochastic_attractor_eval.py:98  touch -> `str(index_path) / .lock`
RUTA_FIJA  iap_chatroom/tests/test_armstrong_n_runs_sweep.py:119  write_text -> `OUT_DIR / n_runs_sweep_summary.json`
RUTA_FIJA  iap_chatroom/tests/test_armstrong_replica_seed123.py:58  write_text -> `_REPO_ROOT / process/experiments/armstrong_replica_seed123_summary.json`
RUTA_FIJA  iap_chatroom/tests/test_armstrong_stop_coco.py:179  write_text -> `Path(OUTPUT_PATH).parent / armstrong_delta_r_history.json`
RUTA_FIJA  iap_chatroom/tests/test_armstrong_via_corpus_v3.py:95  write_text -> `_REPO_ROOT / process/experiments/armstrong_via_corpus_v3_summary.json`

88 .py mirados · 6 escrituras con ruta fija · 57 que resuelven por la corrida (run_path/state_dir/argumento)
```

## No pude revisar

**Todavía no existen como script** (§5), y por eso el mecanismo no las miró:

- **4** — dos árboles, ruta por ruta, por sha256. necesita dos árboles como argumento: no hay un default que valga para todos los momentos. Se corre a mano, o la Fase D le pasa el clon limpio (§8.3).
- **6** — una lista escrita en un .md, contra la lista que el código produce. falta; el caso que lo pide es ARCHIVOS_DE_ESTADO (§5).
- **11** — un Pn de la BANDEJA, contra su respuesta en DECISIONES_opus.md. falta como script; hoy se hace a mano en el ARRANQUE (PROTOCOLO §2 y §8).

## Lo que este reporte no sabe (M.M.)

Es lo que `MECANISMO_texto34.md` §7 declara, y no cambia por una corrida limpia:

- si una afirmación es **pertinente** o **verdadera**: sólo se compara lo declarado con lo hecho;
- la **ausencia declarada**: un `.md` que dice "hoy no existe `.devcontainer/`" es verdadero y sale como roto. Ese discernimiento es del lector;
- lo que vive **fuera del repo** (la PC de delamor, `antropic/`);
- lo que un docstring dice sobre **por qué** hace algo;
- las **decisiones**: si están tomadas, por quién, y si siguen valiendo;
- lo que **nadie declaró**: una comparación que no está en las dos listas de arriba no existe para este reporte. **Esa es la grieta del diseño, y queda escrita.**

