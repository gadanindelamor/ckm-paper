# REPORT_metrics_inventory_v1 — lo que el instrumento ya sabe medir y no usa

*16 nov 2026, 02:57 UTC / 15 nov 23:57 GMT−3, en `ca3ea7a`. Lo escribe Code, por
`docs/tasks/TASK_metrics_inventory_v1.md` (E6, con el OK de delamor).*

**Qué es y qué no.** Es un inventario con una propuesta. **No implementa, no muestra y no corrige
nada**: no se tocó `services/`, `iap_chatroom/`, `registers/`, el paper, las DEFS ni `fuente/`. No
corrió ningún vivo ni ningún driver de `experiments/`. **Cuáles no van lo decide delamor.**

## Cómo leer cada celda

Cada afirmación dice **cómo se supo**:

- **leído** — se leyó el código, el `.md` o el docstring;
- **medido** — se corrió un comando (`grep`, un conteo, un script chico fuera de `process/`), y el
  comando está dicho;
- **no revisado** — no se miró. **Es una respuesta válida**; lo que no vale es "coincide" sin mirar.

**Dos reglas que gobiernan el reporte entero:**

1. **La divergencia se nombra y no se arregla** — ni el docstring, ni la DEFS, ni el glosario, ni el
   paper.
2. **Ningún "no aparece" va sin decir desde dónde se miró.** Es la lección 2 de CONVENTIONS: *un grep
   que no encuentra no dice que no esté*. Y se cumplió: `grep -ci "c_S"` sobre la DEFS v21 da **0**, y
   `grep -cF "c(S)"` sobre el mismo archivo da **23**. Si me quedaba en el primero, el reporte decía
   que las DEFS no hablan de c(S).

**La forma** (tensión T1 del (0), resuelta y declarada): la TASK pide 13 columnas por métrica. En una
tabla markdown eso es ilegible. Va **una tabla maestra compacta** y **una ficha por métrica** debajo,
con las trece columnas completas. Ninguna columna se pierde; cambia dónde se lee.

---

## 1. La tabla maestra

**Leyenda.** *Instr.* = llamadas desde `services/` o `iap_chatroom/`, sin contar su propia definición
(medido: `grep -rn "\bNOMBRE(" --include=*.py services/ iap_chatroom/`). *E* = llamadas desde
`experiments/`. *T* = desde `tests/`. **Necesita** = la llama algo que decide o regula. **Propósito**
según el punto 7 de la TASK: **D**inámica (relaja o muestrea), **De**claración (fija la config),
**F**órmula (calcula con insumos, sin ser dueña de estado).

| # | métrica | dónde | Instr. | E | T | necesita o reporta | propósito | ¿sin pesar? | copias afuera | propuesta |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `copresence_matrix` | `services/analytics.py` | **0** | 1 | 0 | **reporta** | F | **sí** | `copresencia_pesada` (driver) | **va**, con peso |
| 2 | `cluster_nodes` | `services/analytics.py` | **0** | 0 | 0 | **reporta** | F | **sí** (hereda) | no | **va**, con peso |
| 3 | `perfect_oppositions` | `services/analytics.py` | **0** | 0 | 0 | **reporta** | F | **sí** (hereda) | no | **no sé** |
| 4 | `attractor_stats` | `services/analytics.py` | **0** | 0 | 0 | **reporta** | F | **mixto** | no | **va** |
| 5 | `optimal_density` | `services/analytics.py` | **0** | 0 | 0 | **reporta** | D+F | n/a | no | **no va** |
| 6 | `cluster_frontier_density` (coercividad) | `services/cluster_frontier_density.py` | **0** | 1 | 1 arch. | **reporta** | F | n/a | no | **va** |
| 7 | `n_eff` / `n_eff_simpson` | `landscape_engine` | 17 / 6 | 18 / 0 | 8 / 6 | **necesita** (COCO) | F | no | no | **va** (ya se usa) |
| 8 | `d_ckm` | `landscape_engine` | 3 | 3 | 12 | **necesita** (COCO, calibrate) | F | no | no | **va** (ya se usa) |
| 9 | `d_masa_cuencas` | `landscape_engine` | 2 | 0 | 5 | **reporta** | F | no | no | **va** (ya está en el panel) |
| 10 | `basin_counts` / `basin_masses` | `landscape_engine` | 3 / 6 | 1 / 6 | 2 / 13 | **necesita** (COCO) | D | no | no | **va** (ya se usa) |
| 11 | `count_attractors` | `landscape_engine` | 5 | 11 | 7 | **necesita** (calibrate) | D | **cuenta únicos** | no | **va**, con la marca |
| 12 | `mean_cS` | `landscape_engine` | 2 | 0 | 0 | **necesita** (COCO) | D | no | no | **va** (ya se usa) |
| 13 | `presente_vertical` | `landscape_engine` | 2 | 0 | 12 | **reporta** (`usado_para_regular: False`) | D | no | no | **va** (ya está en el panel) |
| 14 | `presente_vertical_por_autor` | `landscape_engine` | 2 | 0 | 7 | **reporta** (idem) | F | no | no | **va** (14 nov) |
| 15 | `d_vertical` | `landscape_engine` | 1 | 0 | 4 | **reporta** | F | no | no | **va** |
| 16 | `basin_distance` — d(σ) | `landscape_engine` | **0** | 0 | 6 | **reporta** | D | no | no | **va**, como par "d de N" |
| 17 | `beta_c_landscape` | `landscape_engine` | 3 | 3 | 0 | **necesita** (COCO) | F | no | no | **va** (ya se usa) |
| 18 | `epsilon_empate` | `landscape_engine` | 5 | 10 | 9 | **necesita** (regla de empate) | F | no | no | **va** (ya se usa) |
| 19 | `c_S` (panel) | `monitor_service` | calculada | 0 | varios | **reporta** | F | no | no | **va** — y hoy **no viaja** |
| 20 | `fabrication_index` (panel) | `monitor_service` | calculada | 0 | varios | **reporta** | F | no | `*_dev` | **va** — y hoy **no viaja** |
| 21 | `Delta_r_sum`, `Delta_r_torsion_sum`, `n_torsion`, `n_rejected_pairs` | `monitor_service` | calculadas | 0 | varios | **necesita** (Δ_r entra a W_eff) | D | no | no | **va** |
| 22 | `saturacion`, `condicion_W` | `monitor_service` | calculadas | 0 | varios | **reporta** (condición de la medición) | F | no | no | **va** |
| 23 | `check_orientability` | `experiments/ckm_topology_module.py` | **0** | 0 | 1 (xfail) | **reporta** | F | n/a | no | **no va** con ese nombre |
| 24 | SALAMANCA (`ncut`, partición espectral) | `experiments/driver_neel_salamanca.py` | **0** | propio | 0 | **reporta** | F | no | **está sólo afuera** | **no sé** |
| 25 | Néel (correlaciones vs β) | `experiments/driver_neel_salamanca.py` | **0** | propio | 0 | **reporta** | D | no | **está sólo afuera** | **no sé** |
| 26 | `copresencia_pesada` | `experiments/driver_neel_salamanca.py` | **0** | propio | 0 | **reporta** | F | **no — es la pesada** | **es la copia** | **va**, y al instrumento |
| 27 | `trace_ip` | **no existe en el instrumento** | — | 1 parcial | 0 | — | — | — | `fabrication_service_dev` | **va**, hay que escribirla |
| 28 | `full_meaning` | **no existe en código** | — | 0 | 0 | — | — | — | no | **no sé** (es de delamor) |
| 29 | T(W) / `frac_neg` | **no existe en el instrumento** | — | 1 | 0 | — | — | — | pipeline de `ckmdatasets` | **no sé** |

**Lo que la tabla dice de un vistazo, y es el hallazgo de fondo:**

- **`services/analytics.py` tiene cinco funciones y ningún llamador dentro del instrumento.** Medido:
  `grep -rn "\bNOMBRE(" --include=*.py services/ iap_chatroom/`. La única llamada viva en todo el repo
  (sin `process/`) es `copresence_matrix` desde un driver. **`perfect_oppositions`, `attractor_stats` y
  `optimal_density` no las llama nadie, en ninguna parte.**
- **`services/analytics.py` no tiene ni un test.** Medido:
  `grep -rln "from analytics\|import analytics" tests/` → vacío. Los dos tests que nombran "analytics"
  se refieren a `experiments/orbit_analytics.py`, que es **otro módulo**.
- **Diez métricas de `landscape_engine` sí se usan**, y seis de ellas deciden o regulan.
- **Tres métricas que el panel calcula no llegan a quien las pediría** (19, 20, 21): es `P38`, y abajo
  está medido exactamente por qué.

---

## 2. Las fichas, módulo por módulo

Cada ficha lleva las trece columnas de la TASK, rotuladas. **Las agrupo cuando la métrica es una con
variantes** (el caso de `n_eff` y su Simpson), y lo digo en la ficha.

### 2.1 `services/analytics.py` — cinco funciones, ningún llamador en el instrumento

El módulo completo, antes de las fichas: **198 líneas, 5 funciones públicas, 0 tests, 0 llamadas desde
`services/` o `iap_chatroom/` salvo las internas.** Su docstring dice *"Co-presence clustering,
attractor hierarchy, optimal density (P4)"* (leído). El punto 6 de la TASK trae la historia: *"se movió
ahí para hacer otra cosa y quedó"*.

#### 1 · `copresence_matrix(attractors, N)`

- **qué mide (leído en el código, no en el docstring):** la correlación de Pearson de **co-presencia**
  entre nodos, sobre los atractores **únicos**. Arma `attr_matrix` de `len(unique) × N` con un 1 donde
  el nodo está en ese atractor, y devuelve `np.corrcoef(attr_matrix.T)`. Los `NaN` de un nodo de
  varianza 0 (presente en todos) se reemplazan por `0.0`, y el docstring explica por qué.
- **dónde:** `services/analytics.py:22`.
- **tests:** **ninguno** (medido: `grep -rln "copresence_matrix" tests/` → vacío).
- **quién la usa hoy:** `cluster_nodes` y `perfect_oppositions`, dentro del propio módulo; y
  **`experiments/driver_neel_salamanca.py:349`**, una vez, como control contra `copresencia_pesada`.
  **Cero llamadas desde el instrumento.**
- **las tres fuentes:** DEFS v21, **2 menciones** (`grep -ci "copresence_matrix"`); paper vigente
  (v41.7 print), **0**; glosario de `docs/indice/`, **0**.
- **divergencia:** el nombre del parámetro es `attractors: dict[frozenset, int]` —el `int` es **cuántas
  veces** se alcanzó ese atractor— y **el cuerpo descarta ese int**: `unique = list(attractors.keys())`.
  La firma promete un peso que el cálculo no usa. El driver lo dice con esas palabras:
  *"`copresence_matrix` descarta el int que recibe (toda clave vale 1)"*.
- **¿cuenta sin pesar por masa?** **Sí, y es el caso exacto del punto 1 de delamor.** La versión pesada
  **existe** y está afuera: `copresencia_pesada` (ficha 26).
- **qué haría falta para mostrarla en seguimiento:** alguien que la llame con los atractores de la
  corrida. Hoy nadie se los pasa en el instrumento: Monitor tiene las masas de cuenca
  (`basin_masses`), no el `dict[frozenset, int]` que esta función pide. **Falta el adaptador**, y
  existe afuera: `atractores_para_clusters` en el mismo driver.
- **¿necesita o reporta?** **Reporta.** Nadie que decida la llama.
- **propósito:** **fórmula.** No relaja, no muestrea, no escribe estado.
- **¿copias afuera?** Sí: `copresencia_pesada`, que **reescribe** (no importa de `services/`) y declara
  reproducirla con pesos uniformes.
- **propuesta: va, pesada.** Es la entrada de los clusters y de la coercividad, y delamor ya decidió
  ponderar. La razón de peso: su propia firma promete el peso.

#### 2 · `cluster_nodes(attractors, nodes, n_clusters=4)`

- **qué mide (leído):** agrupa nodos por co-movimiento. `dist = 1 − corr`, se simetriza, se clipea a
  `[0, 2]`, `linkage(method="ward")` y `fcluster(..., criterion="maxclust")`. Devuelve
  `{"C1": [...], ...}` con **`n_clusters = 4` fijo por default**.
- **dónde:** `services/analytics.py:48`. **tests:** ninguno.
- **quién la usa hoy:** **nadie.** Medido: las únicas apariciones de `cluster_nodes` fuera de su `def`
  son **un docstring y una línea comentada** en `services/cluster_frontier_density.py` (`:39` y `:110`).
  La coercividad **documenta** que su partición viene de acá y **nada las conecta**.
- **las tres fuentes:** DEFS v21, 1; paper, 0; glosario, 0.
- **divergencia:** las dos nombradas arriba — hereda el descarte del peso, y su único "usuario" la cita
  en un comentario. Además `n_clusters=4` es un número elegido sin criterio declarado en el código
  (leído: no hay nota de por qué 4).
- **¿sin pesar?** Sí, hereda. **¿necesita o reporta?** Reporta. **propósito:** fórmula.
- **copias afuera:** no, pero el driver tiene su propio camino a los clusters.
- **qué haría falta:** lo mismo que la 1, más decidir `n_clusters` o medirlo.
- **propuesta: va, pesada y con `n_clusters` declarado.** Es lo que la coercividad necesita.

#### 3 · `perfect_oppositions(attractors, nodes, threshold=-0.90)`

- **qué mide (leído):** los pares de nodos con correlación de co-presencia **≤ −0.90**, ordenados.
- **dónde:** `services/analytics.py:76`. **tests:** ninguno. **quién la usa:** **nadie, en ninguna
  parte del repo sin `process/`** (medido).
- **las tres fuentes:** DEFS v21, 1; paper, 0; glosario, 0.
- **divergencia:** el umbral `−0.90` es un número **sin criterio declarado** y sin calibración; y el
  nombre dice "perfectas" para algo que es un umbral. Hereda el descarte del peso.
- **¿sin pesar?** Sí, hereda. **¿necesita o reporta?** Reporta. **propósito:** fórmula. **copias:** no.
- **qué haría falta:** lo de la 1, más decidir el umbral — o reportar la distribución en lugar de un
  corte.
- **propuesta: no sé.** Mide algo que CKM ya mira por otro lado (los pesos negativos de W, el ruteo por
  marcadores de oposición), y sobre atractores en vez de sobre W. **No tengo con qué decidir si agrega
  algo distinto**, y no es mío decidirlo. Si va, el umbral se declara.

#### 4 · `attractor_stats(attractors, N)`

- **qué mide (leído):** resumen de la distribución de atractores: `n_unique`, `n_runs`,
  `mean_size_unique`, `mean_size_weighted`, `mean_frac_N`, `std_size`, `min_size`, `max_size`,
  `n_saturated` (tamaño ≥ 85 % de N), `n_asymmetric`, y `node_presence` (en qué fracción de los
  atractores **únicos** aparece cada nodo).
- **dónde:** `services/analytics.py:99`. **tests:** ninguno. **quién la usa:** **nadie.**
- **las tres fuentes:** DEFS v21, 0; paper, 0; glosario, 0 (`grep -ci "attractor_stats"` en los tres).
- **divergencia:** el 0.85 de `n_saturated` es otro umbral sin criterio declarado. Y `node_presence`
  divide por `len(unique)`: **sin peso**, al lado de dos campos que sí lo llevan.
- **¿sin pesar?** **Mixto, y es el único caso así:** `mean_size_weighted` y `mean_frac_N` **sí pesan**
  por `cnt`; `mean_size_unique`, `std_size`, `min/max_size`, `n_saturated`, `n_asymmetric` y
  `node_presence` **no**. La misma función devuelve las dos cosas con nombres que lo dicen a medias.
- **¿necesita o reporta?** Reporta. **propósito:** fórmula. **copias:** no.
- **qué haría falta:** el adaptador de la 1, y leer los nombres como lo que son.
- **propuesta: va.** Es la ficha más barata de mostrar —son números ya calculados sobre lo que el
  muestreo produce— y **ya trae la versión pesada al lado**, que es lo que delamor pidió. Lo que falta
  es que `node_presence` también pese.

#### 5 · `optimal_density(graph, rho_steps=30, n_samples=300, seed=42)`

- **qué mide (leído):** barre la densidad ρ de nodos activos de 0.05 a 1.0, estima `c(S)` por
  muestreo (`n_samples` σ al azar por punto) y devuelve dónde está el máximo (`omega_rho`), si es
  interior (`< 0.95`) y si se confirma la predicción de P4.
- **dónde:** `services/analytics.py:135`. **tests:** ninguno. **quién la usa:** **nadie.**
- **las tres fuentes:** DEFS v21, 0; paper, 0; glosario, 0.
- **divergencia, y es la grande:** **el tipo de su único parámetro no existe en el instrumento.**
  `graph: CKMGraph` viene de `core`, y medido:
  `grep -rln "class CKMGraph" --include=*.py .` → **`process/initial_static_model/core.py`**, y
  `find . -name core.py` devuelve **sólo ese**. Es decir: la función **no se puede llamar** con lo que
  el instrumento de hoy tiene; pide un objeto de un modelo congelado. Su propio docstring ya avisa que
  P1 y P4 quedaron cerrados sobre un snapshot `W_pos` y que esto corre sobre `W_mixta`.
- **¿sin pesar?** No aplica: no cuenta atractores. **¿necesita o reporta?** Reporta.
  **propósito:** **dinámica + fórmula mezcladas** — muestrea σ y además calcula. Es uno de los casos
  donde el criterio del punto 7 **no cierra**, y eso es el dato.
- **copias afuera:** no, pero el frente vive en `process/model_properties_front_20261004/`, **con una
  serie de nombres nueva**.
- **propuesta: no va, y no por su valor.** No va **a la GUI de seguimiento**: mide una propiedad del
  modelo (P4), no el estado de una corrida, y no se puede llamar sin un objeto que sólo existe en
  `process/`. Lo que corresponde es el frente que ya tiene su lugar. **Mostrarla pediría reescribirla
  entera.**

### 2.2 `services/cluster_frontier_density.py` — la coercividad

#### 6 · `cluster_frontier_density(clusters, nodes, W)`

- **qué mide (leído):** la densidad media de peso `W` **dentro** de cada cluster (`intra`) y **entre**
  cada par (`inter`), y de ahí la **coercividad** de cada frontera:
  `inter > 0 → min(intra_a, intra_b) / inter`; `inter = 0 → inf`; **`inter < 0 → "oposicion"`**, que el
  docstring llama *"otro régimen"* y *"semánticamente opuesto a inf"*. Devuelve además `n_pairs` por
  entrada. Las claves de frontera son `"Ca|Cb"`, serializables a JSON.
- **dónde:** `services/cluster_frontier_density.py:28`, 117 líneas. Su docstring se declara *"función
  propuesta para analytics.py"* (leído): **nació como una propuesta y quedó como módulo propio**.
- **tests:** **sí**, `tests/test_neff_y_frontera.py` — seis casos, incluidos los tres regímenes
  (`inter > 0`, `= 0`, `< 0`) y el cluster de un solo nodo.
- **quién la usa hoy:** `experiments/driver_neel_salamanca.py:475`. **Cero desde el instrumento.**
- **las tres fuentes:** DEFS v21, **4 menciones** de "coercividad"; paper vigente, **0**; glosario,
  **1**, y ahí figura como **"vigente"**.
- **divergencia:** tres, y ninguna es un error de cálculo.
  1. **el glosario la da "vigente" y el instrumento no la llama.** Vigente y usada no son lo mismo, y
     el glosario no distingue;
  2. **su entrada no existe en el instrumento:** pide la partición de `cluster_nodes()`, que **nadie
     llama** (ficha 2). La cadena completa —atractores → co-presencia → clusters → coercividad— está
     cortada en el primer eslabón;
  3. **el cluster de un solo nodo da coercividad 0 y se lee como "porosa"**, cuando lo que pasa es que
     `intra` no está definida. **Está anotado en el docstring** (leído: *"Cluster de 1 nodo: intra = 0
     → coercividad 0, se lee como porosa (anotado)"*), así que es una **ausencia declarada**, no un
     hallazgo nuevo.
- **¿sin pesar?** No aplica: pesa `W`, no cuenta atractores. **¿necesita o reporta?** Reporta.
- **propósito:** **fórmula**. No relaja ni muestrea, y no es dueña de ningún estado.
- **copias afuera:** no. El driver la **importa** del instrumento, no la reescribe — es el único caso
  del inventario donde la copia no existe porque el driver importa.
- **qué haría falta para mostrarla:** los clusters. Es decir, las fichas 1 y 2 primero. Con eso, la
  coercividad por frontera es una tabla chica y un color por régimen (`inf`, número, `"oposicion"`).
- **propuesta: va.** Tiene tests, tres regímenes declarados y su borde conocido escrito. Es la métrica
  más lista de las que hoy no se usan, y lo único que le falta es su entrada.

### 2.3 `services/landscape_engine.py` — las que sí se usan

**Estas diez ya están en el instrumento**, y varias ya viajan al panel. La ficha es corta a propósito:
lo que la TASK pide saber de ellas —quién las llama y si deciden— está medido en la tabla maestra, y
la divergencia, cuando hay, es lo único que agrega texto.

| # | métrica | qué mide (leído) | quién decide con ella | divergencia |
|---|---|---|---|---|
| 7 | `n_eff(masas)` = `1/Σm²`; `n_eff_simpson(cuentas)`, el insesgado, con su **causa** cuando no se puede medir | diversidad efectiva de cuencas | **COCO** (`services/coco.py`) | ninguna encontrada. El panel lleva **los dos estimadores** y declara que ningún umbral usa Simpson |
| 8 | `d_ckm(A_actual, A0)` = `1 − ln A / ln A0`, `None` si `A0 ≤ 1` | la distancia al suelo | **COCO** y `calibrate` | **las dos instancias de D_ckm no están unificadas** — el paper lo declara en §8 (leído): *"their baselines differ by design"* |
| 9 | `d_masa_cuencas` | lo mismo en escala log sobre `N_eff` | nadie decide | ninguna |
| 10 | `basin_counts` / `basin_masses` | cuántas σ₀ caen en cada órbita, y su masa | **COCO** | ninguna |
| 11 | `count_attractors` | **cuántos atractores únicos** aparecen en `n_runs` | **`calibrate`** | **cuenta únicos sin pesar.** Es el punto 1 de delamor **del lado del engine**: la versión pesada por masa es `basin_masses` + `n_eff`, que existe y se usa en paralelo. Las dos conviven y miden cosas distintas con nombres que no lo dicen |
| 12 | `mean_cS` | el c(S) medio sobre muestras | **COCO** | ninguna |
| 13 | `presente_vertical(W_eff, sigmas)` | a qué órbita cae **cada texto del corpus**, hoy | **nadie**: `usado_para_regular: False`, y hay un test que lo sostiene (`test_observe_no_usa_el_presente_vertical`) | ninguna. Sus **cinco sesgos están declarados** en el docstring |
| 14 | `presente_vertical_por_autor` | lo mismo, partido por autor, más las órbitas compartidas por par | nadie (idem) | ninguna. Es del 14 nov (`TASK_w_author_v1`) |
| 15 | `d_vertical` | `1 − ln N_eff^v(COCO) / ln N_eff^v(W)` | nadie | ninguna |
| 17 | `beta_c_landscape` | la β crítica del paisaje | **COCO** | ninguna |
| 18 | `epsilon_empate(W)` = `2·N·u·maxᵢ Σⱼ|W_ij|` | la tolerancia de la regla de empate | **`ckm_trust_rule`, `ckm_landscape_config`** | ninguna. Es el caso más claro de *engine*: **decide un signo** |

#### 16 · `basin_distance(sigma, W, …)` — d(σ), la que tiene tests y ningún llamador

- **qué mide (leído):** el **mínimo número de flips** que cambian la **órbita** a la que relaja σ — la
  distancia de σ a la frontera de su cuenca. Compara **órbitas, no estados**: caer en la otra fase de
  la misma órbita de período 2 **no** cuenta. Exhaustivo hasta `k_exhaustivo=2`, y de ahí `n_muestras`
  subconjuntos al azar, así que **con muestreo el `d` es una cota superior**, y el campo `exacto` lo
  dice.
- **dónde:** `services/landscape_engine.py:772`. **tests:** `tests/test_basin_distance.py`, 6 casos.
- **quién la usa hoy:** **nadie** — cero llamadas en `services/`, `iap_chatroom/` y `experiments/`
  (medido). **Sólo sus tests.** Es el caso opuesto a `analytics.py`: tiene tests y no tiene uso.
- **las tres fuentes:** DEFS v21, **2 menciones** de `d(σ)` (`grep -cF "d(σ)"`); paper vigente, **0**
  (ni `d(σ)`, ni "distancia a la frontera", ni "basin distance" — tres patrones, dicho el comando);
  glosario, **0**. El respaldo está en `registers/REG_hipotesis_distancia_contextual_v2` §4 y §11.
- **divergencia:** **devuelve `d` sin N al lado.** `{"d": int|None, "exacto": bool, "evaluadas": int}`
  (leído): no hay `N` en el retorno. Un `d = 2` no se puede leer sin saber si el espacio tiene 7 nodos
  o 32.
- **qué le falta para leerse como un par, "1 de N"** (lo que la TASK pide, y **sin normalizar**, que es
  la decisión de delamor): que el retorno **declare el N de esa corrida** —`{"d": 2, "N": 32, …}`— y
  que el panel lo muestre como **"d = 2 de 32"**, dos números y no un cociente. El cociente perdería
  lo que importa: `d` es un conteo entero de flips, y `2/32` sugiere una escala continua que no hay.
  Agregarlo es una línea en el `return` y no cambia ningún número.
- **¿necesita o reporta?** **Reporta** — y hoy ni eso: nadie la llama.
- **propósito:** **dinámica.** Relaja, y además muestrea cuando `k > k_exhaustivo`. Con el criterio de
  delamor (*engine* es lo que tiene que estar sí o sí) **va a analytics aunque relaje**, que es el
  ejemplo que él mismo dio.
- **copias afuera:** no. **propuesta: va, como par "d de N".**

### 2.4 El panel de Monitor — lo que se calcula y no viaja (`P38`, medido)

El panel de `MonitorService.evaluate()` tiene **65 claves** (medido: recolectadas del literal del dict
con un script chico). `get_state()`, el panel que el canal expone y que los devices piden por MCP,
tiene **28** (medido: `sorted(get_state().keys())` sobre un monitor real en un `state_dir` temporal).

**La medición de `P38`, con el camino real** (un `CKMMonitor` en `tempfile.mkdtemp()`, ocho mensajes
por `on_message`, y `GATE_PROMPT_CONTINUO.format(...)` como lo arma
`autonomous_device._decidir`; sin red, sin vivo, fuera de `process/`). **Se vuelve a correr con un
comando**, así que el número no se cita: se mide — `python3 tools/measure/measure_gate_field_line.py`:

```
Field state:
D_ckm=0.0 | temp_signal=UNKNOWN | c_S=None | fi=None | Delta_r=None
```

**Esa es la línea tal como la lee el modelo.** Y el detalle, que es más fino que "tres llegan en
`None`":

| etiqueta del gate | ¿está en `get_state()`? | ¿está en el panel de Monitor? | qué pasa |
|---|---|---|---|
| `D_ckm` | **sí** | sí (`D_ckm`) | llega. Medido: `0.0` |
| `temp_signal` | **sí** | sí (vía `thermostat`) | llega. `UNKNOWN` sin COCO, por decisión declarada |
| `c_S` | **no** | **sí, con ese mismo nombre** (`c_S`, medido: `0.666667`) | **problema de transporte:** está calculada y no viaja |
| `fi` | **no** | **no existe ninguna clave `fi`** — el panel la llama **`fabrication_index`** (medido: `0.0`) | **problema de nombre:** ni reenviando el panel entero se llenaría |
| `Delta_r` | **no** | **no existe ninguna clave `Delta_r`** — hay `Delta_r_sum`, `Delta_r_torsion_sum`, `Delta_r_reset`, `Delta_r_compressions_norm` y `n_rejected_pairs` | **problema de nombre:** el gate pide un objeto que el panel no produce con ese nombre |

**Lo que esto corrige de la lectura del 15 nov** (Opus, `decisiones_en_el_acto.md`): no son *"tres
claves que no están en `get_state()`"* a secas. **Una** es transporte (`c_S` existe con su nombre y no
viaja) y **dos** son nombre (`fi` y `Delta_r` no existen con ese nombre **en ninguna parte**). Arreglar
el transporte llenaría una de las tres; las otras dos piden decidir **qué cantidad** se quiere ahí.

**El system prompt del driver de la serie 2** (leído,
`iap_chatroom/tests/test_caso_serie2_caso0.py:315-390`): es `BLOQUE_COMUN` + `CONSIGNA`. El bloque común
dice qué es el canal y qué puede hacer el device; la consigna da **sólo su propia perspectiva**.
**No explica los cinco valores**, y el comentario del código dice que es a propósito: *"Sin explicación
de los campos de CKM, que es lo que 0.4a aisló y lo que delamor pide para este caso"* (leído). Así que
**el device lee cinco etiquetas sin definición, tres de ellas en `None`.**

**No lo arreglo**: qué ve un device lo decide delamor, y él ya decidió el 15 nov que **la línea queda
para este vivo** y se revisa después.

#### Fichas 19 a 22, juntas

- **19 · `c_S`** — `_cS(sigma_relaxed, W)`, el c(S) del σ relajado sobre W. **Calculada en cada
  `evaluate`.** DEFS v21: `grep -cF "c(S)"` → **23** (y `grep -ci "c_S"` → **0**: el mismo concepto con
  otra grafía, que es la trampa de la lección 2). Paper: 8. Glosario: 1. **Divergencia:** la calcula el
  instrumento y no la ve nadie fuera del panel interno. **Propuesta: va**, y es la más barata: existe,
  tiene nombre en las DEFS y sólo le falta viajar.
- **20 · `fabrication_index`** — `_fabrication_index(sigma_prompt, sigma_relaxed)`. DEFS: 4 menciones
  de "fabrication"; paper: 2; glosario: 1. **Divergencia:** el nombre corto `fi` que el gate pide **no
  existe**; y hay una **copia afuera** (`experiments/fabrication_service_dev.py`) que la usa en una
  trayectoria. **Propuesta: va**, con **un solo nombre**.
- **21 · `Delta_r_sum`, `Delta_r_torsion_sum`, `n_torsion`, `pares_torsion`, `n_rejected_pairs`** — los
  Δ_r. **Necesita**: `Δ_r_pares` entra a `W_eff`, así que el instrumento no funciona sin ellos.
  `Δ_r_torsion` **no** entra a `W_eff` y lo escribe sólo Monitor (leído en el glosario y en el código).
  **Propuesta: va**, y en seguimiento conviene mostrarlos **separados**, porque son tres objetos con el
  mismo prefijo (está en el glosario como "tres objetos, dos dueños").
- **22 · `saturacion`, `condicion_W`** — no son medidas del campo: son **condiciones de la medición**
  (un nodo aislado duplica cada atractor acoplado; la saturación es cuando ninguna órbita se alcanza
  dos veces y el plug-in devuelve `n_runs`, que *parece* una medición). **Propuesta: va**, y van **al
  lado** de N_eff, no en una sección aparte: su razón de existir es que N_eff no se lea solo.

### 2.5 Lo que está sólo afuera del instrumento

#### 23 · `check_orientability(edges, triangles)` — mide otra cosa que su nombre

- **qué mide (leído):** orientabilidad **simplicial** de un complejo 2D, por el grafo dual de
  triángulos: un ciclo de peso negativo impar lo vuelve no-orientable.
- **dónde:** `experiments/ckm_topology_module.py:165`, 470 líneas el módulo. **tests:**
  `tests/test_orientability_no_mide_balance.py`, **y es un xfail conceptual**.
- **las tres fuentes:** DEFS v21, **0**; paper, **0**; glosario, **0**.
- **divergencia — la nombra su propio test, y son tres razones medidas** (leídas del test):
  1. `build_complex` arma las aristas con `W[i,j] > theta`, así que **la arista no lleva signo**;
  2. el BFS **saltea toda arista con `len(tris) != 2`**, y en un complejo de cliques eso deja el grafo
     dual casi vacío: responde "orientable" **por falta de aristas duales**, no por ausencia de torsión;
  3. **`check_orientability` no recibe `W`**: el signo nunca llega a la función.
  El caso real está en el test: un triángulo `(−,−,−)` está frustrado por construcción y la función lo
  informa **orientable**.
- **propuesta: no va con ese nombre.** Mide orientabilidad simplicial —que depende del **orden de los
  índices**— y no el **balance de Harary**, que depende del **signo de los pesos**. La TASK dice que
  medir otra cosa que su nombre es una razón suficiente. Lo que CKM querría mirar ahí (la frustración
  por signo) **es otra métrica**, y el xfail ya reproduce el campo mínimo que haría falta para medirla.

#### 24 y 25 · SALAMANCA y Néel

- **qué miden (leído):** **SALAMANCA** parte W en dos por el **vector de Fiedler** (`particion_espectral`)
  y evalúa el corte con **`ncut`** contra `n_nulos` nulos. **Néel** barre β y mide las **correlaciones**
  intra y entre grupos (`correlaciones`), buscando el régimen donde la separación aparece.
- **dónde:** los dos **sólo** en `experiments/driver_neel_salamanca.py` (`salamanca` en `:113`, `neel`
  en `:144`). **No hay nada de esto en `services/`** (medido: `grep -rn` de `ncut|particion_espectral|
  def neel` en `services/` → vacío).
- **tests:** **ninguno.**
- **las tres fuentes:** DEFS v21, **20 menciones** de SALAMANCA y **14** de Néel; paper vigente, **0** y
  **1**; glosario, **0** y **0**.
- **divergencia, y es de las más grandes del inventario:** **las DEFS hablan 34 veces de dos métricas
  que viven enteras en un driver, sin tests y sin una línea en el instrumento.** El glosario no las
  trae. Es lo inverso de la coercividad: ahí el glosario decía "vigente" sin uso; acá las DEFS
  desarrollan algo que el instrumento no tiene.
- **propuesta: no sé, y la razón es que no es una decisión mía.** Para mostrarlas en seguimiento hay que
  **entrarlas al instrumento** —son dos funciones y un nulo—, y eso es implementar, no inventariar.
  Lo que sí digo: **son las dos únicas del inventario que las DEFS desarrollan y el código no tiene en
  `services/`**, así que la pregunta "¿van?" es más pesada que en las otras.

#### 26 · `copresencia_pesada` — la copia que ya resuelve el punto 1

- **qué mide (leído):** lo mismo que `copresence_matrix`, **pesando cada clave por su `int`**. Su
  docstring dice: *"Con pesos uniformes tiene que dar exactamente `analytics.copresence_matrix`
  (verificado en F2)"*.
- **dónde:** `experiments/driver_neel_salamanca.py:315`. **tests:** ninguno; su verificación es el paso
  F2 del propio driver, que **imprime** `max|dif|` contra `analytics`.
- **divergencia:** **reescribe** en vez de importar. El driver importa `copresence_matrix` **para
  compararse con ella**, no para usarla — y es correcto que lo haga así para el control. Lo que falta es
  el paso siguiente: que la pesada **viva en el instrumento** y el driver la importe, como hace con la
  coercividad.
- **propuesta: va, y al instrumento.** Es el punto 1 de delamor ya escrito por alguien; lo que falta es
  moverlo adentro, con su test. **Nombrar y no borrar**, como pide el punto 8.

#### 27 · `trace_ip` — no existe, y lo más cercano está en una copia `_dev`

- **buscado bajo nueve nombres** (medido, y éste es el comando):
  `grep -rniE "trace_ip|inflex|inflection|punto de quiebre|quiebre|breakpoint|cambio de regimen|regime change|viraje"` sobre `services/`, `iap_chatroom/`, `tools/`, `tests/` y `experiments/`.
  **Tres hits, y ninguno en el instrumento:**
  1. `experiments/fabrication_service_dev.py:204` — `inflections`, dentro de `stop_signal(window=5)`;
  2. `iap_chatroom/tests/test_armstrong_n_runs_sweep.py:12` — "punto de quiebre", en un comentario;
  3. nada en `services/` ni en `iap_chatroom/` fuera de ese comentario.
- **qué es ese `inflections`** (leído): sobre una ventana de 5 evaluaciones, los puntos donde
  **cambia el cuadrante** entre dos evaluaciones consecutivas: `{"t": …, "from": quad_i, "to": quad_i+1}`.
  Es **un momento en la traza donde algo cambia de régimen**, que es exactamente la forma de `trace_ip`.
- **la definición que hay que respetar** (leída): `registers/REG_trace_ip_sesion_05oct_v1.md` cita el
  paper v10–v26 — *"a moment t_i where accumulated interactions show distributional pattern changes.
  The action is observable in the trace. Whether a device recognized that moment and acted from that
  recognition is not verifiable by the instrument."* El paper v41.7 lo mantiene en §8 (2 menciones) y
  lo declara **un concepto formal identificado, con su límite de verificabilidad**.
- **divergencia:** el candidato vive en una **copia `_dev`** de un servicio que **no existe en
  `services/`** (medido: `ls services/fabrication*` → no existe), y **lee una clave que el panel de hoy
  no produce**: `panel["quadrant"]`, y `grep -rn '"quadrant"'` sobre `services/` e `iap_chatroom/` →
  **vacío**. Así que ni corriendo funcionaría contra el instrumento actual.
- **propuesta: va, y hay que escribirla.** delamor ya decidió que `trace_ip` se identifica y se muestra.
  Lo que este inventario aporta es **de dónde partir y qué no sirve**: la forma del `inflections` del
  `_dev` sirve como idea (un cambio de régimen entre dos evaluaciones de la traza), y **la cantidad
  sobre la que se mide hay que elegirla**, porque el `quadrant` del que partía no existe. Candidatas que
  sí existen hoy y están en la traza: `D_ckm`, `N_eff`, `zone` de COCO, `temp_signal`. **No la diseño:**
  la TASK dice que no, y elegir la cantidad es elegir qué se afirma.

#### 28 · `full_meaning` — sólo en los registros

- **buscado** (medido): `grep -rni "full_meaning\|full meaning\|significado pleno"` sobre todo el repo
  sin `process/`. **Cero en código.** Los hits son:
  `registers/META_REG_consolidado_v2.md` (R17 operacionalizado; **R28**, *"c(S) + full_meaning como
  medida combinada (candidata)"*, marcada `? abierto`; y una fila con "315"), `CHANGELOG.md` ("Full
  meaning (R17) operationalized"), y **1 mención en la DEFS v21**. Paper vigente: **0**. Glosario: **0**.
- **la definición que hay** (leída, META_REG): *"Criterio full_meaning: `R(t) > k AND A(0) > θ_A AND
  T > τ`"*, y R28 dice que *"full_meaning (R17) mide completitud direccional (plano Δ)"*.
- **divergencia:** **está operacionalizado en un registro y no existe en el código.** Y el CHANGELOG
  afirma que se operacionalizó, lo que para alguien que lea el CHANGELOG dice que está.
- **propuesta: no sé, y es de delamor.** Él dijo el 15 nov que *"es importante, y podría ser lo de
  composición de perspectivas, en otro orden, aparte de lo que ya sea para COHESIÓN"*. **No lo diseño**
  (la TASK lo prohíbe). Lo único que agrego es el dato: tiene **criterio escrito con tres umbrales**
  (`k`, `θ_A`, `τ`) **sin valores**, y una medida combinada candidata (R28) marcada abierta.

#### 29 · T(W) / `frac_neg`

- **buscado** (medido): `grep -rn "frac_neg\|frac_negativos\|observed_frac_negative"` sobre el repo sin
  `process/`. **Cero en `services/` y en `iap_chatroom/`.** Los hits: el pipeline de `ckmdatasets`
  (`docs/opus/ckmdatasets/fourforums_pipeline_v8k.py` y `v8l.py`, `observed_frac_negative_undirected`),
  `experiments/driver_cp1b_escala_delta_r.py` (`frac_negativos`), y la nota del mecanismo del 14 nov.
- **las tres fuentes:** DEFS v21, **2**; paper, **0**; glosario, **3** — y el glosario ya lo tiene como
  **ausencia declarada**, con su nota (`P35`, 14 nov): la fila declara que no existe como identificador
  y la medición lo confirma.
- **divergencia:** ninguna nueva. **Es el caso donde la declaración y la medición dicen lo mismo**, y
  el glosario ya lo dice.
- **propuesta: no sé.** Lo que mide —la fracción de pesos negativos de W— es barato y ya está en el
  pipeline de los datasets. Si va a seguimiento es una línea; si no va, el glosario ya lo explica. **No
  tengo con qué decidir si CKM lo quiere en vivo**, y es una decisión sobre qué se afirma del campo.

---

## 3. La propuesta, junta

**Es una propuesta. La decisión de cuáles no van es de delamor** (punto 5 de la TASK).

**La cuenta, sobre las 29 filas de la tabla maestra: 22 van, 2 no van, 5 no sé.**

**Van (22)** — y se dividen en tres clases que conviene no mezclar:

- **ya se usan y sólo hay que mostrarlas (13):** `n_eff` y su Simpson, `d_ckm`, `d_masa_cuencas`,
  `basin_counts`/`basin_masses`, `count_attractors`, `mean_cS`, `presente_vertical`,
  `presente_vertical_por_autor`, `d_vertical`, `beta_c_landscape`, `epsilon_empate`, los Δ_r, y
  `saturacion`/`condicion_W` al lado de N_eff;
- **existen y no se usan: hay que conectarlas (8):** `copresence_matrix` (pesada), `cluster_nodes`,
  `attractor_stats`, `cluster_frontier_density`, `basin_distance` (como par "d de N"),
  `copresencia_pesada` (traerla adentro), y `c_S` y `fabrication_index`, a las que **les falta viajar,
  no calcularse**;
- **va y no existe (1):** `trace_ip`.

**No van (2), con su razón:**

- **`optimal_density`** — no va **a seguimiento**: mide una propiedad del modelo (P4), no el estado de
  una corrida, y **no se puede llamar** sin un `CKMGraph` que sólo existe en `process/`. Su lugar es el
  frente de las propiedades del modelo, que ya lo tiene.
- **`check_orientability`** — no va **con ese nombre**: mide orientabilidad simplicial, no el balance de
  Harary, y su propio xfail lo demuestra con un triángulo frustrado que la función informa orientable.

**No sé (5), y en cada caso digo por qué no es mío:**

- **`perfect_oppositions`** — no tengo con qué decidir si agrega algo sobre lo que W ya dice por sus
  pesos negativos. Si va, el umbral `−0.90` se declara.
- **SALAMANCA** y **Néel** — las DEFS las desarrollan 34 veces y el instrumento no las tiene. Entrarlas
  es implementar.
- **`full_meaning`** — delamor lo dejó abierto el 15 nov, y la TASK dice explícitamente que no lo
  diseñe.
- **T(W) / `frac_neg`** — es una decisión sobre qué se afirma del campo.

**La que va y no existe: `trace_ip`.** delamor ya decidió que se identifica y se muestra; lo que falta
es **elegir la cantidad** sobre la que se mide el cambio de régimen, y eso es elegir qué se afirma.

**Las dos clases de "va" no cuestan lo mismo, y conviene decirlo:** las 13 que ya se usan son trabajo de
**mostrar**; las 8 que no se usan son trabajo de **conectar**, y seis de ellas comparten **un solo
eslabón que falta** — el adaptador de atractores que `experiments/driver_neel_salamanca.py` ya tiene
escrito (`atractores_para_clusters`). Con ese eslabón adentro, la cadena co-presencia → clusters →
coercividad se enciende entera.

---

## 4. Las tres pruebas de criterio (puntos 7, 8 y 9)

### 4.1 El criterio de propósito: dónde no cierra

La columna "dinámica / declaración / fórmula" se pudo poner en las 26 métricas que existen. **Donde no
cierra, y eso es el dato:**

1. **`optimal_density` es dinámica *y* fórmula.** Muestrea σ al azar (`n_samples` por punto de ρ) y
   además calcula un máximo sobre la grilla. Si el criterio ordenara una mudanza, esta función se
   partiría en dos.
2. **`count_attractors` y `basin_masses` son la misma dinámica con dos salidas**, y una cuenta sin
   pesar y la otra pesa (fichas 11 y 10). El propósito no las separa: las separa **qué devuelven**.
3. **`basin_distance` relaja y es analytics**, y eso **no es una falla del criterio**: es el ejemplo que
   dio delamor para mostrar que *engine* no es "lo que relaja" sino "lo que tiene que estar sí o sí".
   La columna de propósito y la de necesita/reporta **no son la misma pregunta**, y esta métrica es la
   prueba.
4. **`saturacion` y `condicion_W` no son métricas:** son **condiciones de la medición**. En el criterio
   de propósito no entran como fórmula ni como declaración, aunque se calculen como fórmula. Es la
   cuarta grieta, y la más chica.

**Lo que la prueba muestra:** el criterio **ordena 22 de 26 sin discusión** y las cuatro que no son
**exactamente** las que mezclan dos cosas en una función. Como orientación funciona; como regla de
mudanza, cuatro funciones se partirían. *(Esto es la prueba que pidió el punto 7. No es un plan de
mudanza: no se movió ni se renombró nada.)*

### 4.2 Un solo corazón: las copias fuera del instrumento

| copia | dónde | ¿importa o reescribe? | qué dice de sí misma |
|---|---|---|---|
| `copresencia_pesada` | `experiments/driver_neel_salamanca.py:315` | **reescribe** | *"Con pesos uniformes tiene que dar exactamente `analytics.copresence_matrix`"*. Importa la del instrumento **para compararse con ella** |
| `atractores_para_clusters` | mismo driver, `:299` | **reescribe** el adaptador que el instrumento no tiene | es el eslabón que falta entre `basin_*` y `copresence_matrix` |
| `fabrication_service_dev.py` | `experiments/` | **4 bloques marcados `[SNIPPET — código directo]`** | *"No es una copia: es la mitad de un cruce"* — y el servicio **no existe en `services/`** |
| `monitor_service_dev.py` | `experiments/` | reescribe | *"No es una copia de `services/monitor_service.py`: es el linaje anterior"* |
| `corpus_service_dev.py`, `node_extractor_dev.py` | `experiments/` | reescriben | sus docstrings no declaran la relación con el de `services/` |
| `cluster_frontier_density` en el driver | `:468` | **importa** del instrumento | es el **único** caso donde no hay copia |

**Lo que esto dice:** de las seis relaciones, **una sola importa del instrumento**. Las otras cinco
reescriben, y **tres de ellas declaran en su docstring que no son copias** sino linajes anteriores o
mitades de un cruce — es decir, **la traza ya está escrita**; lo que no hay es un lugar donde se lea
junta. **Nombradas, no borradas ni unificadas**, como pide el punto 8.

### 4.3 Engine y analytics como dos segmentos (punto 9)

**El reporte no lo resuelve, y la TASK dice que no hace falta.** Lo que el inventario aporta: la columna
necesita/reporta separa **limpio** —de las 26 métricas que existen, **8 necesitan** y **18 reportan**, y
ninguna quedó sin clasificar—, y esa separación vale igual si mañana son dos módulos o dos segmentos de
uno.

El dato que empuja: de las 18 que reportan, **cinco no tienen ningún llamador de producción**
—`cluster_nodes`, `perfect_oppositions`, `attractor_stats` y `optimal_density` no las llama **nadie, en
ninguna parte**, y `basin_distance` sólo la llaman **sus tests**—. Así que un segmento de analytics
arrancaría con cinco funciones que hoy nadie usa, y dos más (`copresence_matrix` y
`cluster_frontier_density`) cuyo único llamador vivo es **un driver**.

---

## 5. Lo que no revisé, y lo que no sé

**No revisado, dicho como tal:**

- **`registers/REG_hipotesis_distancia_contextual_v1` a `v4` y los META_REG, enteros.** Los usé como
  punteros (la definición de d(σ) sale de `v2` §4 y §11; `full_meaning` de `META_REG_consolidado_v2`),
  **no los leí completos**. El `META_REG_consolidado_v2.md` tiene más de 10.000 líneas.
- **`docs/CRITERIOS_diversidad_formulacion_v1.md`, D.1–D.5** (los criterios de W sola): **no revisado.**
  La TASK los nombra en el punto de partida y no llegué. Es lo primero que falta.
- **`behavior_graph.py`, `gatekeeper_c1.py`, `firma_ckm.py`, `w_version.py`:** no busqué métricas ahí.
  Es el hueco más probable del inventario.
- **El paper entero:** usé el `_print_` de la v41.7 con `grep` por métrica, no una lectura seguida.

**Lo que no sé:**

- **Si la lista está completa.** La TASK dice que la del punto de partida *"es de Opus y puede tener
  huecos"*. Agregué 12 métricas que no estaban (las de `landscape_engine` que sí se usan, las del panel
  y `copresencia_pesada`), y **no puedo afirmar que no falte ninguna**: no existe una lista generada de
  "todo lo que el repo calcula". **Hacerla es un comando**, y sería la forma de cerrar este hueco.
- **Si alguna de las 7 sin llamador se usó alguna vez.** Medí el presente, no la historia. `git log`
  lo diría.
- **Si los vivos anteriores vieron `None` en las tres claves del gate.** Medí qué arma el código **hoy**.
  Lo que pasó en octubre está en los logs de cada vivo, y no los leí.
- **Qué cantidad es la correcta para `trace_ip`.** Nombré cuatro candidatas que existen en la traza.
  Elegir es decidir qué se afirma.

---

## 6. Los criterios de diversidad, revisados — 16 nov 2026, 03:12 UTC / 00:12 GMT−3

*A pedido de delamor: "CRITERIOS DE DIVERSIDAD revisalo por favor". El §5 de este reporte lo dejó como
**no revisado** y dijo que era lo primero que faltaba; esta sección es esa revisión. **El §5 queda como
está**: la traza fechada no se reescribe, y el puntero nuevo es éste.*

El documento es **`docs/CRITERIOS_diversidad_formulacion_v1.md`**, 501 líneas, del **9 sep 2026**
(`ls -la`). Se declara *"autocontenido… todo lo necesario para escribir las rutinas desde cero está
acá"*. Tiene tres partes: formulación conceptual (§1–§4), especificación técnica (primitiva A,
enumeración B, criterios de sonda C.1–C.5, criterios de W sola D.1–D.5) y lo que queda abierto.

### 6.1 Lo que el instrumento sí tomó del documento

| del documento | en el código | estado |
|---|---|---|
| **A** — detección de órbita, comparando **órbitas y no estados** | `landscape_engine.relax_orbit` | **implementado y usado** |
| **B** — enumeración exhaustiva como verdad de terreno | los drivers de 2^20 estados del paper (§6.9) | **implementado**, fuera del instrumento, con sus resultados registrados |
| **C.1** — distribución de masas de cuenca | `basin_masses` | **implementado y usado por COCO** |
| **C.2** — `N_eff = 1/Σm²` como **reemplazo directo del conteo** | `n_eff`, y `deprecated_count_attractors` al lado como traza | **implementado, usado para regular**, y la deprecación del conteo es literalmente lo que C.2 recomienda |

**Esto es lo más importante de la revisión y conviene decirlo primero:** la decisión de fondo del
documento —**medir masas y no contar**— **está tomada en el instrumento**, y la función que contaba
quedó marcada `deprecated_`. El documento no quedó sin efecto.

### 6.2 Lo que el documento especifica **con peso** y el código implementa **sin peso**

Acá está el hallazgo de esta sección, y **cambia de dónde viene la decisión de delamor del 15 nov.**

- **C.4 — "Presencia de nodo, ponderada por masa".** El documento lo dice en su título y lo subraya:
  *"**Ponderar por masa es necesario.** Promediar sobre órbitas *únicas* sin ponderar hereda el sesgo
  de conteo: verificado, deriva **0.19** contra **0.03** de la versión ponderada, al aumentar el
  presupuesto ×100."*
  **El código:** `analytics.attractor_stats` devuelve `node_presence`, y lo calcula
  `presence /= max(len(unique), 1)` — **sobre órbitas únicas, sin ponderar** (ficha 4). Es C.4, hecho
  justo como C.4 dice que no se haga, **con el número de la deriva ya medido en el documento**.
- **C.5 — "Estructura de co-presencia"**, y la primera línea dice: *"Sobre la matriz `A` de órbitas ×
  nodos…, **ponderando las filas por masa**"*. Las tres cosas que C.5 enumera son **exactamente** las
  tres funciones del código: la matriz de correlación de co-presencia, los clusters por co-movimiento
  aglomerativo sobre `1 − corr`, y las oposiciones por debajo de un umbral.
  **El código:** `copresence_matrix` **descarta el peso** (`unique = list(attractors.keys())`), y
  `cluster_nodes` y `perfect_oppositions` lo heredan (fichas 1, 2 y 3).

**Lo que esto significa, y es una corrección de lo que entendí al escribir las fichas:** la
ponderación por masa que delamor decidió el 15 nov (*"sin pesar la masa, hay que ponderar; esto hay
que hacerlo"*) **no es un pedido nuevo: es lo que este documento especifica desde el 9 de septiembre,
con su medición al lado.** El código implementó la estructura de C.5 y **dejó afuera la línea que dice
"ponderando las filas por masa"**.

**Y dos correcciones más, a fichas de este mismo reporte, escritas hace una hora:**

1. **El umbral `−0.90` de `perfect_oppositions` no es "un número sin criterio declarado"**, como dije
   en la ficha 3. **Es el ejemplo del documento**: C.5 dice *"pares con correlación por debajo de un
   umbral (p.ej. −0.90)"*. Tiene origen declarado. Lo que sigue en pie —y ahora con más precisión— es
   que **un ejemplo de una especificación no es un umbral calibrado**, y el código lo tomó como default.
2. **El reemplazo de `NaN` por 0 está a medias, y el documento dice la otra mitad.** C.5 cierra con:
   *"Reemplazar por 0 —sin información de co-presencia diferencial, no correlación artificial— **y
   registrar cuáles fueron**"*. El código hace el reemplazo (`np.nan_to_num`) **y no registra cuáles**.
   La frase del docstring de `copresence_matrix` es casi la del documento, sin la última parte.

### 6.3 Lo que el documento especifica y el instrumento **no tiene**

| criterio | qué pide | medido en el código |
|---|---|---|
| **C.3** — masa agregada top-k, `T_k = Σ_{i≤k} m_i` | concentración, **agregando y no el máximo individual**, porque el máximo muestreado tiene **sesgo hacia arriba** (26,5 % de error contra 16,0 % del top-10) | **no existe.** `grep -rniE "top_k_mass|masa_top|masa_agregada"` sobre `services/` e `iap_chatroom/` → nada de eso |
| **D.1** — índice de frustración, `frustrados / triángulos_completos` sobre `sign(W)` | el balance de Harary: índice 0 ⟺ grafo balanceado | **no está en `services/`.** Existe como **helper dentro de un test** (`tests/test_orientability_no_mide_balance.py:68`, `_indice_frustracion`) y, según ese test, con la convención de `experiments/orbit_analytics.py` |
| **D.2** — `frac_neg` | cuánto del peso total está en oposición | **no existe en el instrumento** (ficha 29) |
| **D.3** — espectro de W, `λ_min`, `λ_max`, la brecha | cuánto compite la tensión con la cohesión | **no existe.** `grep -rniE "eigvalsh|eigvals|linalg.eig|lambda_min"` sobre `services/` e `iap_chatroom/` → **vacío** |
| **D.4** — CV de las frecuencias marginales, `f_i = Σ_j \|W_ij\|` | estructura bimodal: núcleo acoplado y periferia | **el insumo existe, la métrica no.** `landscape_engine.node_probs` calcula `fi = \|W_eff\|.sum(axis=1)` (`:250`) — **la misma `f_i`** — y la usa como **probabilidades de muestreo**, no como heterogeneidad. Falta el `CV = desvío/media` |
| **D.5** — diagnósticos de exactitud: `valores_distintos`, `diádico`, `frac_empates`, `frágil` | *"diagnóstico obligatorio antes de reportar cualquier número"* | **no existen con esos nombres.** `grep -rniE "fragil\|diadico\|frac_empates"` sobre `services/`, `iap_chatroom/` y `tests/` → **vacío** |

**Un dato sobre C.3 que corresponde decir, para no afirmar de más:** el único máximo de masa que el
instrumento reporta es `masa_maxima`, y las tres veces que aparece (`coco.py:905`,
`landscape_engine.py:652` y `:735`) es sobre el **presente vertical** — masas sobre **los textos del
corpus**, donde no hay muestreo de σ₀ y la "muestra" es el corpus entero. Medido: `basin_masses` se
consume **siempre** como `n_eff(basin_masses(...))`, y **nadie toma su máximo**. Así que el sesgo que
C.3 advierte **no está en el instrumento hoy**: el proyecto eligió `N_eff` en todas partes, que es la
recomendación de C.2.

### 6.4 El §4, la condición de exactitud — lo que el documento no sabe todavía

Es la parte más fuerte del documento y la que más envejeció, **y envejeció bien**.

**Lo que dice (leído):** `sign(h)` es discontinua en `h = 0`, la suma en punto flotante no es
asociativa, y con pesos no representables en binario **el 46 % de los pasos** de relajación devuelve un
sucesor distinto según cómo se escriba el producto. **Regla: los empates son exactos si y solo si los
pesos lo son.** Y la consecuencia operativa: si W se construye dividiendo conteos enteros por su máximo,
`max` potencia de dos → exacto; `max` no potencia de dos → hasta 46 % de los pasos dependen del orden de
suma. Tres mitigaciones: (1) no normalizar, (2) normalizar por la potencia de dos siguiente, (3) suma
compensada.

**Lo que el instrumento hace, medido:** `services/corpus_service.py:753-757` —
`raw = pos_counts - neg_counts`, `max_abs = np.abs(raw).max()`, `W = raw / max_abs`. Es decir:
**divide conteos enteros por un entero que no tiene por qué ser potencia de dos.** Es exactamente el
caso que §4 señala, y **ninguna de las tres mitigaciones del documento está aplicada.**

**Y sin embargo el problema está resuelto, por una cuarta mitigación que el documento no lista:**
`landscape_engine.epsilon_empate(W) = 2·N·u·maxᵢ Σⱼ|W_ij|`, una **tolerancia declarada** para la regla
de empate (`P19`, decidida por delamor el 30 oct, con su forma del 5 nov). Lo leído en su docstring:
el rango medido sin ε era **5,1 % a 21,5 %** de los 2^N estados con un sucesor distinto del exacto, W
por W, sobre las 16 W de la serie 2; y el control por enumeración de los 2^N estados muestra que **con
ε el paso del código coincide con el paso exacto en todos los estados**.

**Tres cosas para no confundirlas:**

1. **No es una contradicción, es una fecha.** El documento es del 9 sep; ε es del 30 oct al 6 nov. El
   documento **no puede** listar una mitigación que no existía.
2. **La cuarta mitigación es mejor que las tres listadas en un punto concreto:** no cambia la escala de
   W. La (1) la cambia entera —*"cambia la escala de toda cantidad métrica (μ_W, β_c, umbrales
   absolutos sobre c(S))"*, lo dice el documento— y la (2) la cambia un poco. ε no cambia **ningún**
   número de W: cambia cómo se compara con cero.
3. **El 46 % y el 5,1–21,5 % no son el mismo número y no se contradicen.** El 46 % del documento es
   **fracción de pasos** de relajación; el 5,1–21,5 % es **fracción de estados** del espacio cuyo
   sucesor difiere, medido W por W sobre las 16 W reales de la serie. Son dos poblaciones distintas y
   dos campos distintos. **No las unifico: las nombro.** Unificarlas pide una medición que no hice.

### 6.5 Lo que el documento ya dejaba abierto, y sigue abierto

Su Parte III nombra cuatro cosas. Lo que esta revisión agrega sobre cada una:

1. **Qué debería contar un índice de degradación** — *"decisión del modelo, no del teorema"*. **Se
   decidió:** `D_ckm` sobre `N_eff` por masas de cuenca, y es lo que COCO usa. **Cerrado desde el
   documento.**
2. **Si los criterios de W sola y los de sonda miden lo mismo** — *"falta medición cruzada
   sistemática"*. **Sigue faltando, y hoy no se puede hacer:** cuatro de los cinco criterios de W sola
   no existen en el instrumento (§6.3).
3. **Profundidad de cuenca** — la longitud de cola salió plana; el candidato es barreras de energía.
   **Sigue abierto.** Lo más cercano que hoy existe es `basin_distance` (d(σ), ficha 16), que mide
   **distancia a la frontera** y no profundidad, y que **nadie llama**.
4. **Frontera entre clusters** — *"una coercividad definida como `min(cohesión_a, cohesión_b) /
   cohesión_cruzada`… requiere clusters, que vienen de C.5, que depende de la sonda. **Si se la quiere
   de W sola, hay que derivar la partición de W directamente —corte espectral—** y no de los
   atractores."*
   **Esto es exactamente `services/cluster_frontier_density.py`** (ficha 6): la fórmula coincide
   literalmente. Y **el corte espectral que el documento propone como alternativa está escrito**:
   `particion_espectral` por el vector de Fiedler, en `experiments/driver_neel_salamanca.py` —
   **SALAMANCA** (ficha 24). **El documento pedía la vía de W sola y SALAMANCA es esa vía**, y ninguna
   de las dos está conectada.
5. **N > 22** — la enumeración exhaustiva no escala, y para campos mayores *"todo criterio de sonda
   queda sin referencia exacta"*. **Sigue abierto**, y el paper lo declara en §8 ("N=32 scale").

### 6.6 Hubo una TASK para esto, con seis versiones, y quedó bloqueada en tres decisiones

**Esto lo encontré después de escribir los §6.1 a §6.5, y corrige lo que estaba por afirmar.** Un
`grep -rln "CRITERIOS_diversidad"` sobre el repo —hecho para verificar una frase mía— devolvió
**`docs/tasks/TASK_criterios_diversidad_services_v1.md` a `v6.md`**, seis archivos del **9 sep 2026**,
el mismo día que el documento de criterios. No los había visto, y cambian la lectura entera.

**Qué eran** (leído): la TASK de **traer los criterios a `services/`**. Sus seis versiones son de la
misma noche —23:01, 23:16, 23:20, 23:22, 23:23 y 23:24— así que son una conversación afinando la TASK,
no seis ejecuciones.

**Qué tenía en el alcance, textual de v1:**

> *"Entra: … `N_eff` y masa agregada top-k. **Agregado, no máximo individual** — el máximo estimado
> tiene sesgo hacia arriba (26.5% de error contra 16.0% del top-10…). **Cantidades de W sola, sin
> muestrear: índice de frustración, `frac_neg`, espectro, CV de frecuencias marginales. Diagnósticos de
> exactitud: valores distintos, diádico sí/no, fracción de empates, fracción frágil al reescribir el
> producto.**"*

Es decir: **C.3 y los cinco criterios D estaban en el alcance de una TASK de septiembre.** Lo que el
§6.3 de este reporte lista como "el instrumento no lo tiene" **no es un olvido: es una TASK que no
llegó a ejecutarse en esa parte.**

**Por qué no llegó, textual de v1:** la TASK tiene una sección llamada **"Decisiones pendientes de
delamor — bloquean la implementación"**, con tres:

| | la decisión de septiembre | qué pasó |
|---|---|---|
| **D2** | `node_presence`: **(a) ponderada por masa** —*"deriva 0.03 contra 0.19 sin ponderar"*, marcada **"Recomendada"**— o **(b) sin ponderar, como `analytics.py` hoy — hereda el sesgo de conteo** | **es la decisión que delamor tomó el 15 nov 2026**: *"sin pesar la masa, hay que ponderar; esto hay que hacerlo"*. **La misma pregunta, la misma recomendación, dos meses y seis días después** |
| **D3** | el alcance: **(a) sólo Nivel A + Nivel D (W sola)**, *"cero dependencias nuevas, cero decisiones abiertas"*, **"Recomendada"** | **sin responder.** El Nivel A se hizo; el Nivel D, no |
| **D4** | los nombres de **las dos coercividades**, *"hoy son dos cantidades distintas con el mismo nombre"* | **sin responder.** El glosario de hoy las sigue trayendo como dos objetos |

**Y una cuarta cosa, que no era una decisión bloqueante sino una opción de diseño, y sí se hizo.** v1
decía: *"La primitiva ya existe **tres veces**: `coco.py`, `monitor_service.py`, `orbit_analytics.py`.
Escribirla de nuevo la haría cuarta"*, y proponía la **opción B**: *"extraer a
`services/hopfield_sampling.py`… Baja de tres copias a una"*, como **TASK propia y posterior**.

**Medido hoy:** la extracción **ocurrió**, con otro nombre — `landscape_engine.relax_orbit` es la única
implementación, y `coco.py:778` y `monitor_service.py:1224` conservan `_relax_orbit` como **envoltorios
que delegan** (`return relax_orbit(sigma, W, max_iter)`). **Tres copias bajaron a una.** La que sigue
afuera es la cuarta que v1 nombraba: `experiments/orbit_analytics.py:156`.

**Lo que esto significa, y es el hallazgo más grande de la revisión:** **dos de las tres cosas que
delamor decidió el 15 de noviembre ya estaban planteadas como decisiones pendientes el 9 de
septiembre** — ponderar por masa es `D2`, y "un solo corazón" es la opción B de la misma TASK. La
primera siguió esperando dos meses; la segunda se hizo y nadie la cerró contra la TASK que la pidió.

**Mi A3, dicho:** estaba por escribir que *"nadie sabía que lo estaba implementando"*. Es falso, y lo
habría afirmado sin haber hecho el `grep` que lo desmentía — un `grep` que hice **para verificar otra
frase**. Lo que sí queda en pie, y es más chico y más preciso: **ningún `.py` de `services/` cita el
documento ni la TASK** (medido: `grep -rn "CRITERIOS_diversidad" services/ iap_chatroom/` → 0). La
fuente existe, la TASK existe, y **el código no apunta a ninguna de las dos.**

### 6.7 Mi opinión, marcada como opinión

La TASK pide propuesta con razón, y delamor pidió opinión. **Esto es opinión, no medición**, y lo que la
sostiene está arriba.

1. **El documento no está viejo: está adelantado.** Especifica cinco criterios de W sola de los que el
   instrumento tiene **uno y medio**, y la ponderación por masa que se decidió el 15 nov **ya estaba
   ahí desde septiembre, con su número medido**. Mi lectura: **no hay que revisar el documento, hay que
   terminar de implementarlo.** Lo único que yo le cambiaría es agregarle ε como cuarta mitigación en
   §4 — y eso **no lo hago**: el documento no es mío y la traza fechada no se reescribe.
2. **Lo más barato con más retorno es D.2 y D.4.** `frac_neg` es una suma sobre W, y el `CV` de las
   marginales es un `desvío/media` sobre una `f_i` **que el código ya calcula** (`node_probs:250`). Son
   **dos líneas cada uno**, no necesitan muestreo, y son propiedades de W: no dependen de presupuesto
   ni de medida de referencia, así que no arrastran ninguna de las condiciones de C.
3. **D.5 es lo que yo pondría primero, aunque no sea una métrica para mostrar.** El documento lo llama
   *"diagnóstico obligatorio antes de reportar cualquier número"*. Hoy el instrumento tiene ε, que
   resuelve el empate, pero **no tiene el diagnóstico que dice si el empate hacía falta resolverlo en
   esa W**: `diádico`, `frac_empates` y `frágil` son tres booleanos o fracciones baratas que responden
   *"¿esta W está en el régimen exacto o en el frágil?"*. Con el inventario completo a la vista, es el
   único lugar del documento donde el instrumento **reporta números sin su diagnóstico al lado**, y el
   proyecto ya paga por eso en otro lado: los seis tests `NO MEDIDO` de `P23` existen porque un insumo
   cambió sin que nadie lo notara.
4. **D.1 es el que más me importa conceptualmente y el que menos urge.** Es la métrica que
   `check_orientability` **no** mide (ficha 23), su propio xfail ya tiene el campo mínimo para probarla,
   y el helper ya está escrito dentro de ese test. Mover ese helper a `services/` con sus dos casos es
   la tarea más corta del documento. Lo que me hace ponerlo cuarto y no primero: **es O(N³)** y el
   documento lo dice; a N = 32 es trivial, pero es el único de los cinco que escala mal.
5. **D.3 lo dejaría para después, y con una razón.** El espectro es barato de calcular y **caro de
   leer**: `λ_min`, `λ_max` y la brecha no tienen hoy ningún umbral ni ninguna referencia en el
   proyecto, así que entrarían al panel como tres números sin criterio. Es el caso contrario al de D.2:
   igual de fácil, y sin nadie que sepa qué hacer con el resultado.
6. **Lo que no haría:** tocar C.3. El sesgo que advierte no está en el instrumento porque el proyecto
   eligió `N_eff` en todas partes — hizo lo que C.2 dice — y agregar `T_k` sumaría una cantidad cuya
   orientación **se invierte** respecto de las demás (*"`T_k` crece cuando la diversidad baja"*, lo
   advierte el propio documento). En un panel de seguimiento eso es una trampa de lectura.
7. **Y la que no es una métrica y para mí es la conclusión de la revisión.** El documento se declara
   *autocontenido*, y **lo es**; la TASK que lo iba a implementar existe y **dice exactamente qué
   faltaba y qué lo bloqueaba**. Lo que no existe es **el camino de vuelta**: ningún `.py` de
   `services/` cita el documento ni la TASK (medido: `grep -rn "CRITERIOS_diversidad"
   services/ iap_chatroom/` → **0**). Así que la especificación quedó a un lado, la TASK a otro, y el
   código en medio **sin apuntar a ninguno de los dos** — y por eso `D2` pudo esperar dos meses y
   volver como una decisión nueva el 15 de noviembre.
   **Para mí la lección es ésta, y no es sobre métricas:** una decisión pendiente que vive **sólo**
   dentro de una TASK no vuelve a aparecer. Es la misma forma que `P16` —*"un «sin decidir» que ya
   estaba decidido es más caro que uno abierto, porque nadie lo busca"* (`CLAUDE.md`)— y acá es su
   espejo: **un «decidir esto» que nadie busca cuesta dos meses.** Lo que lo haría visible es barato y
   el proyecto ya tiene la pieza: **la fuente de una métrica se cita donde la métrica vive**, y
   `fuente/afirmaciones.toml` con la comparación 7 del mecanismo ya sabe sostener exactamente eso.
   Lo mismo del otro lado: `D4` —las dos coercividades con el mismo nombre— es una fila de
   `fuente/objetos.toml` esperando que alguien la escriba.
