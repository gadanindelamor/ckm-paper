# Frentes — primer borrador

*13 nov 2026, 03:56 UTC / 00:56 GMT−3, en `c021950`. Punto (2) del texto 34. Lo escribe Code. **Primer borrador
declarado como tal.** Cada fila dice **dónde está escrito**; ninguna copia su fuente.*

**Lo que un frente es acá:** algo abierto que espera a alguien. La columna *de quién* dice a quién:
**delamor**, **Opus**, **Code** o **un device de IAP**.

**Abandonar un frente es de delamor (`E6`): acá se propone, no se abandona.** Los candidatos van en
la tabla 4, con el motivo medido (desde cuándo sin movimiento), no con una opinión.

**Fuentes que leí:** `docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md` (las fases A–E),
`docs/opus/ESTADO_al_cortar_12nov2026.md` (el más nuevo), los 18 `docs/tasks/ESTADO_*.md`,
`docs/tasks/DECISIONES_opus.md`, `docs/opus/PENDIENTES_delamor_05nov2026.md`, las `docs/tasks/TASK_*.md`,
`docs/opus/WORKFLOW_TRUST_v1.md` §9 (trece puntos al 13 nov, 04:43 UTC) y los ítems del review de la v41.1 que quedaron para delamor
(`docs/opus/decisiones_en_el_acto.md`, 12 nov).

---

## 1. Las fases del cierre — el frente que ordena a los demás

| fase | qué es | de quién | estado hoy | dónde |
|---|---|---|---|---|
| **A — el paper** | las correcciones de hecho y el cierre de la v41 | Opus, con los ítems del grupo B en delamor | **en curso**: va la v41.5 (13 nov) | PLAN §A; `decisiones_en_el_acto.md` |
| **B — el código** | lo que el release necesita del instrumento | Code | **en curso**, sin unidad abierta | PLAN §B |
| **C — la documentación** | los `.md` contra el repo; el criterio de cierre es una ruta citada contra `git ls-files` | Code | **abierto**, con instrumento desde hoy (`tools/verify/`) | PLAN §C; el (3) del texto 34 |
| **D — el release** | repo público nuevo, Zenodo, el DOI en *Code Availability*, el PDF | delamor, con Code en lo verificable | **abierto** | PLAN §D |
| **E — limpieza de la PC** | lo de delamor | delamor | **abierto** | PLAN §E |

## 2. Lo abierto hoy, por quién espera

| # | frente | de quién | desde | dónde está escrito |
|---|---|---|---|---|
| 1 | **El texto 33: los seis ítems de datos del review de la v41.1** (32, 31, 54, 40, 44, 53), sólo lectura | **Code** | 12 nov, 07:11 UTC | `docs/opus/TEXTO_PARA_CODE_33_*.md`; `ESTADO_al_cortar_12nov2026.md` punto 3. **Nunca se ejecutó** (tensión 1 del (0) de hoy) |
| 2 | **El texto 34: los assets, los listados y el mecanismo** | **Code** | 13 nov | este archivo es parte de él |
| 3 | **Ítems 60 y 61 del review**, propuestos y sin respuesta | delamor | 12 nov | `ESTADO_al_cortar_12nov2026.md` punto 1 |
| 4 | **El resto del grupo B del review:** 49, 8, 21, 22, 24, 25, 26, 47 | delamor, de a uno | 12 nov | `decisiones_en_el_acto.md` (12 nov) |
| 5 | **La pasada de W del paper:** cada "W" suelta, a cuál nombra | Opus, después del mecanismo | 13 nov (en espera declarada) | `decisiones_en_el_acto.md` (13 nov, 01:13 UTC); la tabla 1 de `GLOSARIO_terminos_objetos_v1.md` es el insumo |
| 6 | **El vivo del caso 01** | delamor (lo lanza él) | — | `decisiones_en_el_acto.md` (12 nov) |
| 7 | **Dos lugares para las decisiones** (`DECISIONES_opus.md` y `decisiones_en_el_acto.md`) | delamor | 10 nov | WORKFLOW §9.1; PROTOCOLO §10 |
| 8 | **Dos familias de ESTADO con el mismo nombre** | delamor | 10 nov | WORKFLOW §9.2; PROTOCOLO §10 |
| 9 | **Partir `E2`:** que lo destructivo suba y lo aditivo se registre | delamor | 10 nov | WORKFLOW §9.3 |
| 10 | **`E6` cuando el pedido es de delamor** | delamor | 10 nov | WORKFLOW §9.4 |
| 11 | **Persistir mientras sucede:** guardar primero, inventariar después; los hooks | delamor | 10 nov | WORKFLOW §9.5 |
| 12 | **El estudio de la generación de textos** | delamor, con el diseño de Code | 11 nov | WORKFLOW §9.6; **es el (3) del texto 34** |
| 13 | **`tools/sync_main.ps1`:** el PROTOCOLO §9.3 lo nombra y no está en el repo | delamor | 11 nov | WORKFLOW §9.8. **Medido hoy:** el verificador de rutas lo marca como roto en el PLAN |
| 14 | **`CLAUDE.md` línea 15** dice "esperar el OK" y la nota siguiente dice que P16 lo reemplazó | **Code**, si delamor quiere | 11 nov | WORKFLOW §9.9 |
| 15 | **El BRIEF:** el estado de los frentes es del 3 oct | Opus o Code | 3 oct | WORKFLOW §9.10 |
| 16 | **Los MODELO de Fable** están en `antropic/` y no en el repo | delamor | 10 nov | WORKFLOW §9.11 |
| 17 | **Del MODELO generalizable:** el lector en frío para los reportes de Code, la forma fija de las entradas, las barandas | delamor | 10 nov | WORKFLOW §9.12 |
| 17b | **Las delegaciones:** si una delegación de delamor a Opus vale para una decisión o para su clase; la delegación en árbol (que Opus delegue en Code algo que delamor le delegó); cómo se marca, en un documento que llega a delamor, qué parte la hizo una instancia nueva | delamor | 13 nov | WORKFLOW §9.13 y §5.1 (agregada el 13 nov, 04:43 UTC) |
| 18 | **Los 13 pendientes de delamor por área** (instrumento, paper, IAP, infraestructura) | delamor | 5 nov | `PENDIENTES_delamor_05nov2026.md` §2, filas 12 a 24 |
| 19 | **Los rótulos abiertos:** `OPERADOR_STOP_COCO`, Gatekeeper, los verbos de "agregar un nodo", los prefijos BABEL | delamor | 8 oct | `PENDIENTES…05nov` fila 13; DEFS §N. (`expulsados` **se cerró** el 12 nov con "expelled") |
| 20 | **El permiso del IAC** antes de publicar (M5 del review de Kimi) | delamor | — | `PENDIENTES…05nov` fila 17 |
| 21 | **La verificación en dos pasos de GitHub** y el registro de seguridad | delamor | — | `PENDIENTES…05nov` filas 22 y 23 |
| 22 | **La capa raíz / la capa de análisis en `services/`** | delamor decide; la propuesta está escrita | — | `docs/PROPUESTA_capa_analisis_services_v1.md`; P1–P4 vigentes en `experiments/ckm_p1p4_module.py` |
| 23 | **`FabricationService`: la reescritura** sobre la base de MonitorService | Code, cuando se abra | 5 oct | `process/fabrication_service.py` como testigo |
| 24 | **El frente dinámico de P1–P4** (serie de nombres nueva) | abierto | — | `registers/REG_p1_p4_no_testeables_en_w_snapshot_v1.md` cierra el caso snapshot |
| 25 | **`landscape_delta` → rebuild:** la traza llega al COCO nuevo, no a W ni a la condición de rebuild; `should_rebuild` se calcula y no dispara | Code / Opus | — | la TASK v2 ya ejecutada; queda la parte del modelo |
| 26 | **El registro de intermitentes** y la lección de no pasar por `tail` la corrida que se quiere leer, a CONVENTIONS | Code, la próxima vez que se toque CONVENTIONS | 9 nov | `BANDEJA_opus.md` (9 nov) |

## 3. Lo que está cerrado y **no se reabre sin leer el REG que lo cerró**

Va acá para que nadie lo liste como pendiente: pasó dos veces este mes.

| cerrado | con qué | cuándo |
|---|---|---|
| **P1–P4 sobre W snapshot** | `registers/REG_p1_p4_no_testeables_en_w_snapshot_v1.md` | 11 oct |
| **P23** (el corpus armstrong de 40) | los 6 "no medido" con su motivo fechado; no se regenera nada | 12 nov |
| **La regla de checkpoints (P16)** | respuesta de delamor del 27 oct; está en `CLAUDE.md` desde el 11 nov | 27 oct / 11 nov |
| **Qué se trackea** (camino A) | todo lo que se genera entra; `.env`, claves y conf del entorno no | 11 nov |
| **El rótulo "expelled"** | DEFS §N, bloque v21, y el paper v41.4 | 12 nov |
| **Los intermitentes de la suite** | 42 tests con reloj lógico en el helper `_correr` | 12 nov |
| **D_ckm canónica (N_eff), COCO regulador, chau regresión** | `docs/defs/DEFS_CKM_estado_actual_v21.md` | vigente |

## 4. Candidatos a abandono — **propuestos, no abandonados** (`E6`)

El motivo es medido: *desde cuándo sin movimiento*, o *sin razón escrita*. La decisión es de delamor.

| candidato | motivo medido | qué se perdería | dónde |
|---|---|---|---|
| **`scripts/keepalive.sh`** | 21 líneas, del 9 oct, nunca corrió desde el índice; el que corre es `tools/keepalive.sh` (PID 1104 hoy). **No se sabe si es precursor o segundo intento** y eso ya está dicho | nada que no esté en el otro | BANDEJA, 11 nov |
| **Las TASK `CKMlandscapeConfig_v1` y `v2`** | la v3 las reemplaza; su CP abierto es de octubre | la traza queda igual en el repo | `docs/tasks/` |
| **`docs/BRIEF.md`** (sin `_TRUST_para_Code_v1`) | el verificador de rutas de hoy no le encuentra ninguna ruta viva, sólo 8 nombres sueltos | hay que mirarlo antes: puede ser traza vieja | `docs/` |
| **`experiments/exp_p1_histeresis.py` y `ckm_viz_v1.py`** citados en EXPERIMENTS y en la DEFS | verificado el 9 nov con `git log --all --diff-filter=A`: **nunca entraron a ninguna rama**. Los números de esa página no se reproducen desde el repo | nada: no existen. Lo que se decide es qué dice el `.md` | BANDEJA, 9 nov |
| **`iap_chatroom/cases/`** citado en README y en la DEFS | declarado como "todavía no existe" desde octubre | nada; es una referencia hacia adelante | el (5) del texto 29 |
| **`process/datasets_private/`** citado en `CLAUDE.md` | **la carpeta no existe** y el camino A dijo que entraba (11 nov). O entra, o la línea sale | la frase de CLAUDE.md quedaría sin referente | medido hoy por `tools/verify/verificar_rutas_en_md.py` |

**Lo que no propongo abandonar, y lo digo para que no se lea como omisión:** nada de `registers/`
(Clase R), nada de `process/` (es traza por definición), y ninguna de las TASK que un REG cita.

## 5. Lo que este borrador no sabe (M.M.)

- **El estado interno de cada uno de los 18 `docs/tasks/ESTADO_*.md`:** miré los dos más nuevos
  (textos 30 y 31, los dos cerrados) y los nombres de los demás. Si alguno dice "en curso", no lo vi.
- **Los ítems del review de la v41.1 que quedaron para delamor** los tomé de la lista del triage en
  `decisiones_en_el_acto.md`, no del REVIEW completo (62 ítems).
- **Desde cuándo sin movimiento** lo medí con lo que los `.md` dicen, no con `git log` por frente.
- **Nada de lo que viva sólo en la PC de delamor o en `antropic/`.**
