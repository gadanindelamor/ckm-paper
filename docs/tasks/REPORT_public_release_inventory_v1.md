# REPORT — el inventario del repo público — v1 — 27 nov 2026 (Code, Opus 5)

*Unidad 1 de `docs/tasks/TASK_public_release_repo_v1.md`, pedida por el texto 46. **Sondeo: sólo leí
y medí.** No se copió, no se creó y no se movió nada; no se tocó ningún archivo del repo fuera de
este reporte y de la BANDEJA. Escrito a las 08:54 UTC / 05:54 GMT−3 sobre el commit `1fcf4d4`.*

*El paper de referencia es el que indicó el texto 46: `docs/opus/PAPER_Landscape_Driven_Device_v46_print_opus.md`.*

---

## Paso (0) — tensiones

Cinco. Ninguna impidió seguir; las tres primeras cambian un número de la TASK.

1. **"Las 54 rutas" se reconcilian, y son dos cosas sumadas.** Medido con el verificador del repo
   sobre la v46 print: **40 rutas únicas** (53 apariciones) **+ 14 nombres sueltos = 54**. De los 14
   sueltos, **9 son archivos** (todos de `experiments/`) y **5 son nombres de carpeta** (`services`,
   `tests`, `tracking`, `experiments`, `process`). El número de la TASK es correcto; lo que vale
   aclarar es que no son 54 rutas con carpeta.
2. **Los REG son 15, no 16** — y coinciden **nombre por nombre** con la lista que pasó Opus. Los 15
   están en `registers/`.
3. **Mi primera medición dio 13 REG, y la diferencia tiene una causa que declaro como límite de mi
   instrumento:** `tools/verify/verificar_rutas_en_md.py` lee **sólo lo que va entre backticks**
   (`TOKEN = re.compile(r"`([^`\n]+)`")`), y el paper nombra dos REG **sin** backticks, dentro de
   notas `*[Verified: …]*`: `REG_orbitas_conjuntos_invariantes_v1` y
   `REG_unidad_texto_saturacion_v1`. Para este inventario usé una búsqueda que **también** toma los
   nombres sin backticks. **No toqué el verificador** (si hay que arreglarlo, va en un texto aparte).
   Verificado además que el límite **no** afecta a las rutas: fuera de backticks hay **0** tokens con
   forma de ruta y carpeta conocida.
4. **La lista C de la TASK dice "los tres PDF de `docs/`", y los PDF de terceros son cuatro.** Con el
   HTML, **cinco archivos de terceros, 48,32 MB**. El cuarto PDF es el hallazgo de §5.1.
5. **La versión del paper que entra a A no se puede fijar todavía:** la TASK dice "el paper aprobado
   en su versión print", la aprobada es la **v41.7** (delamor, 19 nov) y la vigente es la **v46**.
   Todo `docs/opus/` quedó en **B**, así que el paper entra cuando delamor diga cuál. Lo declaro y no
   lo decido.

---

## §1 — Cómo clasifiqué

Las reglas se aplicaron en este orden, y son las de la TASK. Cada archivo cae en una sola lista.

1. **C** — los cinco archivos de terceros (los cuatro PDF de `docs/` y la página de Google guardada);
   `.claude/`, `logs/`, `scripts/keepalive.sh`, y los sueltos de la raíz que nada cita
   (`monitor_trajectory.jsonl`, `baseline_d_ckm.json`, `baseline_d_ckm.py`).
2. **A** — `services/`, `iap_chatroom/`, `tracking/`, `tests/`, `registers/`, `docs/defs/`,
   `pyproject.toml`, `LICENSE`, `README.md`, `CHANGELOG.md`.
3. **B** — `docs/opus/`, `docs/tasks/`, `docs/work_reports/`, `docs/paper/`, `docs/indice/`,
   `readme/`, `fuente/`, `TRUST_INSTRUCTIONS.md`, `CLAUDE.md`, `LETTER.md`, y el paper en castellano
   (`*print_ES*`).
4. **A** — las condiciones congeladas de `process/`:
   `condiciones_paper_freeze_20261015/`, `paso_de_float64_hasta_05nov2026/`,
   `model_properties_front_20261004/`, `iap_series_freeze_20261008/`.
5. **A** — lo que **cita el paper** (116 archivos, resueltos) o lo que **nombra la suite** (una ruta
   literal dentro de un archivo de `tests/`).
6. **D** — todo el resto. Es la rama "no sé", y es una respuesta válida: lo que quedó ahí no se pudo
   decidir con las reglas de la TASK leyendo.

---

## §2 — Las cuatro listas

| lista | archivos | MB | qué es |
|---|---:|---:|---|
| **A** — entra | **504** | **16,05** | el instrumento, la suite, los REG, las condiciones congeladas y lo citado |
| **B** — lo decide delamor | 497 | 23,84 | el proceso: `docs/opus/`, `docs/tasks/`, los Informes, `readme/`, `fuente/` |
| **C** — no entra | 15 | 48,79 | terceros (48,32 MB de los 48,79), `.claude/`, `logs/`, estado suelto |
| **D** — no sé | 598 | 45,01 | ver §4 |
| **TOTAL** | **1614** | **133,69** | |

### A, por carpeta (las diez más grandes)

| | archivos | MB |
|---|---:|---:|
| `registers/` | 134 | 3,59 |
| `process/serie2_caso0_20261116T034400Z/` | 13 | 2,76 |
| `docs/defs/` | 18 | 1,53 |
| `experiments/_state_S2-C0/` | 11 | 1,36 |
| `process/state_S2-C0_intento6_20261106T043301Z/` | 11 | 1,36 |
| `process/paso_de_float64_hasta_05nov2026/` | 8 | 1,11 |
| `experiments/` (raíz) | 16 | 1,04 |
| `tests/` | 77 | 1,03 |
| `services/` | 19 | 0,54 |
| `process/iap_series_freeze_20261008/` | 62 | 0,44 |

**Tamaño de A: 504 archivos, 16,05 MB. Ningún archivo de A pasa de 10 MB**; el más grande es
`process/paso_de_float64_hasta_05nov2026/registro_intento5_resultado_v2.json`, 0,79 MB.

### C, completa

| MB | archivo | por qué |
|---:|---|---|
| 30,34 | `docs/cofound_colectorjustificacion de sesgo de estructura W con teoremas.pdf` | terceros — **y es la misma página de Google, ver §5.1** |
| 11,35 | `docs/hopfield distribución de tamaños de cuenca - Buscar con Google.html` | terceros; el único archivo donde gitleaks marcó algo (texto 45) |
| 5,29 | `docs/ANÁLISIS DE ESTABILIDAD … LYAPUNOV Y EL TEOREMA DE LASALLE.pdf` | terceros |
| 0,79 | `docs/Thermodynamic phase transitions … Springer Nature Link.pdf` | terceros |
| 0,55 | `docs/Spike-timing-dependent_plasticity.pdf` | terceros |
| 0,38 | `logs/` (4 archivos) | regla C |
| 0,07 | `monitor_trajectory.jsonl` | suelto de la raíz |
| 0,01 | `baseline_d_ckm.py`, `baseline_d_ckm.json` | sueltos de la raíz |
| 0,00 | `.claude/` (2), `scripts/keepalive.sh` | regla C |

---

## §3 — Verificación: lo que el paper cita queda en A

- **116 archivos citados por el paper, resueltos.** La única cita que no resuelve a un archivo es
  la ruta HTTP *served at /ui/*, no un archivo: correcto que no resuelva.
- **115 de los 116 caen en A.**
- **Los 15 REG caen en A**, los 15 por estar `registers/` entero en A:

  `REG_ckm_W_fourforums_v8n_2026-10-23` · `REG_iap_caso_12_v1` ·
  `REG_iap_serie2_caso0_intento1_v1` a `intento4_v1` · `REG_iap_serie2_caso0_intento6_v1` ·
  `REG_iap_serie2_caso1_v1` · `REG_iap_serie2_caso2_v1` · `REG_iap_serie2_caso3_v1` ·
  `REG_octava_ckm_v1` · `REG_orbitas_conjuntos_invariantes_v1` · `REG_regla_ckm_trust_v1` ·
  `REG_seleccion_nodos_desempate_v1` · `REG_unidad_texto_saturacion_v1`

- **Los 9 archivos de los nombres sueltos caen en A**: los ocho drivers de §6.9
  (`piso_del_colapso.py`, `simpson_en_las_curvas.py`, `margen_exacto_14W.py`,
  `epsilon_del_empate_16W.py`, `simetria_neff_dos.py`, `torsion_lo_que_queda_afuera.py`,
  `driver_cpe_rango_neff.py`, `cpe_0e042ac_vs_head.py`) y
  `experiments/serie2_caso0_intento5_log.json`.

### El uno que no cae en A

| archivo | lista | por qué |
|---|---|---|
| `docs/tasks/TRACKING_serie2_caso3_18nov2026.html` | **B** | la §9.2 del paper lo nombra como el ejemplo de la página exportada, y la TASK pone `docs/tasks/` entero en B |

**Es un choque entre dos reglas de la TASK**, no un error de medición: "todo lo que el paper cita
como fuente entra" contra "`docs/tasks/` lo decide delamor". Los otros dos exportados
(`TRACKING_serie2_caso1_16nov2026.html` y `..._caso2_17nov2026.html`) están en el mismo caso: no los
cita el paper, pero **sí los citan los REG de los casos 1 y 2**, que están en A.

---

## §4 — La lista D (no sé), y de qué está hecha

598 archivos, 45,01 MB. Son los que caen dentro de carpetas que la TASK pone en A **con una
condición** (`experiments/`, `tools/`, `process/`: "lo que el paper o la suite usan", "los drivers y
resultados citados", "las condiciones congeladas y lo que se cita") y que **no cumplen esa
condición**, más los `.md` sueltos de `docs/` que la TASK no nombra.

| | archivos | MB | qué es |
|---|---:|---:|---|
| `experiments/` (raíz) | 97 | 10,31 | drivers y resultados que el paper no cita y la suite no nombra |
| `process/` (raíz) | 50 | 5,77 | los `.bak_*` sueltos de estado de corridas, y otros |
| `experiments/_state_S2-C0_2026111*` ×3 | 39 | 10,20 | copias del estado de los tres vivos de nov, **duplicadas** con las de `process/` |
| `process/serie2_caso0_2026111*` ×2 | 26 | 7,44 | el estado de los vivos del 17 y 18 (el del 16 **sí** está en A, por citado) |
| `process/experiments/` | 139 | 2,98 | resultados de experimentos viejos |
| `experiments/figures/` | 13 | 3,35 | figuras |
| `docs/` (sueltos) | 37 | 1,36 | `PROPUESTA_*`, `NOTAS_*`, `REPORT_*`, DEFS viejas fuera de `docs/defs/`, `docs/lab/`, `docs/figures/` |
| `process/iap/`, `n_runs_sweep/`, `replay/`, resto | 197 | 3,60 | |

**Dos cosas de D que conviene mirar antes de decidirla:**

- **El estado de los tres vivos está dos veces**: `experiments/_state_S2-C0_2026111*` y
  `process/serie2_caso0_2026111*`. Son 10,20 + 7,44 MB. **No comparé byte a byte**, así que no afirmo
  que sean idénticos: digo que son el estado de las mismas corridas en dos lugares.
- **El vivo del 16 nov quedó en A y los del 17 y 18 en D**, y la razón es sólo que el paper cita un
  archivo del primero. Si los tres casos se publican como evidencia de §7, los tres estados van
  juntos o ninguno; eso es decisión, no medición.

---

## §5 — Lo que encontré midiendo, y no estaba pedido

### 5.1 El archivo más grande del repo es la misma página de Google, en PDF

`docs/cofound_colectorjustificacion de sesgo de estructura W con teoremas.pdf`, **30,34 MB**, es
**la impresión a PDF de la misma búsqueda** que el HTML de 11,35 MB. Medido en sus metadatos, sin
abrir el contenido:

- el campo **Title** (UTF-16BE) decodifica a **`hopfield distribución de tamaños de cuenca - Buscar con Google`**;
- **Creator** es *Mozilla/5.0 … Chrome/151.0.0.0* y **Producer** es *Skia/PDF m151* — o sea, "imprimir
  a PDF" desde Chrome.

**El nombre del archivo no dice lo que el archivo es.** Los dos juntos son **41,69 MB de los 133,69
MB del repo (31 %)**, por una sola página de resultados. Los dos están en **C**, así que ninguno va
al repo público; lo anoto porque el nombre haría pensar que el PDF es material del proyecto.

### 5.2 Un límite del escaneo del texto 45, cerrado hoy

gitleaks lee texto, y **el contenido de un PDF va comprimido**: el escaneo de ayer **no podía ver
adentro de ningún PDF**. Lo cerré hoy: inflé con `zlib` todos los streams de los cuatro PDF de
`docs/` (3.047 streams en el de 30 MB, 1.224 inflados) y busqué cuatro patrones — `AIza…`,
`data-lro-token`, claves con prefijo (`sk-`, `xox…`, `ghp_`) y `BEGIN … PRIVATE KEY`.

**Resultado: 0 de los cuatro patrones en los cuatro PDF**, tanto en los streams inflados como en los
bytes crudos. Las dos cadenas del texto 45 están **sólo** en el HTML.

---

## §6 — Las referencias que se rompen

**144 referencias**, en archivos de A que nombran rutas que quedan en B o en C. No las arreglé (la
TASK dice que se arreglan en la copia, en la unidad 2). Dónde se concentran:

| archivo de A | referencias | a qué |
|---|---:|---|
| `docs/defs/DEFS_CKM_estado_actual_v15…v21.md` | 52 | `docs/opus/`, `readme/EXPERIMENTS.md`, `docs/work_reports/`, `docs/tasks/` |
| `registers/` (14 REG + `META_REG_consolidado_v6`) | 30 | `docs/tasks/TASK_*`, `readme/`, `docs/opus/`, los HTML de tracking |
| `README.md` | 16 | `docs/opus/` (el paper, el plan de cierre, dos textos), `docs/tasks/`, `readme/AWARENESS.md` |
| `process/` (los README de los freezes) | 8 | `docs/tasks/`, `docs/opus/textos_para_code/` |
| `CHANGELOG.md` | 7 | `docs/opus/decisiones_en_el_acto.md`, `docs/tasks/BANDEJA_code.md`, `fuente/`, `readme/` |
| `tests/` (6 archivos) | 7 | `docs/tasks/MECANISMO_texto34.md`, `fuente/afirmaciones.toml`, `docs/indice/` |
| `tracking/` (3 archivos) | 4 | `docs/tasks/REPORT_metrics_inventory_v1.md`, `readme/CONVENTIONS.md` |
| `iap_chatroom/` (4 archivos) | 4 | `docs/tasks/` |
| `services/` (3 archivos) | 3 | `docs/opus/WORKFLOW_TRUST_v1.md`, `docs/opus/COMPOSICION_de_perspectivas_10nov2026.md`, `docs/tasks/DECISIONES_opus.md` |
| `experiments/registro_intento6.py` | 1 | `readme/CONVENTIONS.md` |

**Dos de las 144 apuntan a C, no a B**, y son las que no se pueden resolver dejando entrar el
destino:

- `CHANGELOG.md:122` → `scripts/keepalive.sh`
- `registers/REG_iap_serie2_caso1_v1.md:66` → `logs/serie2_caso1_20261116T032324Z_console.log`

**Lo que esto dice, sin interpretarlo:** si B no entra, **los REG y las DEFS de A quedan citando
documentos que el lector no va a poder abrir**. Son 82 de las 144 (`registers/` + `docs/defs/`), y
son Clase R y definiciones: no se les reescribe el cuerpo.

---

## §7 — Fuera del árbol

1. **El estado de los vivos duplicado** entre `experiments/_state_S2-C0_*` y
   `process/serie2_caso0_*` (§4). No cae en ninguna de las cuatro listas como problema: cae en D
   como archivos, y como *duplicación* no es una lista.
2. **El choque de reglas** del HTML de tracking citado por el paper (§3).
3. **La versión del paper que va a A** no está decidida (tensión 5).

## §8 — Lo que no sé

- **Si los dos estados duplicados son idénticos.** No los comparé byte a byte.
- **Si los 37 `.md` sueltos de `docs/` van a B o a C.** Son notas, propuestas y DEFS viejas: por
  contenido parecen proceso (B), pero la TASK no los nombra y no lo decido leyendo el nombre.
- **Si `tools/` entero debería estar en A.** Quedó partido: lo que la suite nombra entró a A por esa
  regla, y el resto cayó en D. No sé si el criterio "lo que el paper o la suite usan" quiso decir eso
  o quiso decir `tools/` completo.
- **Si otra herramienta de escaneo vería algo que gitleaks no modela.** Corrí una, no dos.
