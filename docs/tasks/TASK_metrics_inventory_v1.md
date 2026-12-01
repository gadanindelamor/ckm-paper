# TASK_metrics_inventory_v1 — lo que el instrumento ya sabe medir y no usa

*Escrita por Opus 5.5 el 15 nov 2026 (21:12 UTC / 18:12 GMT−3), a pedido de delamor: "TASK: recopilar, evaluar el estado implementado, cotejar contra el código, ver divergencias, y así definir cuáles NO VAN". El nombre del archivo va en inglés por `readme/CONVENTIONS.md`, "Nombres en inglés". El contenido va en castellano.*

## Para qué

Las métricas que existen se usan y se muestran en la GUI de seguimiento (delamor, 15 nov: *"todos los que existen como métrica hay que usarlos y mostrarlos"*). Esta TASK es el paso anterior: saber qué hay, en qué estado está, y qué dice cada documento de cada métrica. Con eso, delamor decide cuáles no van.

**Esta TASK no implementa, no muestra y no corrige nada.** Lee, mide barato y reporta.

## Lo que delamor ya decidió (15 nov), y la TASK lo fija

1. **Ponderar por masa:** *"sin pesar la masa, hay que ponderar; esto hay que hacerlo"*. Donde una métrica cuenta atractores únicos sin pesarlos, el reporte lo marca, junto con la versión pesada si ya existe (por ejemplo `copresencia_pesada`, en `experiments/driver_neel_salamanca.py`). Implementarlo es otra TASK.
2. **`trace_ip`, el momento:** *"sí hay que identificarlo y mostrarlo"*. El reporte dice si hoy hay código que lo identifique. Ojo: grep de `inflection|inflexi|trace_ip` en `services/` e `iap_chatroom/`, sin los tests, no dio nada (Opus, 15 nov). Eso dice que no está escrito así, no que no exista: buscalo bajo otros nombres (CONVENTIONS, lección 2).
3. **`full_meaning`:** *"es importante, y podría ser lo de composición de perspectivas, en otro orden, aparte de lo que ya sea para COHESIÓN"*. Hoy solo existe en la DEFS. El reporte dice qué hay y qué no. **No lo diseñes.**
4. **Néel y SALAMANCA** entran en la lista.
6. **El contexto: Landscape Dynamics** (delamor, 15 nov). `analytics.py` quedó en `services/` por historia: *"se movió ahí para hacer otra cosa y quedó"*. El concepto de las propuestas era Landscape Dynamics, con tres partes: un engine (`services/landscape_engine.py`), la config (`CKMLandscapeConfig`, `services/ckm_landscape_config.py`) y las analíticas, *"Landscape Engine, Landscape Config y Landscape Analytics, ponele"*. **No es una decisión de nombre.** Agregá a cada fila una columna **"¿la necesita el instrumento para funcionar, o solo para reportar?"**. Es el criterio de delamor (15 nov, confirmado): *engine* es lo que tiene que estar sí o sí, como el motor de un videojuego; *analytics* es el reporte para monitorear lo que pasa en el instrumento, se calcule con el engine o no. Medilo así: quién la llama, y si esa llamada decide o regula algo. La marca `usado_para_regular` del panel ya separa en algunos casos. **No renombres ni muevas nada.** *(Corregido por Opus el mismo día: la primera versión decía "el módulo de destino: LandscapeAnalytics", más firme de lo que delamor lo dijo.)*
7. **Una prueba del criterio de propósito** (delamor y Opus, 15 nov, sin decidir). Cada módulo es el único escritor de una clase de cosa y la sirve a varios lectores ("es DONDE el candado"), con cohesión y acoplamiento. Agregá una columna **"por su propósito: ¿dinámica, declaración o fórmula?"**. Dinámica es relajar y muestrear. Declaración es lo que fija la config. Fórmula es calcular con insumos, sin ser dueña de ningún estado. Medí lo que se pueda medir (¿relaja?, ¿escribe estado?) y marcá como lectura lo que no. **Donde la clasificación no cierre, eso es el dato:** ahí el criterio muestra su límite. **Es una prueba, no un plan de mudanza:** delamor, *"no para poner patas para arriba el repo"*.
8. **Un solo corazón** (delamor, 15 nov). El engine es uno, y su lógica no se replica en tests ni en drivers: *"el pull a querer meter en un test o en un driver lo que ya está en el instrumento"*. Agregá una columna **"¿hay copias de esta lógica fuera del instrumento?"**, con dónde (por ejemplo `copresencia_pesada` en `experiments/driver_neel_salamanca.py`, al lado de `analytics.copresence_matrix`, y las copias `*_dev` de `experiments/`), y si la copia importa del instrumento o reescribe. **Nombrarlas, no borrarlas ni unificarlas.**
9. **Engine y analytics pueden ser dos segmentos de un mismo módulo engine**, como los segmentos de la config (delamor, 15 nov, no bloquea). El reporte no lo resuelve: si una métrica es dinámica o fórmula, eso alcanza para cualquiera de las dos formas.
5. **La salida de esta TASK es una propuesta. La decisión de cuáles no van es de delamor.**

## Punto de partida (no es la lista entera: recopilarla es la TASK)

De la revisión del 30 oct (`docs/opus/REVISION_DEFS_v20_OP_N_neel_salamanca_criterios_30oct2026.md`, §2–§5, §8 y §10), del glosario (`docs/indice/GLOSARIO_terminos_objetos_v1.md`) y de lo que Opus leyó el 15 nov:

- `services/analytics.py`: `copresence_matrix`, `cluster_nodes`, `perfect_oppositions`, `attractor_stats`, `optimal_density`. **Cambió el 7 nov (`40ffec5`), después de la revisión del 30 oct:** volvé a leerlo, no te apoyes en ella.
- `services/cluster_frontier_density.py`: la coercividad. El glosario la da como "vigente", y solo la usa `experiments/driver_neel_salamanca.py`.
- `services/landscape_engine.py`, `basin_distance`: d(σ). Devuelve `d` sin N al lado. **No normalizar** (delamor): reportá qué le falta para leerse como un par, "1 de N".
- `experiments/ckm_topology_module.py`, `check_orientability`: el xfail conceptual (`tests/test_orientability_no_mide_balance.py`).
- SALAMANCA (`registers/REG_salamanca_s1_v1.md`) y Néel (`docs/tasks/TASK_neel_separabilidad_v1.md`, `experiments/driver_neel_salamanca.py`).
- `full_meaning`, T(W) / `frac_neg`, y los criterios de W sola (`docs/CRITERIOS_diversidad_formulacion_v1.md`, D.1–D.5).
- `trace_ip` (`registers/REG_trace_ip_sesion_05oct_v1.md`; paper §8.2 y §8.3).
- Lo que el panel de Monitor calcula y no viaja (por ejemplo `c_S` y `fabrication_index`; P38) y lo que solo se mide sin regular (N_eff vertical, el presente vertical por autor, Simpson).
- `registers/REG_hipotesis_distancia_contextual_v1` a `v4`, y los META_REG.
- Lo que encuentres además. La lista de arriba es de Opus y puede tener huecos.

## Qué se reporta, por métrica

Una tabla en `docs/tasks/REPORT_metrics_inventory_v1.md` (nombre en inglés), una fila por métrica:

| métrica | qué mide (leído en el código, no en el docstring) | dónde | tests | quién la usa hoy (grep de imports y llamadas) | qué dicen la DEFS v21, el paper vigente y el glosario | divergencia | ¿cuenta sin pesar por masa? | qué haría falta para mostrarla en seguimiento | ¿la necesita para funcionar, o solo reporta? (quién la llama, y si decide o regula) | por su propósito: ¿dinámica, declaración o fórmula? | ¿hay copias fuera del instrumento? (dónde, si importa o reescribe) | propuesta: va / no va / no sé, con la razón |

- Cada celda dice cómo se supo: leído, medido o no revisado. **"no revisado" es una respuesta válida**; lo que no vale es marcar "coincide" sin haberlo mirado.
- **La divergencia se nombra y no se arregla:** ni el docstring, ni la DEFS, ni el glosario, ni el paper.
- **La propuesta es tuya, con su razón.** Si una métrica mide otra cosa que su nombre (como `check_orientability`), eso es una razón.

## Reglas

- No se toca `services/`, `iap_chatroom/`, `registers/`, el paper, las DEFS ni `fuente/`. Ningún vivo. A pytest no se le pasa nada que no sea `tests/`.
- Medir barato vale: un llamado chico, sin red, fuera de `process/`. Correr un driver de `experiments/` no vale: son drivers con código a nivel de módulo, y algunos escriben.
- Nombres nuevos en inglés.
- Una unidad: recopilar, cotejar y reportar, con reporte parcial si hace falta y **A1.PAUSA al final**. El reporte va también a la BANDEJA, con la forma del PROTOCOLO §10.8: lo que sí, lo que no y lo que no sé.
- Las horas, de `date -u`, en UTC y GMT−3. Commits nombrando archivos, sin la línea `Claude-Session`. El pull y el push en el Codespace los hace Code.

## Qué queda afuera

La GUI de seguimiento, su nombre y su diseño. La implementación de la ponderación por masa. Mostrar `trace_ip`. Todo eso va en TASKs después de que delamor decida qué va.
