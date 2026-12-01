# TASK_metrics_integration_v1 — las métricas que existen, adentro del instrumento

*Escrita por Opus 5.5 el 17 nov 2026 (00:08 UTC / 21:08 GMT−3), con la decisión de delamor del mismo día (`decisiones_en_el_acto.md`). El nombre va en inglés por `readme/CONVENTIONS.md`.*

## Lo que decidió delamor, y la TASK lo fija

- *"Las quiero a todas en el instrumento, en analytics o donde sea… corregidas, validadas… lo que no cuesta nada, en el código va, si es correcta la medición."*
- *"Está en el código, en el módulo de analíticas o donde sea, se calcula correctamente, se reporta, funciona. Luego veré gráficamente en la GUI de seguimiento… cuáles tienen sentido y cuáles no."*

Entonces:
1. **Todo entra como medición que reporta,** con `usado_para_regular: False`. Nada regula: COCO, `calibrate` y el gate siguen exactamente igual. Por eso ninguna métrica espera una decisión sobre qué significa: eso lo decide delamor después, mirándolas.
2. **Cada métrica entra validada:** un control con resultado conocido (plantado, enumerado o la versión anterior), y tests. Si no se puede validar, no entra, y se dice por qué.
3. **Se reporta donde lo lee la GUI de seguimiento:** el panel de Monitor y `monitor_trajectory.jsonl`. **La línea del campo que lee el device no cambia** (decisión del 15 nov).
4. **Un solo corazón:** lo que ya está escrito en un driver se trae y se importa; no se reescribe dos veces. La copia del driver pasa a importar la del instrumento.

**Afuera:** `full_meaning`. Tiene un criterio escrito (`META_REG_consolidado_v2`: `R(t) > k AND A(0) > θ_A AND T > τ`), pero sus tres umbrales no tienen valores y `A(0)` es del conteo anterior: no se puede calcular sin decidirlos, y eso es de delamor; `optimal_density`, que mide una propiedad del modelo y no una corrida; y `check_orientability` con ese nombre, porque mide otra cosa.

*Actualizada por Opus el mismo día, después de leer el reporte entero: se agregaron 2b y 2c, y se corrigió lo de `full_meaning`.*

## Unidad 1 — lo barato: el código existe o son pocas líneas

Base: `docs/tasks/REPORT_metrics_inventory_v1.md` (las fichas y la opinión del §6.7) y `docs/CRITERIOS_diversidad_formulacion_v1.md`.

1. **D.5, el diagnóstico de régimen** (`diádico`, `frac_empates`, `frágil`): ¿esta W está en el régimen exacto o en el frágil? Va al lado de cada número, como `saturacion` y `condicion_W`.
2. **La cadena con peso por masa:** traé `atractores_para_clusters` y `copresencia_pesada` desde `experiments/driver_neel_salamanca.py`. Con eso: `copresence_matrix` con peso, `cluster_nodes`, `attractor_stats` (con `node_presence` pesada) y `cluster_frontier_density` (la coercividad). Control: con pesos uniformes, la versión pesada da lo mismo que la anterior (el driver ya lo verifica). **Es la decisión de delamor del 15 nov y la D2 de septiembre:** ponderar por masa.
2b. **La coercividad por los dos caminos que nombra CRITERIOS (§III.4):** por los clusters de la cadena anterior, y por una partición de W sola, el corte espectral (`particion_espectral`, el vector de Fiedler de SALAMANCA, ítem 11). Son las "dos coercividades con el mismo nombre" de la D4 de septiembre: van con **dos nombres distintos, en inglés, que declarás vos**. Y los umbrales sin criterio se declaran como lo que son: `n_clusters = 4` en `cluster_nodes` y el 0,85 de `n_saturated` en `attractor_stats`.
2c. **C.3, la masa agregada de las k cuencas más grandes** (`T_k`), que en la §6.7 Code recomendaba no poner. Entra igual (delamor: no se descarta), **con su orientación dicha donde se muestre**: `T_k` crece cuando la diversidad baja, al revés que las demás. Declará k.
3. **d(σ), `basin_distance`, como par "d de N":** con `N` y `k_max` al lado. No se normaliza. Declará cada cuántas evaluaciones se calcula, si su costo lo pide.
4. **D.4, el CV de las marginales,** sobre `node_probs`.
5. **D.2, T(W) / `frac_neg`.** Va con la condición del corpus al lado (cuántos negativos tiene W): con W ≥ 0 da 0 por teorema.
6. **D.1, el balance con signo** (triángulos frustrados). El helper ya está en `tests/test_orientability_no_mide_balance.py`, con su campo mínimo como control. Declará su costo (O(N³)).
7. **D.3, el espectro** (`λ_min`, `λ_max`, la brecha).
8. **`perfect_oppositions`,** con el umbral `−0,90` declarado como ejemplo de CRITERIOS C.5, no como calibrado. Y el `NaN` reemplazado por 0 **registrando cuáles fueron**, como pide C.5.
9. **`c_S`, `fabrication_index` y los `Delta_r_*` en la traza** que lee el seguimiento, con los nombres que ya tienen en el panel. Esto es transporte, no cálculo nuevo.

## Unidad 2 — lo que cuesta cómputo o hay que implementar

10. **Las dos medidas, banda y todo el espacio, con switch** (delamor, 16 nov). Hoy `sampling_mode` no ofrece la uniforme sobre todo el espacio: agregala. Se miden las dos; la operativa sigue siendo la banda con el plug-in. Duplica las relajaciones: medí el costo y declaralo. Si hace falta, la segunda medida se calcula con menos frecuencia, y eso se declara.
11. **SALAMANCA y Néel,** traídos desde el driver al instrumento, con su nulo, y Néel con el control positivo pendiente dicho como pendiente.
12. **`trace_ip`:** calculá los puntos de cambio de régimen sobre **las cuatro cantidades candidatas que existen** (`D_ckm`, `N_eff`, la `zone` de COCO, `temp_signal`) y reportá las cuatro. Cuál es "el" `trace_ip` lo decide delamor mirándolas; no elijas una.

## Dónde va cada cosa

Lo decidís vos y lo declarás (WORKFLOW §5.1): es operativo. Guiate por el criterio de propósito, que está en prueba (`TASK_metrics_inventory_v1`, punto 7): lo que es dinámica va con el engine, y lo que es fórmula va con las analíticas. **No hagas la mudanza de `analytics.py`**, ni la partas en segmentos: eso es otra TASK. Nombres nuevos en inglés.

## Reglas

- No se toca cómo regula COCO, ni `calibrate`, ni el gate de los vivos, ni la línea del campo del device. No se toca `registers/`, el paper, las DEFS ni `fuente/`. Ningún vivo. A pytest no se le pasa nada que no sea `tests/`.
- **El costo por evaluación de cada métrica se mide y se declara.** El vivo tiene que seguir corriendo.
- Dos unidades, cada una con reporte parcial por métrica y **A1.PAUSA al final**. Al final de cada unidad: la suite completa en serie, y el mecanismo corrido.
- El reporte va a la BANDEJA con la forma del PROTOCOLO §10.8: lo que sí, lo que no y lo que no sé.
- Las horas, de `date -u`, en UTC y GMT−3. Commits nombrando archivos, sin la línea `Claude-Session`. El pull y el push en el Codespace los hacés vos.
- **(0) primero:** evaluá esta TASK contra el repo y reportá las tensiones. Si ves un orden mejor, decilo y seguí con el tuyo, declarado.
