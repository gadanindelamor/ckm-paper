# REG_diversity_criteria_vs_code_v1 (antes DRAFT_REG_diversity_criteria_vs_code_v1)

*Pasado a `registers/` el 17 nov 2026 (22:36 UTC / 19:36 GMT−3), por orden explícita de delamor ("revisar y pasar los drafts de regs, confirmo… primero revisalos y modificalos, y luego lo pasás"), revisado y corregido antes por Opus 5.5 (sección de corrección fechada, `2d60425`). Antes era el borrador `docs/tasks/DRAFT_REG_diversity_criteria_vs_code_v1.md`. Desde acá es Clase R: no se toca.*

*16 nov 2026, 03:18 UTC / 00:18 GMT−3, en `6190322`. Lo escribe Code, a pedido de delamor:
"registra todo esto porfa, lo que te pedí y lo que encontraste".*

**Qué es esto y qué no.** Es un **borrador de REG**, entregado **fuera de `registers/`** porque
`registers/` es Clase R y los REG nuevos se entregan como borrador salvo orden explícita de delamor
(`CLAUDE.md`). Si delamor lo pasa a `registers/`, ese pase ocurre y queda fechado. **No decide nada**:
registra qué se midió, desde dónde, qué cierra y qué queda abierto.

**El nombre va en inglés** por la regla del 15 nov (`readme/CONVENTIONS.md`, "Nombres en inglés"), y
conserva el prefijo `REG_` porque es el marcador de clase. *(Decisión operativa de Code, declarada;
reversible renombrando el archivo.)*

---

## 0. ACTUALIZACIÓN — 17 nov 2026 (22:35 UTC / 19:35 GMT−3): lo que cambió después de este borrador

*Agregada por Opus 5.5 al revisar el borrador para pasarlo a `registers/`, a pedido de delamor. El cuerpo, del 16 nov, no se reescribe: esta sección dice qué de él hay que leer con fecha.*

- **`D2` está implementada** (`TASK_metrics_integration_v1`, unidad 1, Code, 17 nov, `6f0938d`). `copresence_matrix` y `node_presence` pesan por masa. El control (con pesos uniformes da lo mismo que antes) pasa.
- **El Nivel D de `D3` está implementado:** D.1 a D.5 en `services/field_diagnostics.py`, como medición que reporta. Lo que sigue abierto de `D3` es la decisión de delamor sobre el alcance, no la implementación.
- **`D4` tiene dos nombres, que propuso Code:** `copresence_cluster_coercivity` (por clusters de co-presencia, depende de la sonda) y `spectral_cut_coercivity` (por el corte espectral de W sola). **Falta el OK de delamor.**
- **Los puntos 2 y 3 del §5** (usar `fuente/afirmaciones.toml` y la comparación 7 del mecanismo para que las decisiones pendientes se vean) **son una propuesta de Code, no una decisión.** delamor, 16 nov: del mecanismo le interesan las divergencias.
- **Las métricas que existen entraron al instrumento** (delamor, 17 nov: *"las quiero a todas"*), como medición que reporta. Cuáles tienen sentido lo decide delamor mirándolas en la GUI de seguimiento.

---

## 1. Qué pidió delamor, y cuándo

| fecha | pedido, textual | dónde quedó |
|---|---|---|
| **15 nov 2026** | *"todos los que existen como métrica hay que usarlos y mostrarlos"*; y la orden: *"TASK: recopilar, evaluar el estado implementado, cotejar contra el código, ver divergencias, y así definir cuáles NO VAN"* | `docs/tasks/TASK_metrics_inventory_v1.md` (E6, Opus) |
| **15 nov 2026** | *"sin pesar la masa, hay que ponderar; esto hay que hacerlo"* | punto 1 de esa TASK |
| **15 nov 2026** | `trace_ip`: *"sí hay que identificarlo y mostrarlo"* | punto 2 |
| **15 nov 2026** | `full_meaning`: *"es importante, y podría ser lo de composición de perspectivas, en otro orden"* — **abierto** | punto 3 |
| **15 nov 2026** | *"el pull a querer meter en un test o en un driver lo que ya está en el instrumento"* — un solo corazón | punto 8 |
| **16 nov 2026** | *"CRITERIOS DE DIVERSIDAD revisalo por favor. y me das tu opinión"* | §6 de `docs/tasks/REPORT_metrics_inventory_v1.md` |

**Lo entregado:** el inventario de 29 métricas (`REPORT_metrics_inventory_v1.md` §1–§5), la revisión del
documento de criterios (§6) y la opinión (§6.7). **Cuáles no van lo decide delamor.**

---

## 2. Lo medido, con el comando

Cada línea dice desde dónde se miró. Todo sin red, sin vivo, sin correr ningún driver.

| qué | comando | resultado |
|---|---|---|
| uso de cada métrica | `grep -rn "\bNOMBRE(" --include=*.py services/ iap_chatroom/` (y por separado `experiments/`, `tests/`) | **`analytics.py`: 0 llamadas desde el instrumento** para sus cinco funciones |
| tests de `analytics.py` | `grep -rln "from analytics\|import analytics" tests/` | **vacío** |
| quién decide con cada métrica | el mismo grep sobre `coco.py`, `calibrate.py`, `gatekeeper_c1.py`, `ckm_landscape_config.py`, `ckm_trust_rule.py` | **8 necesitan, 18 reportan**, ninguna sin clasificar |
| la línea que lee un device | `python3 tools/measure/measure_gate_field_line.py` | `D_ckm=0.0 \| temp_signal=UNKNOWN \| c_S=None \| fi=None \| Delta_r=None` |
| `c_S` en las DEFS | `grep -ci "c_S"` → **0**; `grep -cF "c(S)"` → **23** | la trampa de la lección 2, en vivo |
| normalización de W | leído, `services/corpus_service.py:753-757` | `W = raw / max_abs`, con `raw` entero y `max_abs` **entero cualquiera** |
| `trace_ip`, bajo nueve nombres | `grep -rniE "trace_ip\|inflex\|inflection\|punto de quiebre\|quiebre\|breakpoint\|cambio de regimen\|regime change\|viraje"` sobre `services/`, `iap_chatroom/`, `tools/`, `tests/`, `experiments/` | **3 hits, ninguno en el instrumento** |
| D.3 espectro | `grep -rniE "eigvalsh\|eigvals\|linalg.eig\|lambda_min"` sobre `services/` e `iap_chatroom/` | **vacío** |
| D.5 diagnósticos | `grep -rniE "fragil\|diadico\|frac_empates"` sobre `services/`, `iap_chatroom/`, `tests/` | **vacío** |
| el documento citado desde el código | `grep -rn "CRITERIOS_diversidad" services/ iap_chatroom/` | **0** |
| la cadena de TASK | `grep -rln "CRITERIOS_diversidad" --include=*.md .` | **`TASK_criterios_diversidad_services_v1` a `v6`**, 9 sep 2026 |

---

## 3. Lo que esto cierra

1. **La decisión de fondo del documento de criterios está tomada en el instrumento.** Medir masas y no
   contar: `basin_masses` + `n_eff`, con COCO regulando sobre ellos, y `deprecated_count_attractors`
   marcada. Es lo que C.2 recomienda, literal.
2. **La extracción de la primitiva de órbita está hecha.** La opción B de
   `TASK_criterios_diversidad_services_v1` —*"existe tres veces… extraer… baja de tres copias a una"*—
   ocurrió con otro nombre: `landscape_engine.relax_orbit` es la única implementación, y `coco.py:778`
   y `monitor_service.py:1224` delegan. **La cuarta copia que la TASK temía sigue afuera**:
   `experiments/orbit_analytics.py:156`.
3. **`P38` está medida y cerrada.** De las cinco etiquetas del gate, dos llegan, **una es transporte**
   (`c_S` existe en el panel y no viaja) y **dos son nombre** (`fi` y `Delta_r` no existen con ese
   nombre en ninguna parte). El system prompt de la serie 2 no las explica, **por diseño** (caso 0.4a).
   Opus agregó, leyendo git: el gate las pide desde `376fc00` (20 jul) y `ckm_monitor.py` nunca las
   tuvo, así que **los vivos anteriores también vieron `None`** — leído en el código, no medido en un
   log.
4. **La pregunta que yo había dejado abierta —"¿esas seis TASK están cerradas, abandonadas o
   abiertas?"— tiene respuesta medida, y es la tercera opción.** No hay ninguna entrada de ejecución ni
   ninguna decisión registrada:
   - `D2`, `D3` y `D4` **no aparecen en `DECISIONES_opus.md`** (los tres hits de "D2/D3/D4" ahí son
     otras cosas: `P3`, una corrección y una cita de delamor);
   - `node_presence` aparece **sólo** en mis entradas de hoy (`BANDEJA_code.md`, tres líneas);
   - el único commit que tocó esos seis archivos es **`67b0202`, `"refactor: TASKs y TAREA →
     docs/tasks"`**: un **movimiento**;
   - lo único que alguien citó de esa cadena es **el preámbulo metodológico de `v6`** (*"no se toman
     decisiones ni cursos sin antes intentar comprender"*), en la BANDEJA histórica del 9–10 oct y en
     `DECISIONES_opus.md` del 10 oct, por la pregunta del ciclo ODA.
   **Es decir: de una TASK de seis versiones sobre los criterios de diversidad, lo único que circuló
   fue su última página, que no habla de los criterios.**

---

## 4. Lo que queda abierto, y de quién

**De delamor, y son las tres de septiembre, con nombre nuevo:**

| | la decisión | estado |
|---|---|---|
| **`D2`** | `node_presence` ponderada por masa (recomendada; deriva 0.03 contra 0.19) o sin ponderar | **respondida el 15 nov 2026 sin saber que era `D2`**: *"hay que ponderar"*. Falta implementarla |
| **`D3`** | el alcance: *(a) sólo Nivel A + Nivel D (W sola)*, recomendada | **abierta.** El Nivel A se hizo; el Nivel D no existe |
| **`D4`** | los nombres de las **dos coercividades** —*"dos cantidades distintas con el mismo nombre"*— | **abierta.** El glosario las sigue trayendo como dos objetos |

**De delamor, del inventario:** cuáles de las 29 métricas **no van**; `full_meaning`; y qué cantidad
usa `trace_ip`, que es elegir qué se afirma.

**Lo que falta medir, y es mío si se pide:**

- `docs/CRITERIOS_diversidad_formulacion_v1.md` **§4 contra ε**: el 46 % del documento (fracción de
  **pasos**) y el 5,1–21,5 % de ε (fracción de **estados**) son dos poblaciones y dos campos distintos.
  **No se unificaron: se nombraron.**
- métricas en `behavior_graph.py`, `gatekeeper_c1.py`, `firma_ckm.py`, `w_version.py`: **no revisadas**,
  y es el hueco más probable del inventario.
- **no existe una lista generada de todo lo que el repo calcula**, ni **una lista de TASK abiertas**.
  Las dos son un comando, y las dos son el mismo hueco: lo que no está listado no se busca.

---

## 5. La divergencia de método, que es lo que este borrador registra de verdad

**Dos de las tres cosas que delamor decidió el 15 de noviembre ya estaban planteadas como decisiones
pendientes el 9 de septiembre**, en una TASK que nadie volvió a abrir: ponderar por masa es `D2`, y "un
solo corazón" es la opción B de la misma TASK.

Es el **espejo de `P16`**. `CLAUDE.md` lo dice de un lado: *"un «sin decidir» que ya estaba decidido es
más caro que uno abierto, porque nadie lo busca"*. Esto es el otro: **un «decidir esto» que nadie busca
cuesta dos meses.** Y la causa es la misma en los dos casos: **la decisión vivía sólo dentro de una
TASK**, y una TASK no es un lugar donde se busque.

**Lo que lo haría visible ya existe en el proyecto, y no hay que inventar nada:**

1. **la fuente de una métrica se cita donde la métrica vive** — hoy ningún `.py` de `services/` cita el
   documento ni la TASK;
2. **`fuente/afirmaciones.toml` con la comparación 7** sabe sostener exactamente eso: una afirmación,
   dónde está escrita, y el comando que la verifica;
3. **`D4` es una fila de `fuente/objetos.toml`** esperando que alguien la escriba — dos cantidades con
   el mismo nombre es literalmente lo que esa familia registra.

**Mi A3, que queda en el registro:** estaba por afirmar que *"nadie sabía que lo estaba implementando"*,
y es falso. Lo habría escrito sin haber hecho el `grep` que lo desmentía, y ese `grep` lo hice **para
verificar otra frase**. Lo corregí antes del push. Y dos veces seguidas escribí la hora de un encabezado
**de memoria** y corrí `date -u` después: las dos salieron adelantadas (`CORRECCIÓN` del 16 nov en la
BANDEJA). El valor se lee primero y se pega.
