# Reporte del mecanismo — 20261129T174224Z

*2026-11-29, 17:42:29 UTC / 14:42:29 GMT−3, en `42db0d0`. Momento: `todas`. Lo escribe `tools/mecanismo/correr.py` (paso 1, TASK_mecanismo_v1).*

**Sin veredicto global** (PROTOCOLO §2): tres listas. Y la forma de reportar del §10.8: lo que sí, lo que no y lo que no sé.

## Revisé

| # | compara | código | segundos |
|---|---|---|---|
| 1 | las rutas que un .md cita, contra git ls-files y el filesystem | `1` | 0.51 |
| 2 | cada cita archivo.py:N con su nombre al lado, contra el archivo de hoy | `1` | 1.29 |
| 3 | qué .py escribe, borra o corre al importarse (P23) | `1` | 0.20 |
| 5 | lo que un docstring afirma del comportamiento, contra el código | `0` | 0.25 |
| 7 | lo que el paper cita como verificable, contra el código o el JSON | `1` | 0.23 |
| 8 | la versión citada de un documento, contra el archivo de número más alto | `1` | 2.44 |
| 9 | qué test lee un archivo que no está trackeado, contra git ls-files | `0` | 0.28 |
| 10 | los .py que escriben con ruta fija, contra los drivers habilitados | `1` | 0.26 |
| 12 | el repo público nuevo en frío, contra el mapa afirmación → comando | `2` | 0.07 |

**2 salieron con 0** (no encontraron nada), **6 con 1** (encontraron algo), **1 con otro código** (no se pudo revisar).

## Encontré

### Comparación 1 — las rutas que un .md cita, contra git ls-files y el filesystem

`python3 tools/verify/verificar_rutas_en_md.py --vivos` → salió con `1` en 0.51 s.

```
archivo                                                     rutas  citas  func  sueltos  ext  ROTAS  amb
CHANGELOG.md                                                   26      0     0       17    0      1    3
CLAUDE.md                                                      14      0     0       11    0      1    5
README.md                                                      28      0     0       46    0      1    3
docs/BRIEF.md                                                   0      0     0        8    0      0    8
docs/BRIEF_TRUST_para_Code_v1.md                               14      0     0        5    0      1    0
docs/DEFS_CKM_estado_actual_v11.md                              0      0     0        3    0      0    0
docs/NOTAS_delamor.md                                           0      0     0        2    0      0    1
docs/NOTAS_falla_existencia_regla_11oct_v1.md                   0      0     0        3    0      0    0
docs/NOTAS_proxima_sesion_paper_v12.md                          0      0     0       11    0      0    3
docs/NOTA_armstrong_hallazgos_implicancias_20260825_v2..md      0      1     0        0    0      0    0
docs/PAPER_Landscape_Driven_Device_v26.md                       1      0     0        2    0      0    0
docs/PROPUESTA_capa_analisis_services_v1.md                     0      1     0       11    0      0    2
docs/PROPUESTA_ckm_landscape_dynamics_v5.md                     3      0     0       10    0      0    0
docs/README.md                                                  1      0     0        2    0      1    2
docs/README_BEGAME.md                                           0      0     0        5    0      0    5
docs/REPORT_BE_EN.md                                            1      0     0        2    0      1    2
docs/REPORT_HOWTHESTORYGOES.md                                  1      0     0        2    0      1    2
docs/REPORT_HOWTHESTORYGOES_EN.md                               1      0     0        2    0      1    2
docs/REVISION_docstrings_texto28.md                            43     20     2       51    0      5    3
docs/VERIF_repo_boltzmann_paso0_v1.md                           6      3     0       10    0      2    0
docs/defs/DECLARACION_extraccion_W_v2.md                        4      1     0        2    0      0    1
docs/defs/DEFS_CKM_estado_actual_v21.md                        59     23     3       29    0      7    6
docs/indice/ASSETS_code_v1.md                                  23      4     0        9    0      1    0
docs/indice/FRENTES_v1.md                                      21      0     0       12    1      4    1
docs/indice/GLOSARIO_codigos_v1.md                             17      0     0        4    0      0    0
docs/indice/GLOSARIO_scripts_py_v1.md                         125      0     0      159    0    119    0
docs/indice/GLOSARIO_terminos_objetos_v1.md                    18      6     0       10    0      0    0
docs/indice/README.md                                           3      0     0        5    0      0    0
docs/indice/REPORTE_frio_20261114T202057Z.md                    5      0     0        1    0      3    0
docs/indice/REPORTE_frio_20261114T202306Z.md                    4      0     0        1    0      3    0
docs/indice/REPORTE_frio_20261114T202329Z.md                    4      0     0        0    0      3    0
docs/indice/REPORTE_frio_20261114T202518Z.md                    4      0     0        1    0      3    0
docs/indice/REPORTE_frio_20261114T203251Z.md                    4      0     0        0    0      3    0
docs/indice/REPORTE_frio_20261114T203442Z.md                    4      0     0        1    0      3    0
docs/indice/REPORTE_frio_20261117T012047Z.md                    4      0     0        1    0      3    0
docs/indice/REPORTE_frio_20261117T013055Z.md                    4      0     0        1    0      3    0
docs/indice/REPORTE_frio_20261118T055151Z.md                    4      0     0        1    0      3    0
docs/informe_tecnico_ckm_loc0530_.md                            5      0     0       14    0      1    0
docs/opus/ARRANQUE_opus.md                                      1      0     0        2    1      0    1
docs/opus/ASSETS_opus_v1.md                                     1      0     1        0    0      1    0
docs/opus/BARRIDO_v33_29oct2026.md                              3      0     0        1    0      0    0
docs/opus/BARRIDO_v33_eventos_29oct2026.md                      5      0     0        9    0      0    0
docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md                16      1     0       13    0      4    3
docs/opus/CHARLA_ancla_coalineamiento_ordenes_06nov2026.md      3      0     0        0    0      0    0
docs/opus/CHARLA_frontera_gate_orden_contiguo_18nov2026.md      5      0     0        7    0      0    0
docs/opus/CHARLA_traza_al_reves_escribir_y_leer_19nov2026.md      0      0     0        3    0      0    0
docs/opus/COMPARACION_review_v34_contra_v28_v32_30oct2026.md      3      0     0        8    3      0    2
docs/opus/COMPOSICION_de_perspectivas_10nov2026.md              8      0     2        1    3      1    1
docs/opus/CONSIDERACIONES_v33_24oct2026.md                      4      7     0        1    0      2    0
docs/opus/ESTADO_al_cortar_07nov2026.md                         5      0     0        4    1      0    1
docs/opus/ESTADO_al_cortar_09nov2026.md                         7      2     0        7    1      1    2
docs/opus/ESTADO_al_cortar_10nov2026.md                         0      0     0        2    0      0    0
docs/opus/ESTADO_al_cortar_12nov2026.md                         2      0     0        1    0      0    0
docs/opus/ESTADO_al_cortar_13nov2026.md                         3      0     0        1    0      0    0
docs/opus/ESTADO_al_cortar_14nov2026.md                         4      0     1        6    0      1    0
docs/opus/ESTADO_al_cortar_16nov2026.md                         4      0     0        6    0      2    1
docs/opus/ESTADO_al_cortar_17nov2026.md                         1      0     0        3    0      0    0
docs/opus/ESTADO_al_cortar_18nov2026.md                         2      0     0        2    0      0    0
docs/opus/ESTADO_al_cortar_18nov2026_tarde.md                   0      0     0        4    0      0    0
docs/opus/ESTADO_al_cortar_27nov2026.md                         4      0     0        2    0      0    0
docs/opus/FICHAS_elementos_ckm_v1_copia_06oct2026.md            3      0     0       14    1      0    0
docs/opus/HILO_frase_COCO_versiones_paper_22oct2026.md          3      0     0        0    0      0    0
docs/opus/HILO_perspectivas_subgrafo_inducido_23oct2026.md      3      0     0        0    1      0    0
docs/opus/HOJA_seccion7_al_reves_19nov2026.md                  11      0     0        0    0      0    0
docs/opus/INVENTARIO_versiones_paper_22oct2026.md               0      0     0        0   50      0    0
docs/opus/KIMI_REVIEW_REPORT_PAPER_v39_print.md                 0      0     0        2    0      0    2
docs/opus/METODOLOGIA_TRUST_v1.md                               6      7     0        5    0      0    0
docs/opus/NECESIDADES_v33_y_tareas_repo_29oct2026.md            1      2     0        1    0      1    0
docs/opus/N_EFF_dos_estimadores_plugin_y_simpson_03nov2026.md      6      0     1        5    0      0    0
docs/opus/PAPER_Landscape_Driven_Device_v46_borrador_opus.md     64      6     0       21    1      2    0
docs/opus/PAPER_Landscape_Driven_Device_v46_print_ES_opus.md     40      0     0       14    0      1    0
docs/opus/PAPER_Landscape_Driven_Device_v46_print_opus.md      40      0     0       14    0      1    0
docs/opus/PEDIDO_REVIEW_paper_v32_22oct2026.md                  0      0     0        1    0      0    0
docs/opus/PENDIENTES_delamor_05nov2026.md                       7      1     0        9    0      2    0
docs/opus/PENDIENTES_delamor_30oct2026.md                       3      0     0        4    0      0    0
docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md        9      0     0       14    1      1    2
docs/opus/PLAN_v33_28oct2026.md                                 7      1     0        3    0      2    0
docs/opus/REG_borrador_perspectivas_v1.md                       5      0     0        2    1      0    0
docs/opus/RELECTURA_4_2_2_v36_31oct2026.md                      1      0     0        2    0      0    1
docs/opus/REVIEW_PAPER_Landscape_Driven_Device_v41.1_print_12nov2026.md      2      0     0        0    0      0    0
docs/opus/REVIEW_PAPER_v31_2026-10-22.md                        2      0     0        0    0      1    0
docs/opus/REVIEW_REPORT_PAPER_v32.md                            3      0     0        1    0      1    1
docs/opus/REVISION_DEFS_v20_OP_N_neel_salamanca_criterios_30oct2026.md     15     12     1       11    0      0    0
docs/opus/SECCION_verificacion_offline_borrador_31oct2026.md      5      0     0        9    0      0    0
docs/opus/TASK_condiciones_del_paper_v1.md                      1      1     0        1    0      0    0
docs/opus/TASK_declaracion_extraccion_v1.md                     1      1     0        2    0      0    0
docs/opus/TASK_iap_serie2_caso0_v1.md                           6      2     1        4    0      2    0
docs/opus/TEJIDO_notes_22oct2026.md                             0      0     0        3    1      0    2
docs/opus/TEJIDO_perspectivas_06nov2026.md                      0      0     0        3    1      0    2
docs/opus/TEXTO_PARA_CODE_22_v2_REPO_CKM_REG_intento5_lo_que_corrio_y_relevo_P13_P18_02nov2026.md      0      0     0        2    0      0    0
docs/opus/TEXTO_PARA_CODE_23_REPO_CKM_el_espacio_hasta_el_piso_M1_y_la_curva_exacta_04nov2026.md      3      0     0        2    0      0    0
docs/opus/TEXTO_PARA_CODE_24_REPO_CKM_se_para_simpson_segmento_calibrate_no_repetir_presente_vertical_04nov2026.md      2      3     0        2    0      0    0
docs/opus/TEXTO_PARA_CODE_27_REPO_CKM_segmento_en_estado_duraciones_contadores_06nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_28_REPO_CKM_docstrings_contra_codigo_07nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_30_REPO_CKM_mecanismo_relevar_contrastar_final_10nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_30_v2_REPO_CKM_mecanismo_relevar_glosarios_contrastar_final_10nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_30_v3_1_REPO_CKM_respaldo_y_mecanismo_oneshot_11nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_31_REPO_CKM_P23_volver_a_ejecutar_armstrong_11nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_31_v2_REPO_CKM_P23_no_medido_11nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_33_REPO_CKM_datos_del_review_v41_1_12nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_35_CODESPACE_CKMDATASETS_traer_datasets_private_13nov2026.md      4      0     0        1    0      2    0
docs/opus/TEXTO_PARA_CODE_36_REPO_CKM_tracking_gui_17nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_37_REPO_CKM_metrics_integration_17nov2026.md      1      0     0        1    0      0    0
docs/opus/TEXTO_PARA_CODE_39_REPO_CKM_coco_defaults_per_W_17nov2026.md      1      0     0        1    0      0    0
docs/opus/TEXTO_PARA_CODE_43_REPO_CKM_task_defaults_dependencies_18nov2026.md      1      3     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_44_REPO_CKM_test_version_citada_27nov2026.md      2      0     0        1    0      0    0
docs/opus/TEXTO_PARA_CODE_45_REPO_CKM_secretos_documentacion_v45_27nov2026.md      1      1     0        2    0      0    0
docs/opus/TEXTO_PARA_CODE_46_REPO_CKM_inventario_repo_publico_27nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_47_REPO_CKM_correr_el_mecanismo_29nov2026.md      1      0     0        0    0      0    0
docs/opus/TEXTO_PARA_CODE_48_REPO_CKM_mecanismo_y_copia_publica_29nov2026.md      1      0     0        0    0      0    0
docs/opus/VERIF_PLAN_v33_contra_mapa_29oct2026.md               3      0     0        1    0      1    0
docs/opus/WORKFLOW_TRUST_v1.md                                 24      0     1       12    2      2    1
docs/opus/X_alcance_CKM_IAP_devices_26oct2026.md                6      0     0       27    0      0    1
docs/opus/X_representacion_del_campo_monitor_coco_28oct2026.md      0     22     0        0    0      0    0
docs/opus/aporte_vs_rueda_14oct2026.md                          4      0     0        2    1      1    0
docs/opus/datasets_que_es_publicable_15oct2026.md               1      0     0        9    2      1    7
docs/opus/decisiones_en_el_acto.md                             61      3     1       52    4      9    4
docs/opus/decisiones_en_el_acto_13a15oct2026.md                 8      8     1       12    1      4    1
docs/opus/decisiones_en_el_acto_sin_PC_19-20nov2026.md          2      1     0        0    0      0    0
docs/opus/decisiones_en_el_acto_sin_PC_21nov2026.md             1      0     0        3    0      0    0
docs/opus/declaracion_extraccion_W_14oct2026.md                 3      1     0        1    0      0    1
docs/opus/lectura_pipeline_fourforums_v8g_15oct2026.md          1      0     0       11    0      1    0
docs/opus/nodo_y_W_desde_abajo_13oct2026.md                     3      7     0        2    0      0    0
docs/opus/revision_tasks_marco_14oct2026.md                     0      1     0        5    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_03_REPO_CKMDATASETS_v8i_v8j_23oct2026.md      0      0     0        1    0      0    1
docs/opus/textos_para_code/TEXTO_PARA_CODE_CP0_ckmdatasets_15oct2026.md      5      0     0        5    0      3    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_CP1_declaracion_14oct2026.md      9      1     0        2    0      1    1
docs/opus/textos_para_code/TEXTO_PARA_CODE_REG_y_pool_21oct2026.md      3      0     0        2    0      1    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_S2C0_CP1_18oct2026.md      0      3     0        1    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_S2C0_CP1b_19oct2026.md      4      0     0        1    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_S2C0_CP1c_19oct2026.md      0      0     0        1    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_S2C0_claves_CP1b_19oct2026.md      1      0     0        0    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_S2C0_delta_r_crudo_19oct2026.md      2      0     0        2    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_S2C0_medir_dos_D_ckm_19oct2026.md      0      0     0        1    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_S2C0_persistencia_y_CP3_20oct2026.md      1      2     0        8    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_S2C0_vivo_sin_checkpoints_20oct2026.md      2      2     0        6    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_freeze_CPE_CPM_15oct2026.md      7      0     0        9    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_iap_serie2_caso0_15oct2026.md      6      0     0        0    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_intento2_21oct2026.md      3      3     0        4    0      1    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_retomar_CPE_15oct2026.md      3      0     0        0    0      0    0
docs/opus/textos_para_code/TEXTO_PARA_CODE_tasks_14oct2026.md      5      2     0        2    0      0    0
docs/opus/v42_seccion7_al_reves_y_referencias.md                7      0     0        2    0      0    0
docs/paper/PAPER_Landscape_Driven_Device_v10_2_1.md             0      0     0        3    0      0    0
docs/paper/PAPER_Landscape_Driven_Device_v14_CITAS.md           0      0     0        5    0      0    0
docs/paper/PAPER_Landscape_Driven_Device_v27.md                 2      0     0        2    0      0    0
docs/paper/PAPER_Landscape_Driven_Device_v28_borrador.md        2      0     0        2    0      0    0
docs/paper/PAPER_Landscape_Driven_Device_v9 - copia.md          0      0     0        3    0      0    0
docs/paper/PAPER_STATE_landscape_driven_v1.md                   0      0     0        3    0      0    0
docs/paper/PAPER_section_7_draft_v1.md                          0      0     0        3    0      0    0
docs/paper/PAPER_v14_citas.md                                   0      0     0        5    0      0    0
docs/paper/_traza_paper_v27/PAPER_Landscape_Driven_Device_v27_antes_IAP.md      2      0     0        2    0      0    0
docs/paper/_traza_paper_v27/PAPER_Landscape_Driven_Device_v27_antes_P1P4.md      2      0     0        2    0      0    0
docs/paper/_traza_paper_v27/PAPER_Landscape_Driven_Device_v27_antes_W.md      2      0     0        2    0      0    0
docs/paper/_traza_paper_v27/PAPER_Landscape_Driven_Device_v27_antes_caracteristicas.md      2      0     0        2    0      0    0
docs/paper/_traza_paper_v27/PAPER_Landscape_Driven_Device_v27_antes_definiciones.md      2      0     0        2    0      0    0
docs/paper/_traza_paper_v27/PAPER_Landscape_Driven_Device_v27_antes_foto.md      2      0     0        2    0      0    0
docs/paper/_traza_paper_v27/PAPER_Landscape_Driven_Device_v27_antes_sin_adversarial.md      2      0     0        2    0      0    0
docs/paper/_traza_paper_v27/PAPER_v27_antes_encuadre_IAP_07oct.md      2      0     0        2    0      0    0
docs/paper/_traza_paper_v27/PROPUESTA_estructura_modelo_formal_paper_v27_antes_regimenes.md      2      0     0        5    0      1    1
docs/tasks/BANDEJA_code.md                                    188     53     6      148    1     26   20
docs/tasks/BANDEJA_opus.md                                     25      0     1       29    1      5    4
docs/tasks/CLASIFICACION_iap_chatroom_tests_v1.md              12     14     0       42    0      3    2
docs/tasks/DECISIONES_opus.md                                  38     41     2       53    0      9    6
docs/tasks/ESTADO_CKMlandscapeConfig_v3.md                      3      0     0        6    0      2    0
docs/tasks/ESTADO_TASK_mecanismo_v1.md                         12      0     0       12    0      0    0
docs/tasks/ESTADO_TASK_w_author_v1.md                           6      0     0        0    0      0    0
docs/tasks/ESTADO_calibrate_en_el_build_v2.md                   3      3     0        5    0      0    0
docs/tasks/ESTADO_canal_iap_clock_iniciativa_v2.md              6      1     0       11    0      3    0
docs/tasks/ESTADO_declaracion_y_condiciones_15oct2026.md        8      2     0        6    0      0    0
docs/tasks/ESTADO_defaults_dependencies.md                      3      2     0        7    0      0    0
docs/tasks/ESTADO_fixes_vivos.md                                2      0     0        1    0      2    0
docs/tasks/ESTADO_monitor_coco_ciclo_orbita_v2.md               2      2     0        4    0      0    0
docs/tasks/ESTADO_texto20_margen_simetria_cpe_torsion.md        7      0     0        7    0      0    0
docs/tasks/ESTADO_texto21_caso0_intento5_vivo.md                5      0     1        2    0      2    0
docs/tasks/ESTADO_texto24_se_para_simpson_segmento_vertical.md      3      1     0        3    0      1    0
docs/tasks/ESTADO_texto25_P19A_docstrings_P18_reloj_monitor.md      4      0     0        3    0      0    0
docs/tasks/ESTADO_texto26_caso0_intento6_vivo.md                6      1     0        7    0      0    0
docs/tasks/ESTADO_texto27_segmento_duraciones_contadores.md      2      0     0        2    0      0    0
docs/tasks/ESTADO_texto28_docstrings_contra_codigo.md          15      2     0       10    0      1    1
docs/tasks/ESTADO_texto30_respaldo_y_oneshot.md                 9      0     0        7    0      1    0
docs/tasks/ESTADO_texto31_P23_no_medido.md                      7      0     0        2    0      1    0
docs/tasks/ESTADO_texto33_datos_review_v41_1.md                 1      0     0        0    0      0    0
docs/tasks/ESTADO_texto34_assets_listados_mecanismo.md          8      0     0        5    0      0    0
docs/tasks/INVENTARIO_defaults_v1.md                            4     30     0        5    0      0    0
docs/tasks/MECANISMO_texto34.md                                19      1     0       25    1      2    3
docs/tasks/NOTA_S2C0_19oct2026_que_quedo_hecho.md               2      0     0        1    0      0    0
docs/tasks/NOTA_orden_tasks_06oct_v1.md                         6      0     1        9    0      2    0
docs/tasks/PROTOCOLO_code_continuidad_v1.md                     9      0     1        6    2      2    1
docs/tasks/REPORTE_generacion_textos_texto34.md                13      2     0        7    0      1    0
docs/tasks/REPORTE_texto33_datos_review_v41_1.md               12     15     0        5    0      1    0
docs/tasks/REPORT_defaults_dependencies_unidad2_v1.md           3      4     2        4    0      0    0
docs/tasks/REPORT_defaults_dependencies_v1.md                  12     74     0       25    0      0    0
docs/tasks/REPORT_metrics_inventory_v1.md                      27     21     0       26    0      3    2
docs/tasks/REPORT_public_release_inventory_v1.md               38      2     0       37    0      1    0
docs/tasks/SUPERTASK_ckm_salamanca_v3.md                        4      0     0        5    0      3    2
docs/tasks/TASK_CKMlandscapeConfig_v3.md                        5      0     0       10    0      1    1
docs/tasks/TASK_W_corpus_informes_v1.md                         2      0     0        0    0      0    0
docs/tasks/TASK_armstrong_boltzmann_comparison_v1.md            0      0     0        2    0      0    0
docs/tasks/TASK_armstrong_boltzmann_comparison_wmixta_v1.md      1      0     0        3    0      0    0
docs/tasks/TASK_armstrong_replica_addendum_v1.md                3      0     0        0    0      1    0
docs/tasks/TASK_armstrong_replica_seed123_via_corpus_v3.md      1      0     0        2    0      0    0
docs/tasks/TASK_boltzmann_sampling_count_attractors_v3_1.md      0      0     0        7    0      0    0
docs/tasks/TASK_calibrate_en_el_build_v2.md                     1      1     0        3    0      0    0
docs/tasks/TASK_calibrate_mecanismo_v1.md                       0      1     0        2    0      0    0
docs/tasks/TASK_canal_iap_clock_iniciativa_v2.md                6      0     0       11    0      2    0
docs/tasks/TASK_caso_09.md                                      3      0     0        1    0      0    0
docs/tasks/TASK_caso_09_PREGENERADO.md                          2      0     0        0    0      0    0
docs/tasks/TASK_caso_12.md                                      2      0     0       15    0      0    0
docs/tasks/TASK_caso_14.md                                      0      0     0        3    0      0    0
docs/tasks/TASK_caso_15_1.md                                    3      0     0        2    0      1    0
docs/tasks/TASK_ckm_trust_rule_v1.md                            2      4     0        3    1      0    1
docs/tasks/TASK_coco_alpha_compuesto_v3.md                      0      0     0        3    0      0    0
docs/tasks/TASK_coco_landscape_observation_v1.md                2      0     0        4    0      0    0
docs/tasks/TASK_coco_load_landscape_history_v1.md               0      0     0        2    0      0    0
docs/tasks/TASK_condiciones_del_paper_v1.md                     1      1     0        1    0      0    0
docs/tasks/TASK_count_attractors_bias_v1.md                     2      0     0        1    0      0    1
docs/tasks/TASK_criterios_diversidad_services_v6.md             0      0     0        1    0      0    0
docs/tasks/TASK_d_ckm_al_engine_v1.md                           5      2     0        8    0      2    0
docs/tasks/TASK_d_ckm_formula_canonica_v1.md                    9      2     1        5    0      1    0
docs/tasks/TASK_declaracion_extraccion_v1.md                    1      1     0        2    0      0    0
docs/tasks/TASK_defaults_dependencies_v1.md                     2      2     0        2    0      0    0
docs/tasks/TASK_desempate_seleccion_nodos_v1.md                 1      0     0        1    0      0    0
docs/tasks/TASK_distancia_frontera_d_sigma_v1.md                2      0     0        0    0      0    0
docs/tasks/TASK_fabrication_service_v2.md                       2      2     0        1    0      1    0
docs/tasks/TASK_gatekeeper_C1_theta_W_v1.md                     1      0     0        3    0      0    0
docs/tasks/TASK_h2_a0_vs_aactual_v4.md                          4      0     0        6    0      0    0
docs/tasks/TASK_iap_serie2_caso0_v1.md                          6      2     1        4    0      2    0
docs/tasks/TASK_invalidacion_delta_r_v1.md                      0      1     0        0    0      0    0
docs/tasks/TASK_landscape_delta_corpus_feedback_v2.md           0      0     0        2    0      0    0
docs/tasks/TASK_landscape_engine_v1.md                          3      0     0        4    0      0    0
docs/tasks/TASK_mecanismo_v1.md                                 5      0     0        3    0      0    0
docs/tasks/TASK_metrics_integration_v1.md                       5      0     0        6    0      0    0
docs/tasks/TASK_metrics_inventory_v1.md                        16      0     0        8    0      1    0
docs/tasks/TASK_monitor_coco_ciclo_orbita_v2.md                 3      0     0       13    0      0    0
docs/tasks/TASK_monitor_service_unificar_rutinas_v1.md          7      3     0        2    0      1    0
docs/tasks/TASK_neel_separabilidad_v1.md                        2      0     0        1    0      0    0
docs/tasks/TASK_neff_y_frontera_logica_v1.md                    2      1     0        0    0      0    0
docs/tasks/TASK_node_extractor_regla_v1.md                      1      3     0        2    0      0    0
docs/tasks/TASK_pares_por_texto_nodos_globales_v1.md            0      0     0        3    0      0    0
docs/tasks/TASK_public_release_repo_v1.md                      10      0     0       21    0      0    0
docs/tasks/TASK_rebuild_consulta_w_version_v1.md                0      1     0        0    0      0    0
docs/tasks/TASK_refactoring_coco_device_v1.md                   4      0     0        3    0      2    0
docs/tasks/TASK_replay_sesion_trust_v2_code_paso1_v3.md         6      0     0        8    0      1    1
docs/tasks/TASK_replay_sesion_trust_v3.md                       7      0     0        8    0      1    1
docs/tasks/TASK_representacion_atractores_adaptador_v1.md       0      0     0        7    0      0    0
docs/tasks/TASK_rewrite_coco_docstrings_v3.md                   0      0     0        4    0      0    0
docs/tasks/TASK_salamanca_neel_coercividad_v5.md                6      0     0        8    0      3    0
docs/tasks/TASK_should_rebuild_conectado_v1.md                  0      1     0        2    0      0    0
docs/tasks/TASK_stochastic_attractor_eval_v7.md                 5      0     0        1    0      0    0
docs/tasks/TASK_tests_instrumento_v1.md                         8      1     0        6    0      5    0
docs/tasks/TASK_tracking_gui_v1.md                              5      0     0       15    0      0    0
docs/tasks/TASK_traza_gatekeeper_c1_v1.md                       0      0     0        2    0      0    0
docs/tasks/TASK_w_author_v1.md                                  1      0     0        1    0      0    0
docs/tasks/USO_mediciones.md                                    1      0     0        0    0      0    0
docs/work_reports/CKM_Informe_Trabajo_v32.md                    3      0     0        6    0      1    1
experiments/CERRADO_LEER_ANTES_ckm_p1p4_module.md               6      0     0        5    0      0    2
readme/API_SPEC.md                                              5      0     0        4    0      0    0
readme/CONVENTIONS.md                                           8      1     0        8    0      0    3
readme/EXPERIMENTS.md                                           4      0     0       10    0      1    3
readme/REG_protocolo_sonnet_code_v1.md                          0      0     0        0    0      0    0
readme/THEORY.md                                                5      0     0        3    0      0    0
tools/verify/README.md                                          5      0     0       11    0      0    0
TOTAL                                                        1726    466    31     1737   83    326  143

ROTAS (muestra y se detiene; no corrige):
  CHANGELOG.md  ->  `tests/test_ckm_landscape_config.py`  [ruta]  objetivo: tests/test_ckm_landscape_config.py
  CLAUDE.md  ->  `process/datasets_private/`  [ruta]  objetivo: process/datasets_private/
  README.md  ->  `iap_chatroom/cases/`  [ruta]  objetivo: iap_chatroom/cases/
  docs/BRIEF_TRUST_para_Code_v1.md  ->  `ckmdatasets/trace/`  [ruta]  objetivo: ckmdatasets/trace/
  docs/README.md  ->  `calls/requests/openaihandler.py`  [ruta]  objetivo: calls/requests/openaihandler.py
  docs/REPORT_BE_EN.md  ->  `dyncode/procreator.py`  [ruta]  objetivo: dyncode/procreator.py
  docs/REPORT_HOWTHESTORYGOES.md  ->  `dyncode/procreator.py`  [ruta]  objetivo: dyncode/procreator.py
  docs/REPORT_HOWTHESTORYGOES_EN.md  ->  `dyncode/procreator.py`  [ruta]  objetivo: dyncode/procreator.py
  docs/REVISION_docstrings_texto28.md  ->  `providers/registry.py`  [ruta]  objetivo: providers/registry.py
  docs/REVISION_docstrings_texto28.md  ->  `providers/__init__.py`  [ruta]  objetivo: providers/__init__.py
  docs/REVISION_docstrings_texto28.md  ->  `experiments/monitor_service.py`  [ruta]  objetivo: experiments/monitor_service.py
  docs/REVISION_docstrings_texto28.md  ->  `services/fabrication_service.py`  [ruta]  objetivo: services/fabrication_service.py
  docs/REVISION_docstrings_texto28.md  ->  `../W_ckm_corpus_v2.json`  [ruta]  objetivo: ../W_ckm_corpus_v2.json
  docs/VERIF_repo_boltzmann_paso0_v1.md  ->  `services/hopfield.py`  [ruta]  objetivo: services/hopfield.py
  docs/VERIF_repo_boltzmann_paso0_v1.md  ->  `experiments/monitor_service.py`  [ruta]  objetivo: experiments/monitor_service.py
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `iap_chatroom/cases/`  [ruta]  objetivo: iap_chatroom/cases/
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `P1P4/BORRADOR_REG_p1_p4_no_testeables_en_w_snapshot_v1.md`  [ruta]  objetivo: P1P4/BORRADOR_REG_p1_p4_no_testeables_en_w_snapshot_v1.md
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `P1P4/INFORME_verificacion_P1_P4_v2.md`  [ruta]  objetivo: P1P4/INFORME_verificacion_P1_P4_v2.md
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `P1P4/OBS_P1_run_P1_y_coercitividad_04oct_v1.md`  [ruta]  objetivo: P1P4/OBS_P1_run_P1_y_coercitividad_04oct_v1.md
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `services/fabrication_service`  [ruta]  objetivo: services/fabrication_service
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `registers/REG_destruccion_recuperacion_v1`  [ruta]  objetivo: registers/REG_destruccion_recuperacion_v1
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `P1P4/INFORME_replica_Aiyappa_fig5_v1.md`  [ruta]  objetivo: P1P4/INFORME_replica_Aiyappa_fig5_v1.md
  docs/indice/ASSETS_code_v1.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/FRENTES_v1.md  ->  `tools/sync_main.ps1`  [ruta]  objetivo: tools/sync_main.ps1
  docs/indice/FRENTES_v1.md  ->  `experiments/exp_p1_histeresis.py`  [ruta]  objetivo: experiments/exp_p1_histeresis.py
  docs/indice/FRENTES_v1.md  ->  `iap_chatroom/cases/`  [ruta]  objetivo: iap_chatroom/cases/
  docs/indice/FRENTES_v1.md  ->  `process/datasets_private/`  [ruta]  objetivo: process/datasets_private/
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `opus/barrido_mapa.py`  [ruta]  objetivo: opus/barrido_mapa.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `opus/ckmdatasets/build_W_v8m.py`  [ruta]  objetivo: opus/ckmdatasets/build_W_v8m.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `opus/ckmdatasets/build_W_v8n.py`  [ruta]  objetivo: opus/ckmdatasets/build_W_v8n.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `opus/ckmdatasets/compare_v8i_v8j.py`  [ruta]  objetivo: opus/ckmdatasets/compare_v8i_v8j.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `opus/ckmdatasets/fourforums_pipeline_v8i.py`  [ruta]  objetivo: opus/ckmdatasets/fourforums_pipeline_v8i.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `opus/ckmdatasets/fourforums_pipeline_v8j.py`  [ruta]  objetivo: opus/ckmdatasets/fourforums_pipeline_v8j.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `opus/ckmdatasets/fourforums_pipeline_v8k.py`  [ruta]  objetivo: opus/ckmdatasets/fourforums_pipeline_v8k.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `opus/ckmdatasets/fourforums_pipeline_v8l.py`  [ruta]  objetivo: opus/ckmdatasets/fourforums_pipeline_v8l.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `opus/foto_W.py`  [ruta]  objetivo: opus/foto_W.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `providers/__init__.py`  [ruta]  objetivo: providers/__init__.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `providers/anthropic_provider.py`  [ruta]  objetivo: providers/anthropic_provider.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `providers/base.py`  [ruta]  objetivo: providers/base.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `providers/gemini_provider.py`  [ruta]  objetivo: providers/gemini_provider.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `providers/groq_provider.py`  [ruta]  objetivo: providers/groq_provider.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `providers/openai_provider.py`  [ruta]  objetivo: providers/openai_provider.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `providers/registry.py`  [ruta]  objetivo: providers/registry.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_armstrong_boltzmann_comparison.py`  [ruta]  objetivo: tests/test_armstrong_boltzmann_comparison.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_armstrong_n_runs_sweep.py`  [ruta]  objetivo: tests/test_armstrong_n_runs_sweep.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_armstrong_replica_seed123.py`  [ruta]  objetivo: tests/test_armstrong_replica_seed123.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_armstrong_stop_coco.py`  [ruta]  objetivo: tests/test_armstrong_stop_coco.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_armstrong_via_corpus_v3.py`  [ruta]  objetivo: tests/test_armstrong_via_corpus_v3.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_armstrong_wmixta_forced_wpos.py`  [ruta]  objetivo: tests/test_armstrong_wmixta_forced_wpos.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_01.py`  [ruta]  objetivo: tests/test_caso_01.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_02.py`  [ruta]  objetivo: tests/test_caso_02.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_03.py`  [ruta]  objetivo: tests/test_caso_03.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_04.py`  [ruta]  objetivo: tests/test_caso_04.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_04a.py`  [ruta]  objetivo: tests/test_caso_04a.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_04b.py`  [ruta]  objetivo: tests/test_caso_04b.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_05.py`  [ruta]  objetivo: tests/test_caso_05.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_06.py`  [ruta]  objetivo: tests/test_caso_06.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_07.py`  [ruta]  objetivo: tests/test_caso_07.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_07_run2.py`  [ruta]  objetivo: tests/test_caso_07_run2.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_08.py`  [ruta]  objetivo: tests/test_caso_08.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_09_provider_hetero_join_escalonado_2dev.py`  [ruta]  objetivo: tests/test_caso_09_provider_hetero_join_escalonado_2dev.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_09_provider_hetero_join_escalonado_2dev_PREGENERADO.py`  [ruta]  objetivo: tests/test_caso_09_provider_hetero_join_escalonado_2dev_PREGENERADO.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_10_device_skin.py`  [ruta]  objetivo: tests/test_caso_10_device_skin.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_11_two_skins.py`  [ruta]  objetivo: tests/test_caso_11_two_skins.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_12_groq_research_skin.py`  [ruta]  objetivo: tests/test_caso_12_groq_research_skin.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_13_handoff_dependency.py`  [ruta]  objetivo: tests/test_caso_13_handoff_dependency.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_14_handoff_english.py`  [ruta]  objetivo: tests/test_caso_14_handoff_english.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_14_run2_opus_tinker.py`  [ruta]  objetivo: tests/test_caso_14_run2_opus_tinker.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_15_behavior_graph.py`  [ruta]  objetivo: tests/test_caso_15_behavior_graph.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_cero.py`  [ruta]  objetivo: tests/test_caso_cero.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_caso_serie2_caso0.py`  [ruta]  objetivo: tests/test_caso_serie2_caso0.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_iap_simulation.py`  [ruta]  objetivo: tests/test_iap_simulation.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_iap_simulation_adversarial.py`  [ruta]  objetivo: tests/test_iap_simulation_adversarial.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_iap_simulation_oposite_rol.py`  [ruta]  objetivo: tests/test_iap_simulation_oposite_rol.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_mcp_client.py`  [ruta]  objetivo: tests/test_mcp_client.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_wmixta_forzado_paso3.py`  [ruta]  objetivo: tests/test_wmixta_forzado_paso3.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `tests/test_wmixta_natural_paso2.py`  [ruta]  objetivo: tests/test_wmixta_natural_paso2.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `condiciones_paper_freeze_20261015/entorno/verificacion_imports.py`  [ruta]  objetivo: condiciones_paper_freeze_20261015/entorno/verificacion_imports.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `condiciones_paper_freeze_20261015/experiments/driver_cpe_rango_neff.py`  [ruta]  objetivo: condiciones_paper_freeze_20261015/experiments/driver_cpe_rango_neff.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `condiciones_paper_freeze_20261015/experiments/driver_cpm_nulo_marcadores.py`  [ruta]  objetivo: condiciones_paper_freeze_20261015/experiments/driver_cpm_nulo_marcadores.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `condiciones_paper_freeze_20261015/services/corpus_service.py`  [ruta]  objetivo: condiciones_paper_freeze_20261015/services/corpus_service.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `condiciones_paper_freeze_20261015/services/landscape_engine.py`  [ruta]  objetivo: condiciones_paper_freeze_20261015/services/landscape_engine.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `condiciones_paper_freeze_20261015/services/node_extractor.py`  [ruta]  objetivo: condiciones_paper_freeze_20261015/services/node_extractor.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `condiciones_paper_freeze_20261015/services/w_version.py`  [ruta]  objetivo: condiciones_paper_freeze_20261015/services/w_version.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `experiments/coco_thermostat.py`  [ruta]  objetivo: experiments/coco_thermostat.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `experiments/explore_tables.py`  [ruta]  objetivo: experiments/explore_tables.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `experiments/fourforums_pipeline_v8.py`  [ruta]  objetivo: experiments/fourforums_pipeline_v8.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `experiments/fourforums_pipeline_v8b.py`  [ruta]  objetivo: experiments/fourforums_pipeline_v8b.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `experiments/fourforums_pipeline_v8d.py`  [ruta]  objetivo: experiments/fourforums_pipeline_v8d.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `experiments/fourforums_pipeline_v8e.py`  [ruta]  objetivo: experiments/fourforums_pipeline_v8e.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `experiments/fourforums_pipeline_v8f.py`  [ruta]  objetivo: experiments/fourforums_pipeline_v8f.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/__init__.py`  [ruta]  objetivo: iap_series_freeze_20261008/__init__.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/agent_device_skin.py`  [ruta]  objetivo: iap_series_freeze_20261008/agent_device_skin.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/api_routes.py`  [ruta]  objetivo: iap_series_freeze_20261008/api_routes.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/autonomous_device.py`  [ruta]  objetivo: iap_series_freeze_20261008/autonomous_device.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/channel.py`  [ruta]  objetivo: iap_series_freeze_20261008/channel.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/ckm_monitor.py`  [ruta]  objetivo: iap_series_freeze_20261008/ckm_monitor.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/device_manager.py`  [ruta]  objetivo: iap_series_freeze_20261008/device_manager.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/groq_research_agent.py`  [ruta]  objetivo: iap_series_freeze_20261008/groq_research_agent.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/mcp_server.py`  [ruta]  objetivo: iap_series_freeze_20261008/mcp_server.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/providers/__init__.py`  [ruta]  objetivo: iap_series_freeze_20261008/providers/__init__.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/providers/anthropic_provider.py`  [ruta]  objetivo: iap_series_freeze_20261008/providers/anthropic_provider.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/providers/base.py`  [ruta]  objetivo: iap_series_freeze_20261008/providers/base.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/providers/gemini_provider.py`  [ruta]  objetivo: iap_series_freeze_20261008/providers/gemini_provider.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/providers/groq_provider.py`  [ruta]  objetivo: iap_series_freeze_20261008/providers/groq_provider.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/providers/openai_provider.py`  [ruta]  objetivo: iap_series_freeze_20261008/providers/openai_provider.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/server.py`  [ruta]  objetivo: iap_series_freeze_20261008/server.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_01.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_01.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_02.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_02.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_03.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_03.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_04.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_04.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_04a.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_04a.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_04b.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_04b.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_05.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_05.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_06.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_06.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_07.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_07.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_07_run2.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_07_run2.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_08.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_08.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_09_provider_hetero_join_escalonado_2dev.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_09_provider_hetero_join_escalonado_2dev.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_09_provider_hetero_join_escalonado_2dev_PREGENERADO.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_09_provider_hetero_join_escalonado_2dev_PREGENERADO.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_10_device_skin.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_10_device_skin.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_11_two_skins.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_11_two_skins.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_12_groq_research_skin.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_12_groq_research_skin.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_13_handoff_dependency.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_13_handoff_dependency.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_14_handoff_english.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_14_handoff_english.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_14_run2_opus_tinker.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_14_run2_opus_tinker.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_15_behavior_graph.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_15_behavior_graph.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/tests/test_caso_cero.py`  [ruta]  objetivo: iap_series_freeze_20261008/tests/test_caso_cero.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `iap_series_freeze_20261008/ui_gradio.py`  [ruta]  objetivo: iap_series_freeze_20261008/ui_gradio.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `initial_static_model/core.py`  [ruta]  objetivo: initial_static_model/core.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `initial_static_model/hopfield.py`  [ruta]  objetivo: initial_static_model/hopfield.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `initial_static_model/kcore.py`  [ruta]  objetivo: initial_static_model/kcore.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `initial_static_model/mcp_adapter.py`  [ruta]  objetivo: initial_static_model/mcp_adapter.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `model_properties_front_20261004/nulo_fuerza.py`  [ruta]  objetivo: model_properties_front_20261004/nulo_fuerza.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `model_properties_front_20261004/p1_nulo_fuerza.py`  [ruta]  objetivo: model_properties_front_20261004/p1_nulo_fuerza.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `model_properties_front_20261004/replica_aiyappa_04oct/replica_fig5.py`  [ruta]  objetivo: model_properties_front_20261004/replica_aiyappa_04oct/replica_fig5.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `model_properties_front_20261004/replica_fig5.py`  [ruta]  objetivo: model_properties_front_20261004/replica_fig5.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `model_properties_front_20261004/run_conteo_vs_masa_04oct/conteo_vs_masa.py`  [ruta]  objetivo: model_properties_front_20261004/run_conteo_vs_masa_04oct/conteo_vs_masa.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `model_properties_front_20261004/run_p1_relajado_04oct/p1_relajado.py`  [ruta]  objetivo: model_properties_front_20261004/run_p1_relajado_04oct/p1_relajado.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `model_properties_front_20261004/verificacion_p1_p3.py`  [ruta]  objetivo: model_properties_front_20261004/verificacion_p1_p3.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `monitor_service_copia_08jul2026/monitor_service.py`  [ruta]  objetivo: monitor_service_copia_08jul2026/monitor_service.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `verify/comparar_arbol_sha256.py`  [ruta]  objetivo: verify/comparar_arbol_sha256.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `verify/detectar_escritura_al_importar.py`  [ruta]  objetivo: verify/detectar_escritura_al_importar.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `verify/listar_scripts_py.py`  [ruta]  objetivo: verify/listar_scripts_py.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `verify/verificar_citas_por_linea.py`  [ruta]  objetivo: verify/verificar_citas_por_linea.py
  docs/indice/GLOSARIO_scripts_py_v1.md  ->  `verify/verificar_rutas_en_md.py`  [ruta]  objetivo: verify/verificar_rutas_en_md.py
  docs/indice/REPORTE_frio_20261114T202057Z.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/REPORTE_frio_20261114T202057Z.md  ->  `/workspaces/ckm/process/frio_20261114T202057Z`  [ruta]  objetivo: /workspaces/ckm/process/frio_20261114T202057Z
  docs/indice/REPORTE_frio_20261114T202057Z.md  ->  `fuente/traza.toml`  [ruta]  objetivo: fuente/traza.toml
  docs/indice/REPORTE_frio_20261114T202306Z.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/REPORTE_frio_20261114T202306Z.md  ->  `/tmp/ckm_frio_20261114T202306Z`  [ruta]  objetivo: /tmp/ckm_frio_20261114T202306Z
  docs/indice/REPORTE_frio_20261114T202306Z.md  ->  `fuente/traza.toml`  [ruta]  objetivo: fuente/traza.toml
  docs/indice/REPORTE_frio_20261114T202329Z.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/REPORTE_frio_20261114T202329Z.md  ->  `/tmp/ckm_frio_20261114T202329Z`  [ruta]  objetivo: /tmp/ckm_frio_20261114T202329Z
  docs/indice/REPORTE_frio_20261114T202329Z.md  ->  `fuente/traza.toml`  [ruta]  objetivo: fuente/traza.toml
  docs/indice/REPORTE_frio_20261114T202518Z.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/REPORTE_frio_20261114T202518Z.md  ->  `/tmp/ckm_frio_20261114T202518Z`  [ruta]  objetivo: /tmp/ckm_frio_20261114T202518Z
  docs/indice/REPORTE_frio_20261114T202518Z.md  ->  `fuente/traza.toml`  [ruta]  objetivo: fuente/traza.toml
  docs/indice/REPORTE_frio_20261114T203251Z.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/REPORTE_frio_20261114T203251Z.md  ->  `/tmp/ckm_frio_20261114T203251Z`  [ruta]  objetivo: /tmp/ckm_frio_20261114T203251Z
  docs/indice/REPORTE_frio_20261114T203251Z.md  ->  `fuente/traza.toml`  [ruta]  objetivo: fuente/traza.toml
  docs/indice/REPORTE_frio_20261114T203442Z.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/REPORTE_frio_20261114T203442Z.md  ->  `/tmp/ckm_frio_20261114T203442Z`  [ruta]  objetivo: /tmp/ckm_frio_20261114T203442Z
  docs/indice/REPORTE_frio_20261114T203442Z.md  ->  `fuente/traza.toml`  [ruta]  objetivo: fuente/traza.toml
  docs/indice/REPORTE_frio_20261117T012047Z.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/REPORTE_frio_20261117T012047Z.md  ->  `/tmp/ckm_frio_20261117T012047Z`  [ruta]  objetivo: /tmp/ckm_frio_20261117T012047Z
  docs/indice/REPORTE_frio_20261117T012047Z.md  ->  `fuente/traza.toml`  [ruta]  objetivo: fuente/traza.toml
  docs/indice/REPORTE_frio_20261117T013055Z.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/REPORTE_frio_20261117T013055Z.md  ->  `/tmp/ckm_frio_20261117T013055Z`  [ruta]  objetivo: /tmp/ckm_frio_20261117T013055Z
  docs/indice/REPORTE_frio_20261117T013055Z.md  ->  `fuente/traza.toml`  [ruta]  objetivo: fuente/traza.toml
  docs/indice/REPORTE_frio_20261118T055151Z.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/indice/REPORTE_frio_20261118T055151Z.md  ->  `/tmp/ckm_frio_20261118T055151Z`  [ruta]  objetivo: /tmp/ckm_frio_20261118T055151Z
  docs/indice/REPORTE_frio_20261118T055151Z.md  ->  `fuente/traza.toml`  [ruta]  objetivo: fuente/traza.toml
  docs/informe_tecnico_ckm_loc0530_.md  ->  `services/fabrication_service.py`  [ruta]  objetivo: services/fabrication_service.py
  docs/opus/ASSETS_opus_v1.md  ->  `___src_tools/cold-referee.skill`  [ref_a_funcion]  objetivo: ___src_tools/cold-referee.py
  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md  ->  `P1P4/BORRADOR_REG_p1_p4_no_testeables_en_w_snapshot_v1.md`  [ruta]  objetivo: P1P4/BORRADOR_REG_p1_p4_no_testeables_en_w_snapshot_v1.md
  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md  ->  `registers/REG_destruccion_recuperacion_v1`  [ruta]  objetivo: registers/REG_destruccion_recuperacion_v1
  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md  ->  `P1P4/OBS_P1_run_P1_y_coercitividad_04oct_v1.md`  [ruta]  objetivo: P1P4/OBS_P1_run_P1_y_coercitividad_04oct_v1.md
  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md  ->  `P1P4/INFORME_replica_Aiyappa_fig5_v1.md`  [ruta]  objetivo: P1P4/INFORME_replica_Aiyappa_fig5_v1.md
  docs/opus/COMPOSICION_de_perspectivas_10nov2026.md  ->  `docs/opus/COMPOSICION_dibujo_ordenes_k_14nov2026.svg`  [ref_a_funcion]  objetivo: docs/opus/COMPOSICION_dibujo_ordenes_k_14nov2026.py
  docs/opus/CONSIDERACIONES_v33_24oct2026.md  ->  `docs/REG_borrador_calibrate_no_corre_en_el_build.md`  [ruta]  objetivo: docs/REG_borrador_calibrate_no_corre_en_el_build.md
  docs/opus/CONSIDERACIONES_v33_24oct2026.md  ->  `docs/REG_borrador_serie2_caso0_intento3.md`  [ruta]  objetivo: docs/REG_borrador_serie2_caso0_intento3.md
  docs/opus/ESTADO_al_cortar_09nov2026.md  ->  `services/fabrication_service`  [ruta]  objetivo: services/fabrication_service
  docs/opus/ESTADO_al_cortar_14nov2026.md  ->  `docs/opus/COMPOSICION_dibujo_ordenes_k_14nov2026.svg`  [ref_a_funcion]  objetivo: docs/opus/COMPOSICION_dibujo_ordenes_k_14nov2026.py
  docs/opus/ESTADO_al_cortar_16nov2026.md  ->  `/workflow/`  [ruta]  objetivo: /workflow/
  docs/opus/ESTADO_al_cortar_16nov2026.md  ->  `docs/tasks/DRAFT_REG_serie2_caso1_v1.md`  [ruta]  objetivo: docs/tasks/DRAFT_REG_serie2_caso1_v1.md
  docs/opus/NECESIDADES_v33_y_tareas_repo_29oct2026.md  ->  `docs/opus/PAPER_Landscape_Driven_Device_v33_borrador_opus.md`  [ruta]  objetivo: docs/opus/PAPER_Landscape_Driven_Device_v33_borrador_opus.md
  docs/opus/PAPER_Landscape_Driven_Device_v46_borrador_opus.md  ->  `docs/REG_borrador_serie2_caso0_intento3.md`  [ruta]  objetivo: docs/REG_borrador_serie2_caso0_intento3.md
  docs/opus/PAPER_Landscape_Driven_Device_v46_borrador_opus.md  ->  `/ui/`  [ruta]  objetivo: /ui/
  docs/opus/PAPER_Landscape_Driven_Device_v46_print_ES_opus.md  ->  `/ui/`  [ruta]  objetivo: /ui/
  docs/opus/PAPER_Landscape_Driven_Device_v46_print_opus.md  ->  `/ui/`  [ruta]  objetivo: /ui/
  docs/opus/PENDIENTES_delamor_05nov2026.md  ->  `experiments/monitor_service.py`  [ruta]  objetivo: experiments/monitor_service.py
  docs/opus/PENDIENTES_delamor_05nov2026.md  ->  `contexto_claude/PENDIENTES_delamor_30oct2026_con_lo_pegado_del_chat_03nov2026.md`  [ruta]  objetivo: contexto_claude/PENDIENTES_delamor_30oct2026_con_lo_pegado_del_chat_03nov2026.md
  docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md  ->  `tools/sync_main.ps1`  [ruta]  objetivo: tools/sync_main.ps1
  docs/opus/PLAN_v33_28oct2026.md  ->  `docs/opus/ESTADO_al_cortar_24oct2026.md`  [ruta]  objetivo: docs/opus/ESTADO_al_cortar_24oct2026.md
  docs/opus/PLAN_v33_28oct2026.md  ->  `docs/opus/PAPER_Landscape_Driven_Device_v32_borrador_opus.md`  [ruta]  objetivo: docs/opus/PAPER_Landscape_Driven_Device_v32_borrador_opus.md
  docs/opus/REVIEW_PAPER_v31_2026-10-22.md  ->  `docs/REG_borrador_serie2_caso0_intento3.md`  [ruta]  objetivo: docs/REG_borrador_serie2_caso0_intento3.md
  docs/opus/REVIEW_REPORT_PAPER_v32.md  ->  `docs/REG_borrador_serie2_caso0_intento3.md`  [ruta]  objetivo: docs/REG_borrador_serie2_caso0_intento3.md
  docs/opus/TASK_iap_serie2_caso0_v1.md  ->  `registers/iap_serie2/`  [ruta]  objetivo: registers/iap_serie2/
  docs/opus/TASK_iap_serie2_caso0_v1.md  ->  `iap_chatroom/criterio_local.py`  [ruta]  objetivo: iap_chatroom/criterio_local.py
  docs/opus/TEXTO_PARA_CODE_35_CODESPACE_CKMDATASETS_traer_datasets_private_13nov2026.md  ->  `process/datasets_private/`  [ruta]  objetivo: process/datasets_private/
  docs/opus/TEXTO_PARA_CODE_35_CODESPACE_CKMDATASETS_traer_datasets_private_13nov2026.md  ->  `/workspaces/ckm`  [ruta]  objetivo: /workspaces/ckm
  docs/opus/VERIF_PLAN_v33_contra_mapa_29oct2026.md  ->  `docs/opus/PAPER_Landscape_Driven_Device_v32_borrador_opus.md`  [ruta]  objetivo: docs/opus/PAPER_Landscape_Driven_Device_v32_borrador_opus.md
  docs/opus/WORKFLOW_TRUST_v1.md  ->  `___src_tools/cold-referee.skill`  [ref_a_funcion]  objetivo: ___src_tools/cold-referee.py
  docs/opus/WORKFLOW_TRUST_v1.md  ->  `tools/sync_main.ps1`  [ruta]  objetivo: tools/sync_main.ps1
  docs/opus/aporte_vs_rueda_14oct2026.md  ->  `claude/verificacion_review_kimi_12oct2026.md`  [ruta]  objetivo: claude/verificacion_review_kimi_12oct2026.md
  docs/opus/datasets_que_es_publicable_15oct2026.md  ->  `trace/schema_preview.txt`  [ruta]  objetivo: trace/schema_preview.txt
  docs/opus/decisiones_en_el_acto.md  ->  `services/fabrication_service`  [ruta]  objetivo: services/fabrication_service
  docs/opus/decisiones_en_el_acto.md  ->  `iap_chatroom/.env`  [ruta]  objetivo: iap_chatroom/.env
  docs/opus/decisiones_en_el_acto.md  ->  `process/datasets_private/`  [ruta]  objetivo: process/datasets_private/
  docs/opus/decisiones_en_el_acto.md  ->  `process/datasets_private/fourforums_W_v8n/`  [ruta]  objetivo: process/datasets_private/fourforums_W_v8n/
  docs/opus/decisiones_en_el_acto.md  ->  `tools/sync_main.ps1`  [ruta]  objetivo: tools/sync_main.ps1
  docs/opus/decisiones_en_el_acto.md  ->  `/workflow/`  [ruta]  objetivo: /workflow/
  docs/opus/decisiones_en_el_acto.md  ->  `docs/tasks/DRAFT_REG_serie2_caso1_v1.md`  [ruta]  objetivo: docs/tasks/DRAFT_REG_serie2_caso1_v1.md
  docs/opus/decisiones_en_el_acto.md  ->  `qwen/qwen3.8-27b`  [ref_a_funcion]  objetivo: qwen/qwen3.py
  docs/opus/decisiones_en_el_acto.md  ->  `/ui/`  [ruta]  objetivo: /ui/
  docs/opus/decisiones_en_el_acto_13a15oct2026.md  ->  `docs/tasks/declaracion_extraccion_W_14oct2026.md`  [ruta]  objetivo: docs/tasks/declaracion_extraccion_W_14oct2026.md
  docs/opus/decisiones_en_el_acto_13a15oct2026.md  ->  `.git/objects/maintenance.lock`  [ref_a_funcion]  objetivo: .git/objects/maintenance.py
  docs/opus/decisiones_en_el_acto_13a15oct2026.md  ->  `.git/stale-maintenance-lock-opus-13oct`  [ruta]  objetivo: .git/stale-maintenance-lock-opus-13oct
  docs/opus/decisiones_en_el_acto_13a15oct2026.md  ->  `textos_para_code/TEXTO_PARA_CODE_freeze_CPE_CPM_15oct2026.md`  [ruta]  objetivo: textos_para_code/TEXTO_PARA_CODE_freeze_CPE_CPM_15oct2026.md
  docs/opus/lectura_pipeline_fourforums_v8g_15oct2026.md  ->  `trace/DOC_ckm_scripts_v1.md`  [ruta]  objetivo: trace/DOC_ckm_scripts_v1.md
  docs/opus/textos_para_code/TEXTO_PARA_CODE_CP0_ckmdatasets_15oct2026.md  ->  `.devcontainer/devcontainer.json`  [ruta]  objetivo: .devcontainer/devcontainer.json
  docs/opus/textos_para_code/TEXTO_PARA_CODE_CP0_ckmdatasets_15oct2026.md  ->  `trace/DOC_ckm_scripts_v1.md`  [ruta]  objetivo: trace/DOC_ckm_scripts_v1.md
  docs/opus/textos_para_code/TEXTO_PARA_CODE_CP0_ckmdatasets_15oct2026.md  ->  `trace/FORUMS_IACv2_README.txt`  [ruta]  objetivo: trace/FORUMS_IACv2_README.txt
  docs/opus/textos_para_code/TEXTO_PARA_CODE_CP1_declaracion_14oct2026.md  ->  `docs/tasks/declaracion_extraccion_W_14oct2026.md`  [ruta]  objetivo: docs/tasks/declaracion_extraccion_W_14oct2026.md
  docs/opus/textos_para_code/TEXTO_PARA_CODE_REG_y_pool_21oct2026.md  ->  `docs/REG_borrador_serie2_caso0_intento1.md`  [ruta]  objetivo: docs/REG_borrador_serie2_caso0_intento1.md
  docs/opus/textos_para_code/TEXTO_PARA_CODE_intento2_21oct2026.md  ->  `docs/REG_borrador_serie2_caso0_intento1.md`  [ruta]  objetivo: docs/REG_borrador_serie2_caso0_intento1.md
  docs/paper/_traza_paper_v27/PROPUESTA_estructura_modelo_formal_paper_v27_antes_regimenes.md  ->  `verificacion_p1_p4_04oct/INFORME_verificacion_P1_P4_v2.md`  [ruta]  objetivo: verificacion_p1_p4_04oct/INFORME_verificacion_P1_P4_v2.md
  docs/tasks/BANDEJA_code.md  ->  `iap_chatroom/cases/`  [ruta]  objetivo: iap_chatroom/cases/
  docs/tasks/BANDEJA_code.md  ->  `experiments/exp_p1_histeresis.py`  [ruta]  objetivo: experiments/exp_p1_histeresis.py
  docs/tasks/BANDEJA_code.md  ->  `tests/test_ckm_landscape_config.py`  [ruta]  objetivo: tests/test_ckm_landscape_config.py
  docs/tasks/BANDEJA_code.md  ->  `services/fabrication_service`  [ruta]  objetivo: services/fabrication_service
  docs/tasks/BANDEJA_code.md  ->  `tools/sync_main.ps1`  [ruta]  objetivo: tools/sync_main.ps1
  docs/tasks/BANDEJA_code.md  ->  `.git/index.lock`  [ref_a_funcion]  objetivo: .git/index.py
  docs/tasks/BANDEJA_code.md  ->  `iap_chatroom/.env`  [ruta]  objetivo: iap_chatroom/.env
  docs/tasks/BANDEJA_code.md  ->  `process/datasets_private/`  [ruta]  objetivo: process/datasets_private/
  docs/tasks/BANDEJA_code.md  ->  `/home/codespace/.config/git/ignore:1`  [ruta]  objetivo: /home/codespace/.config/git/ignore:1
  docs/tasks/BANDEJA_code.md  ->  `baseline_d_ckm.py/.json`  [ruta]  objetivo: baseline_d_ckm.py/.json
  docs/tasks/BANDEJA_code.md  ->  `logs/keepalive.pid`  [ref_a_funcion]  objetivo: logs/keepalive.py
  docs/tasks/BANDEJA_code.md  ->  `../afuera`  [ruta]  objetivo: ../afuera
  docs/tasks/BANDEJA_code.md  ->  `process/corpus_state.json.bak_1793150043_serie2_caso0`  [ref_a_funcion]  objetivo: process/corpus_state.json.py
  docs/tasks/BANDEJA_code.md  ->  `process/iap/corpus_state.json.bak_1784685610_caso09_run2`  [ref_a_funcion]  objetivo: process/iap/corpus_state.json.py
  docs/tasks/BANDEJA_code.md  ->  `process/README_process.md`  [ruta]  objetivo: process/README_process.md
  docs/tasks/BANDEJA_code.md  ->  `/workspaces/`  [ruta]  objetivo: /workspaces/
  docs/tasks/BANDEJA_code.md  ->  `/workflow/`  [ruta]  objetivo: /workflow/
  docs/tasks/BANDEJA_code.md  ->  `services/hopfield_sampling.py`  [ruta]  objetivo: services/hopfield_sampling.py
  docs/tasks/BANDEJA_code.md  ->  `docs/tasks/DRAFT_REG_diversity_criteria_vs_code_v1.md`  [ruta]  objetivo: docs/tasks/DRAFT_REG_diversity_criteria_vs_code_v1.md
  docs/tasks/BANDEJA_code.md  ->  `docs/tasks/DRAFT_REG_serie2_caso1_v1.md`  [ruta]  objetivo: docs/tasks/DRAFT_REG_serie2_caso1_v1.md
  docs/tasks/BANDEJA_code.md  ->  `qwen/qwen3.8-27b`  [ref_a_funcion]  objetivo: qwen/qwen3.py
  docs/tasks/BANDEJA_code.md  ->  `/ui`  [ruta]  objetivo: /ui
  docs/tasks/BANDEJA_code.md  ->  `/ui/`  [ruta]  objetivo: /ui/
  docs/tasks/BANDEJA_code.md  ->  `docs/tasks/DRAFT_REG_serie2_caso2_v1.md`  [ruta]  objetivo: docs/tasks/DRAFT_REG_serie2_caso2_v1.md
  docs/tasks/BANDEJA_code.md  ->  `docs/tasks/DRAFT_REG_serie2_caso3_v1.md`  [ruta]  objetivo: docs/tasks/DRAFT_REG_serie2_caso3_v1.md
  docs/tasks/BANDEJA_code.md  ->  `docs/opus/decisiones_en_el_acto_sin_PC_19-20nov2026-1.md`  [ruta]  objetivo: docs/opus/decisiones_en_el_acto_sin_PC_19-20nov2026-1.md
  docs/tasks/BANDEJA_opus.md  ->  `process/datasets_private/`  [ruta]  objetivo: process/datasets_private/
  docs/tasks/BANDEJA_opus.md  ->  `tools/sync_main.ps1`  [ruta]  objetivo: tools/sync_main.ps1
  docs/tasks/BANDEJA_opus.md  ->  `iap_chatroom/.env`  [ruta]  objetivo: iap_chatroom/.env
  docs/tasks/BANDEJA_opus.md  ->  `/workflow/`  [ruta]  objetivo: /workflow/
  docs/tasks/BANDEJA_opus.md  ->  `qwen/qwen3.8-27b`  [ref_a_funcion]  objetivo: qwen/qwen3.py
  docs/tasks/CLASIFICACION_iap_chatroom_tests_v1.md  ->  `iap_chatroom/cases/`  [ruta]  objetivo: iap_chatroom/cases/
  docs/tasks/CLASIFICACION_iap_chatroom_tests_v1.md  ->  `iap_chatroom/cases/caso_serie2_caso0.py`  [ruta]  objetivo: iap_chatroom/cases/caso_serie2_caso0.py
  docs/tasks/CLASIFICACION_iap_chatroom_tests_v1.md  ->  `experiments/corpus/`  [ruta]  objetivo: experiments/corpus/
  docs/tasks/DECISIONES_opus.md  ->  `providers/__pycache__/`  [ruta]  objetivo: providers/__pycache__/
  docs/tasks/DECISIONES_opus.md  ->  `qwen/qwen3.8-27b`  [ref_a_funcion]  objetivo: qwen/qwen3.py
  docs/tasks/DECISIONES_opus.md  ->  `/api/monitor`  [ruta]  objetivo: /api/monitor
  docs/tasks/DECISIONES_opus.md  ->  `iap_chatroom/criterio_local.py`  [ruta]  objetivo: iap_chatroom/criterio_local.py
  docs/tasks/DECISIONES_opus.md  ->  `tests/test_criterio_local_cp3.py`  [ruta]  objetivo: tests/test_criterio_local_cp3.py
  docs/tasks/DECISIONES_opus.md  ->  `claude/decisiones_en_el_acto.md`  [ruta]  objetivo: claude/decisiones_en_el_acto.md
  docs/tasks/DECISIONES_opus.md  ->  `iap_chatroom/criterio_local.py:353`  [cita_por_linea]  objetivo: iap_chatroom/criterio_local.py
  docs/tasks/DECISIONES_opus.md  ->  `process/channel_ticks.jsonl.bak_1793315609_serie2_caso0`  [ref_a_funcion]  objetivo: process/channel_ticks.jsonl.py
  docs/tasks/DECISIONES_opus.md  ->  `docs/tasks/DRAFT_REG_serie2_caso1_v1.md`  [ruta]  objetivo: docs/tasks/DRAFT_REG_serie2_caso1_v1.md
  docs/tasks/ESTADO_CKMlandscapeConfig_v3.md  ->  `tests/test_ckm_landscape_config.py`  [ruta]  objetivo: tests/test_ckm_landscape_config.py
  docs/tasks/ESTADO_CKMlandscapeConfig_v3.md  ->  `P1P4/run_conteo_vs_masa_04oct/conteo_vs_masa.py`  [ruta]  objetivo: P1P4/run_conteo_vs_masa_04oct/conteo_vs_masa.py
  docs/tasks/ESTADO_canal_iap_clock_iniciativa_v2.md  ->  `tests/test_criterio_local.py`  [ruta]  objetivo: tests/test_criterio_local.py
  docs/tasks/ESTADO_canal_iap_clock_iniciativa_v2.md  ->  `iap_chatroom/criterio_local.py`  [ruta]  objetivo: iap_chatroom/criterio_local.py
  docs/tasks/ESTADO_canal_iap_clock_iniciativa_v2.md  ->  `providers/__pycache__/`  [ruta]  objetivo: providers/__pycache__/
  docs/tasks/ESTADO_fixes_vivos.md  ->  `/api/monitor`  [ruta]  objetivo: /api/monitor
  docs/tasks/ESTADO_fixes_vivos.md  ->  `/api/monitor/state`  [ruta]  objetivo: /api/monitor/state
  docs/tasks/ESTADO_texto21_caso0_intento5_vivo.md  ->  `docs/REG_borrador_serie2_caso0_intento5.md`  [ruta]  objetivo: docs/REG_borrador_serie2_caso0_intento5.md
  docs/tasks/ESTADO_texto21_caso0_intento5_vivo.md  ->  `qwen/qwen3.8-27b`  [ref_a_funcion]  objetivo: qwen/qwen3.py
  docs/tasks/ESTADO_texto24_se_para_simpson_segmento_vertical.md  ->  `experiments/monitor_service.py`  [ruta]  objetivo: experiments/monitor_service.py
  docs/tasks/ESTADO_texto28_docstrings_contra_codigo.md  ->  `services/fabrication_service.py`  [ruta]  objetivo: services/fabrication_service.py
  docs/tasks/ESTADO_texto30_respaldo_y_oneshot.md  ->  `iap_chatroom/.env`  [ruta]  objetivo: iap_chatroom/.env
  docs/tasks/ESTADO_texto31_P23_no_medido.md  ->  `iap_chatroom/.env`  [ruta]  objetivo: iap_chatroom/.env
  docs/tasks/MECANISMO_texto34.md  ->  `docs/tasks/MECANISMO_texto30.md`  [ruta]  objetivo: docs/tasks/MECANISMO_texto30.md
  docs/tasks/MECANISMO_texto34.md  ->  `process/datasets_private/`  [ruta]  objetivo: process/datasets_private/
  docs/tasks/NOTA_orden_tasks_06oct_v1.md  ->  `docs/tasks/BANDEJA_delamor.md`  [ruta]  objetivo: docs/tasks/BANDEJA_delamor.md
  docs/tasks/NOTA_orden_tasks_06oct_v1.md  ->  `.git/index.lock`  [ref_a_funcion]  objetivo: .git/index.py
  docs/tasks/PROTOCOLO_code_continuidad_v1.md  ->  `.git/index.lock`  [ref_a_funcion]  objetivo: .git/index.py
  docs/tasks/PROTOCOLO_code_continuidad_v1.md  ->  `tools/sync_main.ps1`  [ruta]  objetivo: tools/sync_main.ps1
  docs/tasks/REPORTE_generacion_textos_texto34.md  ->  `process/generacion_listados_20261113T041336Z`  [ruta]  objetivo: process/generacion_listados_20261113T041336Z
  docs/tasks/REPORTE_texto33_datos_review_v41_1.md  ->  `process/datasets_private/`  [ruta]  objetivo: process/datasets_private/
  docs/tasks/REPORT_metrics_inventory_v1.md  ->  `registers/REG_hipotesis_distancia_contextual_v2`  [ruta]  objetivo: registers/REG_hipotesis_distancia_contextual_v2
  docs/tasks/REPORT_metrics_inventory_v1.md  ->  `registers/REG_hipotesis_distancia_contextual_v1`  [ruta]  objetivo: registers/REG_hipotesis_distancia_contextual_v1
  docs/tasks/REPORT_metrics_inventory_v1.md  ->  `services/hopfield_sampling.py`  [ruta]  objetivo: services/hopfield_sampling.py
  docs/tasks/REPORT_public_release_inventory_v1.md  ->  `docs/Spike-timing-dependent_plasticity.pdf`  [ruta]  objetivo: docs/Spike-timing-dependent_plasticity.pdf
  docs/tasks/SUPERTASK_ckm_salamanca_v3.md  ->  `ckm/docs/tasks/`  [ruta]  objetivo: ckm/docs/tasks/
  docs/tasks/SUPERTASK_ckm_salamanca_v3.md  ->  `ckm/services/`  [ruta]  objetivo: ckm/services/
  docs/tasks/SUPERTASK_ckm_salamanca_v3.md  ->  `ckmdatasets/trace/`  [ruta]  objetivo: ckmdatasets/trace/
  docs/tasks/TASK_CKMlandscapeConfig_v3.md  ->  `P1P4/run_conteo_vs_masa_04oct/conteo_vs_masa.py`  [ruta]  objetivo: P1P4/run_conteo_vs_masa_04oct/conteo_vs_masa.py
  docs/tasks/TASK_armstrong_replica_addendum_v1.md  ->  `process/experiments/armstrong_stop_coco_v1.jsonl`  [ruta]  objetivo: process/experiments/armstrong_stop_coco_v1.jsonl
  docs/tasks/TASK_canal_iap_clock_iniciativa_v2.md  ->  `ckm___memories/BE/`  [ruta]  objetivo: ckm___memories/BE/
  docs/tasks/TASK_canal_iap_clock_iniciativa_v2.md  ->  `process/iap_series/`  [ruta]  objetivo: process/iap_series/
  docs/tasks/TASK_caso_15_1.md  ->  `iap_chatroom/behavior_graph.py`  [ruta]  objetivo: iap_chatroom/behavior_graph.py
  docs/tasks/TASK_d_ckm_al_engine_v1.md  ->  `services/fabrication_service.py`  [ruta]  objetivo: services/fabrication_service.py
  docs/tasks/TASK_d_ckm_al_engine_v1.md  ->  `process/baseline_d_ckm/base.json`  [ruta]  objetivo: process/baseline_d_ckm/base.json
  docs/tasks/TASK_d_ckm_formula_canonica_v1.md  ->  `process/baseline_d_ckm/base.json`  [ruta]  objetivo: process/baseline_d_ckm/base.json
  docs/tasks/TASK_fabrication_service_v2.md  ->  `services/fabrication_service.py`  [ruta]  objetivo: services/fabrication_service.py
  docs/tasks/TASK_iap_serie2_caso0_v1.md  ->  `registers/iap_serie2/`  [ruta]  objetivo: registers/iap_serie2/
  docs/tasks/TASK_iap_serie2_caso0_v1.md  ->  `iap_chatroom/criterio_local.py`  [ruta]  objetivo: iap_chatroom/criterio_local.py
  docs/tasks/TASK_metrics_inventory_v1.md  ->  `registers/REG_hipotesis_distancia_contextual_v1`  [ruta]  objetivo: registers/REG_hipotesis_distancia_contextual_v1
  docs/tasks/TASK_monitor_service_unificar_rutinas_v1.md  ->  `services/hopfield_sampling.py`  [ruta]  objetivo: services/hopfield_sampling.py
  docs/tasks/TASK_refactoring_coco_device_v1.md  ->  `services/coco_thermostat.py`  [ruta]  objetivo: services/coco_thermostat.py
  docs/tasks/TASK_refactoring_coco_device_v1.md  ->  `tests/test_coco_thermostat.py`  [ruta]  objetivo: tests/test_coco_thermostat.py
  docs/tasks/TASK_replay_sesion_trust_v2_code_paso1_v3.md  ->  `registers/REG_replay_sesion_trust_paso1_v1.md`  [ruta]  objetivo: registers/REG_replay_sesion_trust_paso1_v1.md
  docs/tasks/TASK_replay_sesion_trust_v3.md  ->  `registers/REG_replay_sesion_trust_paso1_v1.md`  [ruta]  objetivo: registers/REG_replay_sesion_trust_paso1_v1.md
  docs/tasks/TASK_salamanca_neel_coercividad_v5.md  ->  `process/initial_static_model/analytics.py`  [ruta]  objetivo: process/initial_static_model/analytics.py
  docs/tasks/TASK_salamanca_neel_coercividad_v5.md  ->  `/workspaces`  [ruta]  objetivo: /workspaces
  docs/tasks/TASK_salamanca_neel_coercividad_v5.md  ->  `process/corpus_fourforums/topic9_posts.txt`  [ruta]  objetivo: process/corpus_fourforums/topic9_posts.txt
  docs/tasks/TASK_tests_instrumento_v1.md  ->  `tests/test_marcadores_substring.py`  [ruta]  objetivo: tests/test_marcadores_substring.py
  docs/tasks/TASK_tests_instrumento_v1.md  ->  `tests/test_system_fuera_del_corpus.py`  [ruta]  objetivo: tests/test_system_fuera_del_corpus.py
  docs/tasks/TASK_tests_instrumento_v1.md  ->  `tests/test_estabilidad_instrumento.py`  [ruta]  objetivo: tests/test_estabilidad_instrumento.py
  docs/tasks/TASK_tests_instrumento_v1.md  ->  `tests/test_declaracion_w.py`  [ruta]  objetivo: tests/test_declaracion_w.py
  docs/tasks/TASK_tests_instrumento_v1.md  ->  `tests/test_coco_regla_disparo.py`  [ruta]  objetivo: tests/test_coco_regla_disparo.py
  docs/work_reports/CKM_Informe_Trabajo_v32.md  ->  `services/coco_thermostat.py`  [ruta]  objetivo: services/coco_thermostat.py
  readme/EXPERIMENTS.md  ->  `experiments/exp_p1_histeresis.py`  [ruta]  objetivo: experiments/exp_p1_histeresis.py

AMBIGUAS (nombre suelto que no está en el índice; no son rotas):
  CHANGELOG.md  ->  `_resultado.json`
  CHANGELOG.md  ->  `cases/`
  CHANGELOG.md  ->  `P1P4/`
  CLAUDE.md  ->  `.devcontainer/`
  CLAUDE.md  ->  `.vscode/`
  CLAUDE.md  ->  `.github/`
  CLAUDE.md  ->  `__pycache__/`
  CLAUDE.md  ->  `.pytest_cache/`
  README.md  ->  `storage/`
  README.md  ->  `cases/`
  README.md  ->  `README_cases.md`
  docs/BRIEF.md  ->  `enviroment/`
  docs/BRIEF.md  ->  `contexts/`
  docs/BRIEF.md  ->  `calls/`
  docs/BRIEF.md  ->  `devices/`
  docs/BRIEF.md  ->  `dyncode/`
  docs/BRIEF.md  ->  `utils/`
  docs/BRIEF.md  ->  `peace_prayer/`
  docs/BRIEF.md  ->  `be/`
  docs/NOTAS_delamor.md  ->  `Thermodynae_Link.pdf`
  docs/NOTAS_proxima_sesion_paper_v12.md  ->  `REG_situacion_medicion_ago2026_v1.md`
  docs/NOTAS_proxima_sesion_paper_v12.md  ->  `Thermodynae_Link.pdf`
  docs/NOTAS_proxima_sesion_paper_v12.md  ->  `DEFS_CKM_estado_actual_v5.md`
  docs/PROPUESTA_capa_analisis_services_v1.md  ->  `d_core.py`
  docs/PROPUESTA_capa_analisis_services_v1.md  ->  `d_analytics.py`
  docs/README.md  ->  `openaihandler.py`
  docs/README.md  ->  `be/`
  docs/README_BEGAME.md  ->  `begame/`
  docs/README_BEGAME.md  ->  `workspace/`
  docs/README_BEGAME.md  ->  `be/`
  docs/README_BEGAME.md  ->  `openaihandler.py`
  docs/README_BEGAME.md  ->  `elevenlabshandler.py`
  docs/REPORT_BE_EN.md  ->  `metalang.py`
  docs/REPORT_BE_EN.md  ->  `be/`
  docs/REPORT_HOWTHESTORYGOES.md  ->  `metalang.py`
  docs/REPORT_HOWTHESTORYGOES.md  ->  `be/`
  docs/REPORT_HOWTHESTORYGOES_EN.md  ->  `metalang.py`
  docs/REPORT_HOWTHESTORYGOES_EN.md  ->  `be/`
  docs/REVISION_docstrings_texto28.md  ->  `landscape_engine.pares_por_orbita:157`
  docs/REVISION_docstrings_texto28.md  ->  `_head.py`
  docs/REVISION_docstrings_texto28.md  ->  `REG_monitor_ckm_v1.md`
  docs/defs/DECLARACION_extraccion_W_v2.md  ->  `/`
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `P1P4/`
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `W_base_N64.json`
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `CKM_experiments_correct_N.md`
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `exp_p1_histeresis.py`
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `ckm_viz_v1.py`
  docs/defs/DEFS_CKM_estado_actual_v21.md  ->  `sweep_stop_perdida.py`
  docs/indice/FRENTES_v1.md  ->  `ckm_viz_v1.py`
  docs/opus/ARRANQUE_opus.md  ->  `claude/`
  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md  ->  `exp_p1_histeresis.py`
  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md  ->  `ckm_viz_v1.py`
  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md  ->  `sweep_stop_perdida.py`
  docs/opus/COMPARACION_review_v34_contra_v28_v32_30oct2026.md  ->  `ckmexperience/`
  docs/opus/COMPARACION_review_v34_contra_v28_v32_30oct2026.md  ->  `REVIEW_REPORT_PAPER.docx`
  docs/opus/COMPOSICION_de_perspectivas_10nov2026.md  ->  `NOTAS_tejido_structure_topology_11oct2026.md`
  docs/opus/ESTADO_al_cortar_07nov2026.md  ->  `_to_delete/`
  docs/opus/ESTADO_al_cortar_09nov2026.md  ->  `_state.json`
  docs/opus/ESTADO_al_cortar_09nov2026.md  ->  `_to_delete/`
  docs/opus/ESTADO_al_cortar_16nov2026.md  ->  `DRAFT_REG_diversity_criteria_vs_code_v1.md`
  docs/opus/KIMI_REVIEW_REPORT_PAPER_v39_print.md  ->  `KIMI_META_NOTE.md`
  docs/opus/KIMI_REVIEW_REPORT_PAPER_v39_print.md  ->  `KIMI_NTENTO.md`
  docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md  ->  `cases/`
  docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md  ->  `_to_delete/`
  docs/opus/RELECTURA_4_2_2_v36_31oct2026.md  ->  `OBS_PAPER_LDD_v36_print_delamor.md`
  docs/opus/REVIEW_REPORT_PAPER_v32.md  ->  `CHANGELOG_paper.md`
  docs/opus/TEJIDO_notes_22oct2026.md  ->  `NOTAS_tejido_structure_topology_11oct2026.md`
  docs/opus/TEJIDO_notes_22oct2026.md  ->  `AWARENESS_open_questions.md`
  docs/opus/TEJIDO_perspectivas_06nov2026.md  ->  `00_INDICE.md`
  docs/opus/TEJIDO_perspectivas_06nov2026.md  ->  `NOTAS_tejido_structure_topology_11oct2026.md`
  docs/opus/WORKFLOW_TRUST_v1.md  ->  `MODELO_generalizable_con_limite_v1_10nov2026.md`
  docs/opus/X_alcance_CKM_IAP_devices_26oct2026.md  ->  `device_skins.py`
  docs/opus/datasets_que_es_publicable_15oct2026.md  ->  `schema_preview.txt`
  docs/opus/datasets_que_es_publicable_15oct2026.md  ->  `trace/`
  docs/opus/datasets_que_es_publicable_15oct2026.md  ->  `v1/`
  docs/opus/datasets_que_es_publicable_15oct2026.md  ->  `v2/`
  docs/opus/datasets_que_es_publicable_15oct2026.md  ->  `iac.pdf`
  docs/opus/datasets_que_es_publicable_15oct2026.md  ->  `_iac/`
  docs/opus/datasets_que_es_publicable_15oct2026.md  ->  `datasets/`
  docs/opus/decisiones_en_el_acto.md  ->  `_borrador_opus.md`
  docs/opus/decisiones_en_el_acto.md  ->  `MODELO_forma_de_trabajo_TRUST_v1_10nov2026.md`
  docs/opus/decisiones_en_el_acto.md  ->  `decisiones_en_el_acto_sin_PC_19-20nov2026-1.md`
  docs/opus/decisiones_en_el_acto.md  ->  `Spike-timing-dependent_plasticity.pdf`
  docs/opus/decisiones_en_el_acto_13a15oct2026.md  ->  `claude/`
  docs/opus/declaracion_extraccion_W_14oct2026.md  ->  `/`
  docs/opus/textos_para_code/TEXTO_PARA_CODE_03_REPO_CKMDATASETS_v8i_v8j_23oct2026.md  ->  `out/`
  docs/opus/textos_para_code/TEXTO_PARA_CODE_CP1_declaracion_14oct2026.md  ->  `/`
  docs/paper/_traza_paper_v27/PROPUESTA_estructura_modelo_formal_paper_v27_antes_regimenes.md  ->  `CKM_experiments_correct_N.md`
  docs/tasks/BANDEJA_code.md  ->  `_state.json`
  docs/tasks/BANDEJA_code.md  ->  `_corpus_state.json`
  docs/tasks/BANDEJA_code.md  ->  `_summary.json`
  docs/tasks/BANDEJA_code.md  ->  `.pytest_cache/`
  docs/tasks/BANDEJA_code.md  ->  `Metodologia.docx`
  docs/tasks/BANDEJA_code.md  ->  `_resultado.json`
  docs/tasks/BANDEJA_code.md  ->  `.devcontainer/`
  docs/tasks/BANDEJA_code.md  ->  `.vscode/`
  docs/tasks/BANDEJA_code.md  ->  `.github/`
  docs/tasks/BANDEJA_code.md  ->  `MECANISMO_texto30.md`
  docs/tasks/BANDEJA_code.md  ->  `nodes_map_v8n.json`
  docs/tasks/BANDEJA_code.md  ->  `/`
  docs/tasks/BANDEJA_code.md  ->  `v6.md`
  docs/tasks/BANDEJA_code.md  ->  `DRAFT_REG_diversity_criteria_vs_code_v1.md`
  docs/tasks/BANDEJA_code.md  ->  `DRAFT_REG_serie2_caso1_v1.md`
  docs/tasks/BANDEJA_code.md  ->  `decisiones_en_el_acto_sin_PC_19-20nov2026-1.md`
  docs/tasks/BANDEJA_code.md  ->  `v44_borrador_opus.md`
  docs/tasks/BANDEJA_code.md  ->  `v44_print_opus.md`
  docs/tasks/BANDEJA_code.md  ->  `v44_print_ES_opus.md`
  docs/tasks/BANDEJA_code.md  ->  `DEFS_..._v22.md`
  docs/tasks/BANDEJA_opus.md  ->  `__pycache__/`
  docs/tasks/BANDEJA_opus.md  ->  `.pytest_cache/`
  docs/tasks/BANDEJA_opus.md  ->  `_resultado.json`
  docs/tasks/BANDEJA_opus.md  ->  `DRAFT_REG_serie2_caso1_v1.md`
  docs/tasks/CLASIFICACION_iap_chatroom_tests_v1.md  ->  `README_cases.md`
  docs/tasks/CLASIFICACION_iap_chatroom_tests_v1.md  ->  `caso_serie2_caso0.py`
  docs/tasks/DECISIONES_opus.md  ->  `test_ckm_landscape_config.py`
  docs/tasks/DECISIONES_opus.md  ->  `.devcontainer/`
  docs/tasks/DECISIONES_opus.md  ->  `criterio_local.py`
  docs/tasks/DECISIONES_opus.md  ->  `W_base_N64.json`
  docs/tasks/DECISIONES_opus.md  ->  `criterio_local.py:267`
  docs/tasks/DECISIONES_opus.md  ->  `.pytest_cache/`
  docs/tasks/ESTADO_texto28_docstrings_contra_codigo.md  ->  `_state.json`
  docs/tasks/MECANISMO_texto34.md  ->  `lugares.toml`
  docs/tasks/MECANISMO_texto34.md  ->  `.devcontainer/`
  docs/tasks/MECANISMO_texto34.md  ->  `traza.toml`
  docs/tasks/PROTOCOLO_code_continuidad_v1.md  ->  `MODELO_forma_de_trabajo_TRUST_v1_10nov2026.md`
  docs/tasks/REPORT_metrics_inventory_v1.md  ->  `v8l.py`
  docs/tasks/REPORT_metrics_inventory_v1.md  ->  `v6.md`
  docs/tasks/SUPERTASK_ckm_salamanca_v3.md  ->  `README_draft.md`
  docs/tasks/SUPERTASK_ckm_salamanca_v3.md  ->  `informes_md_draft/`
  docs/tasks/TASK_CKMlandscapeConfig_v3.md  ->  `test_ckm_landscape_config.py`
  docs/tasks/TASK_ckm_trust_rule_v1.md  ->  `criterio_local.py`
  docs/tasks/TASK_count_attractors_bias_v1.md  ->  `_vN.md`
  docs/tasks/TASK_replay_sesion_trust_v2_code_paso1_v3.md  ->  `drivers/`
  docs/tasks/TASK_replay_sesion_trust_v3.md  ->  `drivers/`
  docs/work_reports/CKM_Informe_Trabajo_v32.md  ->  `test_coco_thermostat.py`
  experiments/CERRADO_LEER_ANTES_ckm_p1p4_module.md  ->  `exp_p1_histeresis.py`
  experiments/CERRADO_LEER_ANTES_ckm_p1p4_module.md  ->  `ckm_viz_v1.py`
  readme/CONVENTIONS.md  ->  `IAC_extraccion_oposicion.md`
  readme/CONVENTIONS.md  ->  `REG_pairs_createdbate_guncontrol_v1.md`
  readme/CONVENTIONS.md  ->  `PROTOCOLO_ELICITACION_v2.md`
  readme/EXPERIMENTS.md  ->  `exp_n64_main.py`
  readme/EXPERIMENTS.md  ->  `exp_p1_histeresis.py`
  readme/EXPERIMENTS.md  ->  `ckm_viz_v1.py`
```

### Comparación 2 — cada cita archivo.py:N con su nombre al lado, contra el archivo de hoy

`python3 tools/verify/verificar_citas_por_linea.py --vivos` → salió con `1` en 1.29 s.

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

`python3 tools/verify/detectar_escritura_al_importar.py` → salió con `1` en 0.20 s.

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

`python3 tools/verify/verificar_afirmaciones.py` → salió con `1` en 0.23 s.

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

`python3 tools/verify/verificar_version_citada.py --vivos` → salió con `1` en 2.44 s.

```
VENCIDA  BRIEF_TRUST_para_Code_v1.md  cita `PAPER_Landscape_Driven_Device_v41_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (14 versión(es) más arriba)
         en docs/BRIEF_TRUST_para_Code_v1.md
VENCIDA  DEFS_CKM_estado_actual_v11.md  cita `NOTAS_proxima_sesion_paper_v11.md`  -> la más alta es `NOTAS_proxima_sesion_paper_v12.md` (1 versión(es) más arriba)
         en docs/DEFS_CKM_estado_actual_v11.md
VENCIDA  DEFS_CKM_estado_actual_v11.md  cita `MAPA_REG_corpus_v3.md`  -> la más alta es `MAPA_REG_corpus_v4.md` (1 versión(es) más arriba)
         en docs/DEFS_CKM_estado_actual_v11.md
VENCIDA  NOTAS_proxima_sesion_paper_v12.md  cita `REG_stochastic_eval_v1.md`  -> la más alta es `REG_stochastic_eval_v2.md` (1 versión(es) más arriba)
         en docs/NOTAS_proxima_sesion_paper_v12.md
VENCIDA  NOTAS_proxima_sesion_paper_v12.md  cita `PAPER_Landscape_Driven_Device_v11.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (17 versión(es) más arriba)
         en docs/NOTAS_proxima_sesion_paper_v12.md
VENCIDA  REVISION_docstrings_texto28.md  cita `PAPER_Landscape_Driven_Device_v41_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (14 versión(es) más arriba)
         en docs/REVISION_docstrings_texto28.md
VENCIDA  VERIF_repo_boltzmann_paso0_v1.md  cita `TASK_boltzmann_sampling_count_attractors_v1.md`  -> la más alta es `TASK_boltzmann_sampling_count_attractors_v3_1.md` (1 versión(es) más arriba)
         en docs/VERIF_repo_boltzmann_paso0_v1.md
VENCIDA  VERIF_repo_boltzmann_paso0_v1.md  cita `REG_stochastic_eval_v1.md`  -> la más alta es `REG_stochastic_eval_v2.md` (1 versión(es) más arriba)
         en docs/VERIF_repo_boltzmann_paso0_v1.md
VENCIDA  VERIF_repo_boltzmann_paso0_v1.md  cita `DEFS_CKM_estado_actual_v7.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (14 versión(es) más arriba)
         en docs/VERIF_repo_boltzmann_paso0_v1.md
VENCIDA  DEFS_CKM_estado_actual_v21.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/defs/DEFS_CKM_estado_actual_v21.md
VENCIDA  DEFS_CKM_estado_actual_v21.md  cita `NOTAS_proxima_sesion_paper_v11.md`  -> la más alta es `NOTAS_proxima_sesion_paper_v12.md` (1 versión(es) más arriba)
         en docs/defs/DEFS_CKM_estado_actual_v21.md
VENCIDA  DEFS_CKM_estado_actual_v21.md  cita `MAPA_REG_corpus_v3.md`  -> la más alta es `MAPA_REG_corpus_v4.md` (1 versión(es) más arriba)
         en docs/defs/DEFS_CKM_estado_actual_v21.md
VENCIDA  GLOSARIO_codigos_v1.md  cita `PAPER_Landscape_Driven_Device_v41.5_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (9 versión(es) más arriba)
         en docs/indice/GLOSARIO_codigos_v1.md
VENCIDA  GLOSARIO_scripts_py_v1.md  cita `DEFS_CKM_estado_actual_v16.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (5 versión(es) más arriba)
         en docs/indice/GLOSARIO_scripts_py_v1.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `DEFS_CKM_estado_actual_v2.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (15 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `PAPER_Landscape_Driven_Device_v10_2.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (18 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `MAPA_REG_corpus_v3.md`  -> la más alta es `MAPA_REG_corpus_v4.md` (1 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `DEFS_CKM_estado_actual_v7.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (14 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `NOTAS_proxima_sesion_paper_v11.md`  -> la más alta es `NOTAS_proxima_sesion_paper_v12.md` (1 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  BARRIDO_v33_eventos_DEFS_29oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
VENCIDA  COMPARACION_review_v34_contra_v28_v32_30oct2026.md  cita `PEDIDO_REVIEW_paper_v30_22oct2026.md`  -> la más alta es `PEDIDO_REVIEW_paper_v32_22oct2026.md` (2 versión(es) más arriba)
         en docs/opus/COMPARACION_review_v34_contra_v28_v32_30oct2026.md
VENCIDA  ESTADO_al_cortar_12nov2026.md  cita `PAPER_Landscape_Driven_Device_v41.4_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (10 versión(es) más arriba)
         en docs/opus/ESTADO_al_cortar_12nov2026.md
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
VENCIDA  INVENTARIO_versiones_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v29_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` (12 versión(es) más arriba)
         en docs/opus/INVENTARIO_versiones_paper_22oct2026.md
VENCIDA  KIMI_REVIEW_REPORT_PAPER_v39_print.md  cita `PAPER_Landscape_Driven_Device_v39_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v40.2_print_opus.md` (2 versión(es) más arriba)
         en docs/opus/KIMI_REVIEW_REPORT_PAPER_v39_print.md
VENCIDA  NECESIDADES_v33_y_tareas_repo_29oct2026.md  cita `PAPER_Landscape_Driven_Device_v33_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` (8 versión(es) más arriba)
         en docs/opus/NECESIDADES_v33_y_tareas_repo_29oct2026.md
VENCIDA  PAPER_Landscape_Driven_Device_v46_borrador_opus.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/opus/PAPER_Landscape_Driven_Device_v46_borrador_opus.md
VENCIDA  PEDIDO_REVIEW_paper_v32_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v32_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` (9 versión(es) más arriba)
         en docs/opus/PEDIDO_REVIEW_paper_v32_22oct2026.md
VENCIDA  PLAN_v33_28oct2026.md  cita `PAPER_Landscape_Driven_Device_v32_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` (9 versión(es) más arriba)
         en docs/opus/PLAN_v33_28oct2026.md
VENCIDA  REVIEW_PAPER_Landscape_Driven_Device_v34_print_30oct2026.md  cita `PAPER_Landscape_Driven_Device_v34_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v40.2_print_opus.md` (7 versión(es) más arriba)
         en docs/opus/REVIEW_PAPER_Landscape_Driven_Device_v34_print_30oct2026.md
VENCIDA  REVIEW_PAPER_v31_2026-10-22.md  cita `PAPER_Landscape_Driven_Device_v31_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` (10 versión(es) más arriba)
         en docs/opus/REVIEW_PAPER_v31_2026-10-22.md
VENCIDA  REVIEW_REPORT_PAPER_Landscape_Driven_Device_v28.md  cita `DEFS_CKM_estado_actual_v15.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (6 versión(es) más arriba)
         en docs/opus/REVIEW_REPORT_PAPER_Landscape_Driven_Device_v28.md
VENCIDA  REVIEW_REPORT_PAPER_v29_and_CKM_basal_ganglia.md  cita `DEFS_CKM_estado_actual_v15.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (6 versión(es) más arriba)
         en docs/opus/REVIEW_REPORT_PAPER_v29_and_CKM_basal_ganglia.md
VENCIDA  TEXTO_PARA_CODE_30_v2_REPO_CKM_mecanismo_relevar_glosarios_contrastar_final_10nov2026.md  cita `DEFS_CKM_estado_actual_v20.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (1 versión(es) más arriba)
         en docs/opus/TEXTO_PARA_CODE_30_v2_REPO_CKM_mecanismo_relevar_glosarios_contrastar_final_10nov2026.md
VENCIDA  TEXTO_PARA_CODE_45_REPO_CKM_secretos_documentacion_v45_27nov2026.md  cita `PAPER_Landscape_Driven_Device_v45_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (1 versión(es) más arriba)
         en docs/opus/TEXTO_PARA_CODE_45_REPO_CKM_secretos_documentacion_v45_27nov2026.md
VENCIDA  VERIF_PLAN_v33_contra_mapa_29oct2026.md  cita `PAPER_Landscape_Driven_Device_v32_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` (9 versión(es) más arriba)
         en docs/opus/VERIF_PLAN_v33_contra_mapa_29oct2026.md
VENCIDA  decisiones_en_el_acto.md  cita `PAPER_Landscape_Driven_Device_v41.2_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (12 versión(es) más arriba)
         en docs/opus/decisiones_en_el_acto.md
VENCIDA  decisiones_en_el_acto.md  cita `PAPER_Landscape_Driven_Device_v42_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_borrador_opus.md` (4 versión(es) más arriba)
         en docs/opus/decisiones_en_el_acto.md
VENCIDA  decisiones_en_el_acto_13a15oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/opus/decisiones_en_el_acto_13a15oct2026.md
VENCIDA  decisiones_en_el_acto_sin_PC_21nov2026.md  cita `PAPER_Landscape_Driven_Device_v42_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_borrador_opus.md` (4 versión(es) más arriba)
         en docs/opus/decisiones_en_el_acto_sin_PC_21nov2026.md
VENCIDA  nodo_y_W_desde_abajo_13oct2026.md  cita `DEFS_CKM_estado_actual_v16.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (5 versión(es) más arriba)
         en docs/opus/nodo_y_W_desde_abajo_13oct2026.md
VENCIDA  TEXTO_PARA_CODE_CP0_ckmdatasets_15oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/opus/textos_para_code/TEXTO_PARA_CODE_CP0_ckmdatasets_15oct2026.md
VENCIDA  TEXTO_PARA_CODE_CP1_declaracion_14oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/opus/textos_para_code/TEXTO_PARA_CODE_CP1_declaracion_14oct2026.md
VENCIDA  TEXTO_PARA_CODE_barrido_DEFS_paper_22oct2026.md  cita `DEFS_CKM_estado_actual_v17.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (4 versión(es) más arriba)
         en docs/opus/textos_para_code/TEXTO_PARA_CODE_barrido_DEFS_paper_22oct2026.md
VENCIDA  TEXTO_PARA_CODE_barrido_DEFS_paper_22oct2026.md  cita `PAPER_Landscape_Driven_Device_v29_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v40.2_borrador_opus.md` (12 versión(es) más arriba)
         en docs/opus/textos_para_code/TEXTO_PARA_CODE_barrido_DEFS_paper_22oct2026.md
VENCIDA  TEXTO_PARA_CODE_retomar_CPE_15oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/opus/textos_para_code/TEXTO_PARA_CODE_retomar_CPE_15oct2026.md
VENCIDA  PAPER_section_9_draft_v1.md  cita `CKM_Informe_Trabajo_v31.md`  -> la más alta es `CKM_Informe_Trabajo_v32.md` (1 versión(es) más arriba)
         en docs/paper/PAPER_section_9_draft_v1.md
VENCIDA  PAPER_section_9_draft_v1.md  cita `MAPA_REG_corpus_v3.md`  -> la más alta es `MAPA_REG_corpus_v4.md` (1 versión(es) más arriba)
         en docs/paper/PAPER_section_9_draft_v1.md
VENCIDA  PROPUESTA_estructura_modelo_formal_paper_v27_antes_regimenes.md  cita `PAPER_Landscape_Driven_Device_v26.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (1 versión(es) más arriba)
         en docs/paper/_traza_paper_v27/PROPUESTA_estructura_modelo_formal_paper_v27_antes_regimenes.md
VENCIDA  BANDEJA_code.md  cita `DEFS_CKM_estado_actual_v20.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (1 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `PAPER_Landscape_Driven_Device_v41.7_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_borrador_opus.md` (7 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `TASK_CKMlandscapeConfig_v2.md`  -> la más alta es `TASK_CKMlandscapeConfig_v3.md` (1 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `TASK_criterios_diversidad_services_v1.md`  -> la más alta es `TASK_criterios_diversidad_services_v6.md` (5 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `META_REG_consolidado_v2.md`  -> la más alta es `META_REG_consolidado_v6.md` (4 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `PAPER_Landscape_Driven_Device_v44_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (2 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_code.md  cita `PAPER_Landscape_Driven_Device_v41.4_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (10 versión(es) más arriba)
         en docs/tasks/BANDEJA_code.md
VENCIDA  BANDEJA_opus.md  cita `TEXTO_PARA_CODE_30_v3_REPO_CKM_respaldo_y_mecanismo_oneshot_11nov2026.md`  -> la más alta es `TEXTO_PARA_CODE_30_v3_1_REPO_CKM_respaldo_y_mecanismo_oneshot_11nov2026.md` (1 versión(es) más arriba)
         en docs/tasks/BANDEJA_opus.md
VENCIDA  DECISIONES_opus.md  cita `DEFS_CKM_estado_actual_v15.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (6 versión(es) más arriba)
         en docs/tasks/DECISIONES_opus.md
VENCIDA  DECISIONES_opus.md  cita `PAPER_Landscape_Driven_Device_v15_borrador.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v28_borrador.md` (1 versión(es) más arriba)
         en docs/tasks/DECISIONES_opus.md
VENCIDA  DECISIONES_opus.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/tasks/DECISIONES_opus.md
VENCIDA  ESTADO_TASK_mecanismo_v1.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/tasks/ESTADO_TASK_mecanismo_v1.md
VENCIDA  ESTADO_declaracion_y_condiciones_15oct2026.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/tasks/ESTADO_declaracion_y_condiciones_15oct2026.md
VENCIDA  ESTADO_texto28_docstrings_contra_codigo.md  cita `PAPER_Landscape_Driven_Device_v41_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (14 versión(es) más arriba)
         en docs/tasks/ESTADO_texto28_docstrings_contra_codigo.md
VENCIDA  PROTOCOLO_code_continuidad_v1.md  cita `TASK_CKMlandscapeConfig_v2.md`  -> la más alta es `TASK_CKMlandscapeConfig_v3.md` (1 versión(es) más arriba)
         en docs/tasks/PROTOCOLO_code_continuidad_v1.md
VENCIDA  REPORT_defaults_dependencies_v1.md  cita `PAPER_Landscape_Driven_Device_v41.8_borrador_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_borrador_opus.md` (6 versión(es) más arriba)
         en docs/tasks/REPORT_defaults_dependencies_v1.md
VENCIDA  REPORT_metrics_inventory_v1.md  cita `META_REG_consolidado_v2.md`  -> la más alta es `META_REG_consolidado_v6.md` (4 versión(es) más arriba)
         en docs/tasks/REPORT_metrics_inventory_v1.md
VENCIDA  REPORT_metrics_inventory_v1.md  cita `TASK_criterios_diversidad_services_v1.md`  -> la más alta es `TASK_criterios_diversidad_services_v6.md` (5 versión(es) más arriba)
         en docs/tasks/REPORT_metrics_inventory_v1.md
VENCIDA  SUPERTASK_ckm_salamanca_v3.md  cita `PAPER_Landscape_Driven_Device_v26.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v27.md` (1 versión(es) más arriba)
         en docs/tasks/SUPERTASK_ckm_salamanca_v3.md
VENCIDA  TASK_count_attractors_bias_v1.md  cita `REG_stochastic_eval_v1.md`  -> la más alta es `REG_stochastic_eval_v2.md` (1 versión(es) más arriba)
         en docs/tasks/TASK_count_attractors_bias_v1.md
VENCIDA  TASK_declaracion_extraccion_v1.md  cita `DECLARACION_extraccion_W_v1.md`  -> la más alta es `DECLARACION_extraccion_W_v2.md` (1 versión(es) más arriba)
         en docs/tasks/TASK_declaracion_extraccion_v1.md
VENCIDA  TASK_delta_compresiones_coco_v1.md  cita `DEFS_CKM_estado_actual_v12.md`  -> la más alta es `DEFS_CKM_estado_actual_v21.md` (9 versión(es) más arriba)
         en docs/tasks/TASK_delta_compresiones_coco_v1.md
VENCIDA  TASK_distancia_frontera_d_sigma_v1.md  cita `REG_hipotesis_distancia_contextual_v2.md`  -> la más alta es `REG_hipotesis_distancia_contextual_v4.md` (2 versión(es) más arriba)
         en docs/tasks/TASK_distancia_frontera_d_sigma_v1.md
VENCIDA  TASK_gatekeeper_C1_theta_W_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> la más alta es `PROPUESTA_ckm_landscape_dynamics_v5.md` (1 versión(es) más arriba)
         en docs/tasks/TASK_gatekeeper_C1_theta_W_v1.md
VENCIDA  TASK_invalidacion_delta_r_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> la más alta es `PROPUESTA_ckm_landscape_dynamics_v5.md` (1 versión(es) más arriba)
         en docs/tasks/TASK_invalidacion_delta_r_v1.md
VENCIDA  TASK_landscape_config_en_runs_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> la más alta es `PROPUESTA_ckm_landscape_dynamics_v5.md` (1 versión(es) más arriba)
         en docs/tasks/TASK_landscape_config_en_runs_v1.md
VENCIDA  TASK_rebuild_consulta_w_version_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> la más alta es `PROPUESTA_ckm_landscape_dynamics_v5.md` (1 versión(es) más arriba)
         en docs/tasks/TASK_rebuild_consulta_w_version_v1.md
VENCIDA  TASK_traza_gatekeeper_c1_v1.md  cita `PROPUESTA_ckm_landscape_dynamics_v4.md`  -> la más alta es `PROPUESTA_ckm_landscape_dynamics_v5.md` (1 versión(es) más arriba)
         en docs/tasks/TASK_traza_gatekeeper_c1_v1.md
VENCIDA  CKM_Informe_Trabajo_v32.md  cita `TASK_rewrite_coco_docstrings_v1.md`  -> la más alta es `TASK_rewrite_coco_docstrings_v3.md` (1 versión(es) más arriba)
         en docs/work_reports/CKM_Informe_Trabajo_v32.md
VENCIDA  THEORY.md  cita `PAPER_Landscape_Driven_Device_v41_print_opus.md`  -> la más alta es `PAPER_Landscape_Driven_Device_v46_print_opus.md` (14 versión(es) más arriba)
         en readme/THEORY.md

VENCIDAS por archivo que cita (la concentración es el dato: un archivo cuyo tema son las versiones las nombra todas):
   31  docs/opus/INVENTARIO_versiones_paper_22oct2026.md
    8  docs/tasks/BANDEJA_code.md
    6  docs/opus/BARRIDO_v33_eventos_DEFS_29oct2026.md
    3  docs/VERIF_repo_boltzmann_paso0_v1.md
    3  docs/defs/DEFS_CKM_estado_actual_v21.md
    3  docs/tasks/DECISIONES_opus.md
    2  docs/DEFS_CKM_estado_actual_v11.md
    2  docs/NOTAS_proxima_sesion_paper_v12.md
    2  docs/opus/decisiones_en_el_acto.md
    2  docs/opus/textos_para_code/TEXTO_PARA_CODE_barrido_DEFS_paper_22oct2026.md
    2  docs/paper/PAPER_section_9_draft_v1.md
    2  docs/tasks/REPORT_metrics_inventory_v1.md
    1  docs/BRIEF_TRUST_para_Code_v1.md
    1  docs/REVISION_docstrings_texto28.md
    1  docs/indice/GLOSARIO_codigos_v1.md
    1  docs/indice/GLOSARIO_scripts_py_v1.md
    1  docs/opus/COMPARACION_review_v34_contra_v28_v32_30oct2026.md
    1  docs/opus/ESTADO_al_cortar_12nov2026.md
    1  docs/opus/KIMI_REVIEW_REPORT_PAPER_v39_print.md
    1  docs/opus/NECESIDADES_v33_y_tareas_repo_29oct2026.md
    1  docs/opus/PAPER_Landscape_Driven_Device_v46_borrador_opus.md
    1  docs/opus/PEDIDO_REVIEW_paper_v32_22oct2026.md
    1  docs/opus/PLAN_v33_28oct2026.md
    1  docs/opus/REVIEW_PAPER_Landscape_Driven_Device_v34_print_30oct2026.md
    1  docs/opus/REVIEW_PAPER_v31_2026-10-22.md
    1  docs/opus/REVIEW_REPORT_PAPER_Landscape_Driven_Device_v28.md
    1  docs/opus/REVIEW_REPORT_PAPER_v29_and_CKM_basal_ganglia.md
    1  docs/opus/TEXTO_PARA_CODE_30_v2_REPO_CKM_mecanismo_relevar_glosarios_contrastar_final_10nov2026.md
    1  docs/opus/TEXTO_PARA_CODE_45_REPO_CKM_secretos_documentacion_v45_27nov2026.md
    1  docs/opus/VERIF_PLAN_v33_contra_mapa_29oct2026.md
    1  docs/opus/decisiones_en_el_acto_13a15oct2026.md
    1  docs/opus/decisiones_en_el_acto_sin_PC_21nov2026.md
    1  docs/opus/nodo_y_W_desde_abajo_13oct2026.md
    1  docs/opus/textos_para_code/TEXTO_PARA_CODE_CP0_ckmdatasets_15oct2026.md
    1  docs/opus/textos_para_code/TEXTO_PARA_CODE_CP1_declaracion_14oct2026.md
    1  docs/opus/textos_para_code/TEXTO_PARA_CODE_retomar_CPE_15oct2026.md
    1  docs/paper/_traza_paper_v27/PROPUESTA_estructura_modelo_formal_paper_v27_antes_regimenes.md
    1  docs/tasks/BANDEJA_opus.md
    1  docs/tasks/ESTADO_TASK_mecanismo_v1.md
    1  docs/tasks/ESTADO_declaracion_y_condiciones_15oct2026.md
    1  docs/tasks/ESTADO_texto28_docstrings_contra_codigo.md
    1  docs/tasks/PROTOCOLO_code_continuidad_v1.md
    1  docs/tasks/REPORT_defaults_dependencies_v1.md
    1  docs/tasks/SUPERTASK_ckm_salamanca_v3.md
    1  docs/tasks/TASK_count_attractors_bias_v1.md
    1  docs/tasks/TASK_declaracion_extraccion_v1.md
    1  docs/tasks/TASK_delta_compresiones_coco_v1.md
    1  docs/tasks/TASK_distancia_frontera_d_sigma_v1.md
    1  docs/tasks/TASK_gatekeeper_C1_theta_W_v1.md
    1  docs/tasks/TASK_invalidacion_delta_r_v1.md
    1  docs/tasks/TASK_landscape_config_en_runs_v1.md
    1  docs/tasks/TASK_rebuild_consulta_w_version_v1.md
    1  docs/tasks/TASK_traza_gatekeeper_c1_v1.md
    1  docs/work_reports/CKM_Informe_Trabajo_v32.md
    1  readme/THEORY.md

792 citas con versión revisadas en 339 archivo(s) · 109 VENCIDAS · 0 ERA_LA_MAS_ALTA · 641 AL_DIA · 42 de la familia propia (no se cuentan)
Una cita a una versión anterior puede ser traza deliberada incluso cuando la versión nueva ya existía: eso lo decide el lector (M.M.).
```

### Comparación 10 — los .py que escriben con ruta fija, contra los drivers habilitados

`python3 tools/verify/verificar_gate_vivos.py` → salió con `1` en 0.26 s.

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

**Corrieron y no contestaron lo que se les pide:**

- **12** — salió con `2`:

```
clonando /root/run/ckm-paper -> /tmp/ckm_frio_20261129T174229Z
EL CLON FALLÓ: fatal: detected dubious ownership in repository at '/root/run/ckm-paper/.git'
To add an exception for this directory, call:

	git config --global --add safe.directory /root/run/ckm-paper/.git
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.

reporte: /root/run/ckm-paper/docs/indice/REPORTE_frio_20261129T174229Z.md
```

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

