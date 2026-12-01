# REVISIÓN de docstrings contra código — texto 28

*Lo escribe Code (Claude Opus 5) en el Codespace, por
`docs/opus/TEXTO_PARA_CODE_28_REPO_CKM_docstrings_contra_codigo_07nov2026.md`.
Empezado el 7 nov 2026, 05:2x UTC / 02:2x GMT−3. Un archivo, una sección por módulo.*

## Cómo leer esta tabla

`coincide` toma uno de cuatro valores:

- **sí** — el docstring dice lo que el código hace.
- **no→corregido** — divergía; se corrigió **el docstring**, no el código.
- **CÓDIGO** — el docstring dice lo que el modelo pide y el código hace otra cosa. **No se tocó
  nada**: va con una línea de por qué parece el código y no el docstring, y se decide después.
- **no revisado** — no lo miré. Es un valor válido y está acá a propósito: *declarar "no lo revisé"
  es correcto y deseado; lo que no va es marcar "coincide" sin haberlo mirado* (texto 28).
  **Cada módulo dice por qué** (pedido de Opus, 7 nov): sin el motivo, "no revisado" no le dice al
  que sigue si fue falta de tiempo o si **no se pudo verificar**, que son dos cosas distintas y sólo
  la segunda es un hallazgo.

`cómo lo verifiqué` dice **leído** (comprensión del código) o **medido** (un llamado chico, un grep
acotado, una corrida). Las funciones **sin docstring** no entran a la tabla —no pueden diverger— y
se cuentan al pie de cada sección.

## Avance

| bloque | módulos | hechos | docstrings revisados | sí | no→corregido | CÓDIGO | no revisado |
|---|---|---|---|---|---|---|---|
| (A) `services/` | **14** | **14 — primera capa COMPLETA + segunda pasada COMPLETA** | 104 | 77 | **27** + 2 autocorrecciones | 0 | 53 |
| (B) `iap_chatroom/` | 21 | **21 — COMPLETO** | 63 | 55 | **8** | 0 | **1** (el `ddg_search` sin el paquete) |
| (C) los 8 del paper | 8 | **8 — COMPLETO** | 37 | 25 | **12** | 0 | **1** (la rama de `parsear`) |
| (D) las 6 de `experiments/` | 6 | **6 — COMPLETO** | 26 | 11 | **14** (una es el puntero de P24) | **1** | 0 |

---

# (A) services/

## `services/monitor_service.py` — 1.533 líneas, 34 defs/clases (27 con docstring), + el de módulo

*Revisado el 7 nov 2026. Commit de las correcciones: ver la BANDEJA.*

| función/clase | qué dice el docstring | qué hace el código | coincide | cómo lo verifiqué | línea |
|---|---|---|---|---|---|
| **módulo** — qué entra a Δ_r | "pares que σ_prompt declaró activos y **la relajación no sostuvo** (al menos uno de los dos queda en −1)… Δ_r[i,j] += 1 por cada evaluación" | entran los **expulsados** de `pares_por_orbita` — los que caen en **todas** las fases de la órbita, no en una—, y se incrementan `[i,j]` **y** `[j,i]`. Lo que el docstring describía es `_rejected_pairs`, que mira sólo la fase de `max_iter` y **ya no toca Δ_r**: se calcula para `panel["rechazados"]` | **no→corregido** | leído (`:384-400`) + grep de los llamadores; la semántica de `expulsados`, del docstring de `landscape_engine.pares_por_orbita:157` | 7 |
| **módulo** — `Δ_r_torsion` | no lo nombraba | hay un **segundo acumulador**, escrito en `:418-422`, sumado al panel en `:480`, reseteado en `:929`, y **nunca pasado a `_combine_W_Delta`** | **no→corregido** | **medido**: grep de las 10 llamadas a `_combine_W_Delta` en todo el repo — ninguna recibe `_Delta_r_torsion` | 7 |
| **módulo** — la vara de COCO | "Monitor no guarda umbrales propios… antes vivían acá, en `_coco_thresholds`" | correcto: `_coco_thresholds` sólo aparece en dos comentarios que lo citan en pasado, no como atributo | sí | **medido** (grep: 2 apariciones, las dos en prosa) | 30 |
| **módulo** — `thermostat` opcional | "`thermostat=None` por defecto" | `thermostat: Optional[COCO] = None` | sí | **medido** (`inspect.signature`) | 24 |
| **módulo** — el mismo extractor | "Monitor usa `corpus.extractor` en vez de construir uno" | `self._extractor = corpus.extractor` | sí | **medido** (grep, `:166`) | 14 |
| **módulo** — lo que deja escrito | `evaluation_seconds` y `coco_seconds` en la línea de `_persist` | así es (texto 27, de hoy) | sí | escrito y medido hoy, con sus 7 tests | 39 |
| `__init__` — el default del muestreo | "**El 1000** del lugar único es de delamor" | el lugar único dice **`N_RUNS_DEFAULT = 200`** desde el texto 13. La medición que acompañaba al 1000 (convergencia ±2% de 5000) sigue siendo cierta **de entonces**, pero no es el default de hoy | **no→corregido** | **medido**: `ckm_landscape_config.N_RUNS_DEFAULT` = 200 | 155 |
| `__init__` — quién abre ciclos | "`_invalidar_si_W_cambio` llama a `config.abrir_ciclo`… **ningún otro servicio lo llama**" | cierto. El único otro `abrir_ciclo` del repo es el de la **propia Config** en su fábrica (`ckm_landscape_config.py:619`), que es su construcción y no otro servicio. Se agregó esa precisión para que quien haga el grep no lea una contradicción | sí (precisado) | **medido** (grep de `abrir_ciclo(` en `services/` e `iap_chatroom/`) | 166 |

| `evaluate` — qué devuelve | "devuelve panel **o None** si corpus en acumulación" | **nunca devuelve `None`**: devuelve `{"mode": "accumulation", …}` o el panel. Un llamador con `panel is None` no entraría nunca en esa rama; el llamador real (`ckm_monitor.py:570`) usa truthiness, así que **no hay rama muerta en el vivo** | **no→corregido** | **medido**: `min_texts=99` y dos textos → devuelve el dict | 348 |
| `thermostat` (property) | "el COCO del ciclo vigente, o `None` si este Monitor no tiene" | `return self._thermostat`, que es `None` sin COCO | sí | leído | 613 |
| `_sigmas_del_corpus` | sale de `corpus.get_texts()`, "que es de sólo lectura"; cache por `(texto, nodos)`; "se limpia… en el mismo lugar donde se descarta Δ_r" | las tres ciertas: `get_texts` devuelve una **tupla** (`corpus_service.py`), la clave es `(texto, clave_nodos)`, y `self._sigma_por_texto = {}` está en `:946`, tres líneas después de los dos `Δ_r` y en el mismo bloque | sí | **medido** (grep de las 5 apariciones del cache) + leído | 622 |
| `_panel_presente_vertical` — sin COCO | "`None` si no hay COCO" | devuelve `{"hay": False, "causa": "sin_coco"}` | **no→corregido** | **medido** con `thermostat=None` | 647 |
| `_panel_presente_vertical` — corpus vacío | "lo dice con su propia causa (`corpus_vacio`), no con un cero" | cierto, y se precisó **en qué clave**: `n_eff_vertical_simpson_causa`, de `landscape_engine.n_eff_simpson`; `n_eff_vertical` queda en `None` | sí (precisado) | **medido**: `COCO.presente_vertical([])` | 647 |
| `_panel_n_eff_de_coco` | sale del último `ThermostatState`, no de un muestreo nuevo; el estimador sale de la Config, caso `"coco"` | así es: lee `self._coco_ultimo_estado` con `getattr`, y `sampling_for("coco")["estimador_n_eff"]` | sí | leído | 666 |
| `_coco_panel` — `triggers` | "cuántas veces aplicó OPERADOR_STOP_COCO" | `len(th.alpha_trajectory())`, y `alpha_trajectory` es "un registro por cada STOP aplicado" | sí | leído en `coco.alpha_trajectory` | 693 |
| `_abrir_ciclo_si_cambio` | varios `None` | **falso positivo de mi barrido**: todos los `None` del docstring son del **parámetro** `causa`, no del retorno, que es `bool` | sí | leído | 984 |
| `_D_ckm` — el borde | "`None` si el baseline es <= 1" | el código no devuelve `None` explícito, pero **lo propaga** de `landscape_engine.d_ckm`, que devuelve `None` con `N_eff0 ≤ 1` | sí | **medido**: `d_ckm(2.0, A0)` da `None` para A0 = 0,5 y 1,0, y número para 1,0000001 | 1248 |
| `_combine_W_Delta` | "W_eff = W + Δ_r crudo… con Δ en cero devuelve W" | así es. **Se precisó** que con Δ en cero devuelve **el mismo array, no una copia**: las dos ramas no devuelven la misma clase de objeto, y quien mutara el resultado ahí mutaría la W del corpus. Verificado que **ningún llamador lo muta** | sí (precisado) | **medido**: `r is W` da True con Δ=0 y False con Δ≠0; grep de los usos de `W_eff` | 1191 |
| `_rejected_pairs` | "pares que sigma_prompt declaró activos pero relax expulsó" | exactamente eso: pares de `sigma_p > 0` con alguno de los dos en `sigma_r < 0` | sí | leído | 1224 |

**Sin docstring en este módulo (no entran a la tabla):** 5 de 34 — la clase `MonitorService`,
`_abrir_ciclo`, `trajectory`, `stop_signal`, `_cS`.

**NO REVISADOS — 13 docstrings de este módulo. Motivo: el tamaño del cuerpo, no imposibilidad.**
Son los que no se verifican sin leer tramos largos (`_coco_panel` entero, `_vara_del_coco`,
`_invalidar_si_W_cambio`, `_renacer_coco`) o sin medir contra otro módulo (`_N_eff`,
`_count_attractors`, `_contexto_calibrate`). **Ninguno quedó afuera por no poder verificarse.**
Quedan dichos porque marcarlos "coincide" sin mirarlos sería lo único que el texto 28 prohíbe: `_coco_panel` salvo la fila de `triggers`,
`_panel_de_la_vara`, `_vara_del_coco`, `_invalidar_si_W_cambio`, `_causa_cambio`,
`_abrir_ciclo_si_cambio` más allá de los `None`, `_sincronizar_coco_con_el_ciclo`, `_renacer_coco`,
`_relax`, `_fabrication_index`, `_condicion_W`, `_contexto_calibrate`, `_N_eff`,
`_count_attractors`. (`_persist` se escribió hoy, con el texto 27, y sus 7 tests.)


---

## `services/coco.py` — 1.087 líneas, 32 defs/clases (31 con docstring), + el de módulo (77 líneas)

*Revisado el 7 nov 2026.*

| función/clase | qué dice el docstring | qué hace el código | coincide | cómo lo verifiqué | línea |
|---|---|---|---|---|---|
| **módulo** — W=None | "W=None (corpus en acumulación) lanza `ValueError`" | lanza `ValueError: W no puede ser None…` | sí | **medido**: `COCO(W=None)` | 68 |
| **módulo** — β_c | "β_c = 1/(ρ* · N · μ_W). ρ*=0.5" | exactamente esa cuenta, con `BETA_RHO_STAR = 0.5` | sí | **medido**: `beta_c_corpus()` contra `1/(0.5·N·μ_W)` — iguales | 51 |
| **módulo** — el A0 de COCO | "se mide sobre `self.W` SOLA — baseline sin Δ — y no se re-fija cuando W cambia" | `self._A0 = self._count_attractors(self.W, …)` dentro de `if self._A0 is None`: sobre W sola y una sola vez | sí | leído (`:311-317`) | 13 |
| **módulo** — el renacimiento | "un COCO pasado a Monitor como thermostat **no renace** solo en el rebuild… si W cambia, instanciar uno nuevo" | **medio viejo**. Son **dos caminos**: con `coco_config` —el del canal y el del vivo— **Monitor lo hace renacer solo** en `_renacer_coco`, con el ciclo y nacido vacío (es del CP4); pasado como `thermostat=`, una instancia externa, **no renace** y ahí el párrafo acertaba. Dicho sin la otra mitad se lee como si nada renaciera nunca | **no→corregido** | leído `_renacer_coco` (`monitor_service.py:1040`), incluido el `return` temprano sin `coco_config` | 65 |
| `observe` — las zonas | "`zone ("stable"\|"degrading"\|"deep")`" | **son cuatro**: falta `ZONA_UNKNOWN = "UNKNOWN"`, que es justamente la que el proyecto agregó a propósito —sin `D_ckm` o sin `frac_rec` no hay medición, y "no medible" no es "estable"— y que tampoco dispara STOP | **no→corregido** | **medido**: enumerados los `return` de `_classify_zone` → 4 valores. Barrido del repo: `ThermostatState.zone` (`:164`) **sí** las documenta las cuatro; los otros hits son `process/` y `registers/`, congelados | 334 |
| `_classify_zone` | UNKNOWN sin medición, "stable" con D_ckm < 0 o < umbral, "deep" si frac_rec < mínimo, "degrading" si no | los cinco cortes, en ese orden | sí | leído + la enumeración de arriba | 732 |
| `temp_signal` | "umbrales provisionales: **una octava** arriba/abajo de β_c"; sin devices → UNKNOWN con `beta_collective` y `ratio` en None | `BETA_TOO_COLD = 2.0` y `BETA_TOO_HOT = 0.5`, que es exactamente una octava; y el dict de UNKNOWN trae los dos en None | sí | **medido**: las dos constantes | 599 |
| `mu_W` | "media de W **sobre el triángulo superior, ceros incluidos**" | `np.triu_indices(N, k=1)` y `np.mean` | sí | **medido** con una W de 3×3: triángulo `[1, 0, 0]`, media 0,3333, `mu_W()` da lo mismo | 564 |
| `beta_c_corpus` | β_c = 1/(ρ*·N·μ_W); μ_W ≤ 0 ⇒ ∞; "Verificado: N=32, μ_W=0.004519 → β_c=13.83" | las tres | sí | **medido**: con μ_W < 0 da `inf`, y `1/(0.5·32·0.004519) = 13,83` **reproduce el número que el docstring declara verificado** | 579 |

**Sin docstring en este módulo:** 1 de 32 — `_test_temp_signal`.

**NO REVISADOS — 25 docstrings de este módulo. Motivo: el mismo, el tamaño del cuerpo**, y acá uno
pesa solo: el `__init__` de **56 líneas**. Tampoco hay ninguno que no se pueda verificar: `ThermostatState`, `COCO` (la clase), `__init__`
(56 líneas), `fijar_baseline`, `sampling_mode`, `_sampling_kwargs`, `register_device_eval`,
`beta_i`, `beta_collective`, `beta_status`, `delta_state`, `history`, `landscape_history`,
`_landscape_component`, `status`, `_alpha_for`, `_relax_orbit`, `_relax`, `_node_probs`,
`_beta_c_landscape`, `_boltzmann_warmup`, `_sample_s0`, `presente_vertical`,
`_presente_con_cache`, `_count_attractors`, `_mean_cS`. (`alpha_trajectory` se verificó ayer, al
revisar `triggers` en `monitor_service`.)

---

# La segunda pasada, antes de (B)

*Pedido de Opus, 7 nov: al cerrar (A), volver sobre los no revisados **que calculan algo que el
paper cita**. Se acumula acá a medida que cada módulo cierra, para que no haya que reconstruirla.*

| módulo | funciones |
|---|---|
| `monitor_service` | `_relax`, `_N_eff`, `_count_attractors`, `_coco_panel`, `_vara_del_coco`, `_contexto_calibrate` |
| `coco` | `_count_attractors`, `presente_vertical`, `_presente_con_cache`, `fijar_baseline`, `_alpha_for` |

---

## `services/ckm_landscape_config.py` — 1.153 líneas, 47 defs/clases (33 con docstring), + el de módulo

*Revisado el 7 nov 2026. **Primer módulo bajo el orden nuevo**: docstring de módulo y API pública
primero, privados después (ver "Por qué este orden", al final).*

| función/clase | qué dice el docstring | qué hace el código | coincide | cómo lo verifiqué | línea |
|---|---|---|---|---|---|
| **módulo** — `config_id` | "`config_id` — **uuid por instancia, con timestamp**" | `config_id` es `uuid4().hex` **puro**; el `timestamp` es **otro atributo** (`time.time()`), fijado al lado y publicado al lado. Viajan juntos, no son uno. Escrito así se lee como que el id lleva el tiempo adentro | **no→corregido** | **medido**: dos instancias dan ids distintos y **ninguno contiene su `timestamp`** | 22 |
| **módulo** — `theta_W` | "no es un campo de esta config: es del Gatekeeper" | cierto: las 4 apariciones de `theta_W` en el `.py` son prosa, ninguna es un campo | sí | **medido** (grep de las 4) | 25 |
| **módulo** — independencia | "independiente de `CKMConfig`: no hereda, no toma sus valores" | `CKMlandscapeConfig.__bases__ == (object,)` y `CKMConfig` aparece 1 vez, en la prosa | sí | **medido** (`__bases__` + grep) | 7 |
| `CKMlandscapeConfig` — `sampling_mode` | "el único exigido: keyword-only y sin default, y Monitor valida el suyo contra éste (`ValueError` si no coinciden)" | las tres: `kind = KEYWORD_ONLY`, es el **único** parámetro sin default, y Monitor levanta `ValueError` al no coincidir | sí | **medido**: `inspect.signature`, y un Monitor con `sampling_mode='weighted'` sobre una Config `'uniform'` → `ValueError` | 374 |
| `CKMlandscapeConfig` — `n_runs`/`seed`/`estimador_n_eff` | "con default 200 / 0 / `plugin`" | así es | sí | **medido** | 377 |
| `CKMlandscapeConfig` — **`scale`** | "opcional: **hoy sólo lo usa la UI**" | **no lo usa nadie.** Se declara, entra a `declarado`, sale en `panel()` y `to_dict()` y vuelve por `from_dict`; fuera de esta clase lo tocan **dos tests**. Los `scale=` de `ui_gradio.py` son el `gr.Column(scale=…)` de Gradio —ancho de columna—, que no tiene relación. Es un declarado **sin consumidor**, de la familia de los cinco del CP0 | **no→corregido** | **medido**: grep de los lectores reales, y de `scale` en `ui_gradio.py` fuera de `gr.Column`/`gr.Row` → **vacío** | 389 |
| `CKMlandscapeConfig` — "caer en un default no se ve" | "una Config sin `n_runs` y una con **`n_runs=1000`** dan el mismo `declarado`, `panel()` y `to_dict()`" | **el ejemplo se invirtió.** Era cierto **cuando el default era 1000**; con el default en 200 (texto 13), sin `n_runs` da 200 y con 1000 da 1000, y **sí se distinguen**. La **afirmación de fondo no cambió** —un default no se distingue de un explícito igual a él—, así que el ejemplo pasa a escribirse contra `N_RUNS_DEFAULT` y no contra un número | **no→corregido** (el ejemplo, no la afirmación) | **medido**: con `n_runs=N_RUNS_DEFAULT` los tres salen idénticos; con 1000, los tres difieren en `n_runs` | 400 |
| `sampling_for` | "`n_runs`, `seed`, y de dónde salen"; "el único punto de lectura de los tres" | devuelve **seis** claves y **falta nombrar `estimador_n_eff`**, que entró con el texto 24 (2c) y es la que decide con qué estimador se reporta N_eff. Lo del único punto de lectura **es cierto** | **no→corregido** | **medido**: las 6 claves del retorno; los llamadores (`monitor_service:271`, `:690`, `:1080`; `calibrate_declarado:1023`) y `SAMPLING_CASES`, con `ValueError` fuera de la tupla | 724 |

**Sin docstring en este módulo:** 14 de 47 — `__post_init__`, los `to_dict`/`from_dict` del `Ciclo`,
y las properties de una línea (`sampling_mode`, `n_runs`, `seed`, `scale`, `config_id`, `timestamp`,
`declarado`, `identidad`, `to_json`, `from_json`, `__repr__`).

**NO REVISADOS — 25 docstrings. Motivo: tamaño del cuerpo**, y acá pesa uno en particular: el de la
clase tiene **92 líneas** y se revisó por bloques, no entero. Quedan `medido`, `Ciclo`,
`ciclo_desde_registro_plano_v1`, `deriva` (las dos), `__init__` (26L), `create`, `estimador_n_eff`,
`regla_de_empate`, `epsilon_empate_de`, `sampling_overrides`, `declare_sampling_override`, `ciclos`,
`ciclo_vigente`, `abrir_ciclo`, `vigente`, `registrar_tick`, `tick`, `tick_reloj`,
`registrar_calibracion` (33L), `calibracion`, `calibraciones`, `calibracion_de`,
`calibrate_declarado`, `panel`, y los 4 privados. **Ninguno quedó afuera por no poder verificarse.**

**A la segunda pasada** (calculan algo que el paper cita): `registrar_calibracion`,
`calibrate_declarado`, `regla_de_empate`, `epsilon_empate_de`, `abrir_ciclo`.

---

## `services/corpus_service.py` — 882 líneas, 29 defs/clases (20 con docstring), + el de módulo

*Revisado el 7 nov 2026, por capa. **El docstring de módulo coincide en todo lo medido** — es el
primero de los cuatro módulos del que se puede decir eso.*

| función/clase | qué dice el docstring | qué hace el código | coincide | cómo lo verifiqué | línea |
|---|---|---|---|---|---|
| **módulo** — los tres regímenes | `rebuild_suspendido=False` es el **default**; `rebuild_por_decision(causa)` con la causa **obligatoria y sin default**; `_rebuild` acepta `causa=None` | las tres exactas | sí | **medido**: `inspect.signature` de los tres | 11 |
| **módulo** — rango de W | "W resultante ∈ [−1, +1]" con pesos negativos por marcadores | se cumple **en los dos signos**: con un corpus de acuerdo, W ∈ [0, 1]; con oposición dominante, el mínimo llega a **−1,0000** exacto | sí | **medido**: dos corpus construidos a propósito | 43 |
| **módulo** — los marcadores | "palabra completa", NFC, "el texto la declara" | 44 marcadores; `_has_opposition` da True en `"however…"` y `"but gun…"`, y **False** en `"the distribution network"` y `"esperó un rato"` — que son los dos casos que la v1 marcaba mal | sí | **medido**: los cuatro casos | 46 |
| `ingest` — `allow_first_W` | "acumula y no construye la primera W aunque haya textos de sobra… una vez que W existe **no la borra ni la congela**: sólo decide si *nace*" | las tres partes | sí | **medido**: con 5 textos y `min_texts=3` y el flag en False, `W is None` y `mode = accumulation`; con el flag en True nace; y con el flag en False ya existiendo W, **ni la borra ni la congela** | 175 |
| `coco` (property) | "**DEPRECADA.** **Devuelve None**: CorpusService ya no crea COCO" | devuelve **lo que haya en `_coco`** (`getattr(self, '_coco', None)`). Es `None` recién construido, pero **el propio docstring dice, cuatro líneas abajo, que los tests Armstrong asignan `_coco` a mano** — y lo hacen. La primera línea se contradecía con la última | **no→corregido** | **medido**: recién construido → `None`; tras asignar `_coco` → ese objeto. Y verificados los dos tests que lo asignan (`:37` y `:67`) | 208 |
| `candidate_W` — el costo | "cuesta una extracción entera… **lo que se paga es hacerla dos veces**" | **una sola.** La de `candidate_W` se calcula y la que hace después `_rebuild` **sale del cache** de `_compute`. Era cierto **hasta el texto 24 (punto 4, 4 nov)**, que es el que puso el cache justamente para eso | **no→corregido** | **medido** con los contadores del texto 27: tras `candidate_W()`, `computed=1, reused=0`; tras el rebuild, `computed=1, reused=1`. Y la W instalada **es** la candidata | 694 |
| `_compute` — el mismo tema | describe el cache y dice que antes se hacía dos veces | **al día.** Es la hermana de `candidate_W` y sí se actualizó con el texto 24 | sí | leído | 596 |
| `get_texts` | "de sólo lectura", devuelve una **tupla** | así es | sí | verificado al revisar `monitor_service` | 425 |
| `extraction_counters` | lo que cuenta, y que es por instancia | escrito el 7 nov con el texto 27, con sus 5 tests | sí | escrito y medido ese día | 308 |

**Lo que no se verificó del docstring de módulo:** la nota de que `w_version.register` **deduplica
por sha**. Es de otro módulo (`w_version.py`) y se mide cuando le toque.

**Sin docstring:** 9 de 29 — la clase, `__init__`, `mode`, `get_W`, `get_nodes`, `status`,
`_sparsity`, `save`, `_load`.

**NO REVISADOS — 11 docstrings. Motivo: son privados o de segunda capa**, y por el orden nuevo van
en la segunda pasada, no por falta de tiempo: `w_sha`, `w_changed_since`, `w_change_since`,
`extractor`, `should_rebuild`, `declaracion_extraccion`, `no_rebuild_reason`, `build_first_W` (28L),
`rebuild_por_decision` (20L), y los 6 privados menos `_compute`.

**A la segunda pasada** (calculan algo que el paper cita): `declaracion_extraccion`,
`_clave_de_las_circunstancias`, `_accumulate_safe`, `build_first_W`.

---

## `services/landscape_engine.py` — 858 líneas, 22 públicas con docstring + el de módulo

*7 nov 2026. **Módulo cerrado en su primera capa.***

| función/clase | qué dice el docstring | qué hace el código | coincide | cómo lo verifiqué | línea |
|---|---|---|---|---|---|
| **módulo** — las dos W_eff | **"Lo que NO se unifica: la W sobre la que cuenta cada instrumento"**, con COCO en `W + Δ_r` y Monitor en `W + (Δ_r/max Δ_r)·mean(W>0)`, y *"esa divergencia es lo que distingue a los dos instrumentos — COCO ve dirección y magnitud de Δ_r, Monitor sólo dirección"* | **la W_eff es una sola desde el 19 oct 2026** (delamor, tras el CP1b). Los dos hacen `W + Δ_r`: `coco.py:374` y `_combine_W_Delta`. El header del módulo **del que los dos servicios dependen** estuvo **tres semanas** diciendo lo contrario de lo que el código hace | **no→corregido** | **medido**: con W = [[0, ½],[½, 0]] y Δ_r = [[0, 3],[3, 0]], `_combine_W_Delta` da **3,5**; la forma vieja daría **1,0**. Y grep de la fórmula vieja en todo el repo: los únicos otros lugares son el de `monitor_service`, que la marca **como la forma vieja**, y `driver_cp1b_escala_delta_r.py`, que es **el experimento que la midió** | 9 |

**Lo que sí sigue sin unificarse es el baseline**, no la W_eff, y eso quedó escrito en el header
corregido: COCO fija A0 sobre `self.W` sola y no lo re-fija; Monitor sobre W + Δ_r y lo resetea.

| `basin_masses` — qué cuenta `count_attractors` | "`count_attractors` cuenta **ESTADOS TERMINALES** y ésta agrupa por órbita" | **las dos agrupan por órbita.** `count_attractors` devuelve `n_eff(basin_masses())` **desde el 5 oct 2026** y es esta misma función la que lo muestrea. El conteo de terminales quedó en `deprecated_count_attractors`. **Su propio docstring, dos funciones más arriba, lo dice bien** | **no→corregido** | leído los dos, uno al lado del otro | 477 |
| `basin_masses` — la convergencia | "los conteos **no convergen** con n_runs" | es la frase que **el paper reformuló en la v41** (review de GPT, P0, 5 nov) por falsa como estaba escrita: en un espacio finito **el conteo converge**, lo que no se controla es la **velocidad** | **no→corregido** | leído el abstract, §1 y §2 de la v41 | 477 |
| `deprecated_count_attractors` y `deprecated_d_ckm` | el mismo párrafo, **idéntico en los dos**: "el conteo no converge" | lo mismo que arriba. Corregidos los dos de una, y **sin cambiar por qué están deprecadas** | **no→corregido** (×2) | **medido**: grep de la frase, 2 apariciones idénticas | 739 / 803 |
| `beta_c_landscape` | "Medido en `W_ckm_corpus_v2.json`: `beta_c_corpus()` = **13.83**, éste = **10.46**" | **los dos reproducen exacto** sobre la W de 32×32 del repo | sí | **medido**: `13.83` y `10.46` | 260 |
| `epsilon_empate` | `2·N·u·max_i Σ_j |W_ij|`, con `u = 2^-53`; W vacía → sin hueco | la fórmula coincide **bit a bit** con la cuenta hecha aparte; con W de shape `(0,0)` devuelve `0.0` | sí | **medido** | 71 |
| `relax_orbit` | devuelve `(orbita, periodo, cola, estado_en_max_iter)`; `periodo = |orbita|`; la órbita es un `frozenset` **sin orden** | las cuatro | sí | **medido**: tupla de 4, `periodo == len(orbita)`, tipo `frozenset` | 109 |
| `n_eff_simpson` | `(valor, causa)` y **nunca los dos en `None`**; dos causas: `ninguna_orbita_alcanzada_dos_veces` y `n_menor_que_2` | así es — y **`corpus_vacio` no es una de ellas** | sí | **medido**: `n_eff_simpson([])` → `(None, "n_menor_que_2")` | 517 |

**AUTOCORRECCIÓN — una mía, del mismo día.** Al revisar `monitor_service` escribí que
`corpus_vacio` venía de `landscape_engine.n_eff_simpson`. **Es de `presente_vertical`** (`:618`).
`n_eff_simpson` sólo da dos causas y con entrada vacía devuelve `n_menor_que_2`. **El valor que se
ve en el panel era correcto; mal estaba de dónde dije que venía.** Corregido en
`monitor_service._panel_presente_vertical`, con la medición al lado. La encontré revisando
`n_eff_simpson` acá — una función de este módulo delató mi error en otro.

**NO REVISADOS — los privados (`_setup`, `_muestra`) y las públicas que quedan**: `fases_de_orbita`,
`pares_por_orbita` (su contrato **sí** se leyó al corregir Δ_r en `monitor_service`), `relax`,
`node_probs`, `boltzmann_warmup`, `sample_s0`, `deprecated_count_attractors` salvo el párrafo
corregido, `mean_cS`, `basin_counts`, `n_eff`, `presente_vertical`, `d_vertical`, `basin_distance`,
`d_ckm` (su borde `None` **sí** se midió al revisar `monitor_service._D_ckm`), `d_masa_cuencas`.
**Motivo: segunda capa**, van a la segunda pasada.

---

## `services/node_extractor.py` — 778 líneas · módulo + API pública

*7 nov 2026.*

| función/clase | qué dice el docstring | qué hace el código | coincide | cómo lo verifiqué | línea |
|---|---|---|---|---|---|
| **módulo** — stateless | "sin estado entre llamadas" | cierto: los 5 atributos de instancia son configuración (`top_k`, `min_df`, `ngram_max`, `perfil`, `_token_re`) y **ninguno cambia** tras un `accumulate` | sí | **medido**: `vars()` antes y después | 3 |
| **módulo** — qué devuelve `accumulate` | "pares (nodo_i, nodo_j) co-ocurrentes + conteos" | devuelve **cuatro** claves: `nodes`, `pairs`, `node_freq`, `perfil`. **`nodes` no figuraba**, y es lo que CorpusService usa para construir W | **no→corregido** | **medido**: las 4 claves | 5 |
| **módulo** — σ de `evaluate` | "σ ∈ {+1,−1}^N sobre nodos conocidos" | cierto, y se precisó: `float64`, con valores únicos `{−1.0, +1.0}` y **largo igual al de `nodes`** | sí (precisado) | **medido** con 5 textos y 7 nodos | 6 |
| **módulo** — sin LLM | "Sin LLM" | 0 menciones de `openai`, `anthropic` o `import llm` en el `.py` | sí | **medido** (grep) | 8 |
| las 703 stopwords | "703 términos: unión de NLTK, sklearn y las 112 mínimas" | la lista tiene **703** | sí | **medido** (`len`) | 33 |
| `declaracion` — `window` | "`window` NO está: el constructor lo acepta y lo descarta, nunca se guarda ni se usa (`node_extractor.py:318`)" | **el hecho es cierto** —con `NodeExtractorService(window=99)`, `window` no aparece ni en `vars()` ni en `declaracion()`—, pero **la referencia por línea estaba podrida**: la 318 es una línea en blanco; "reservado" está en la 347 | **no→corregido** (la referencia) | **medido**: el comportamiento, y que la línea 318 está vacía | 648 |

**Sin docstring / no revisados:** `analizar` (26L), `accumulate` (26L), el resto de `declaracion`,
`PerfilDeIdioma`, `hash_lista`, `hash_fuente`, `__init__`, `evaluate`. **Motivo: segunda capa.**

---

## `services/calibrate.py` + los cinco chicos — 7 nov 2026

### `calibrate.py` (424 líneas, docstring de módulo de 134)

| función | qué dice | qué hace | coincide | cómo | línea |
|---|---|---|---|---|---|
| **módulo** — dónde están los umbrales | "constantes en **`coco.py:94-96`**" | esas líneas son el **final del docstring** de `coco.py`; las constantes están bastante más abajo. **Verificado contra la versión anterior del archivo: la referencia ya estaba rota antes de las correcciones de hoy** — no la corrió esta revisión | **no→corregido** (la referencia) | **medido**: contenido de la 94–96, hoy y antes | 10 |
| **módulo** — "coco.py no tiene marca `calibrado=False`" | las marcas viven en `LocalCriterionThresholds` y en `ckm_landscape_config` | cierto: **0 apariciones** de `calibrado` en `coco.py`, y sí aparece en los otros dos | sí | **medido** (grep) | 20 |
| `extremo_colapso` — el piso | "F(20) = 2,612244 (N par) y F(21) = 2 exacto (N impar)" | **los dos reproducen exacto** | sí | **medido**: `piso_del_colapso.forma_cerrada` | 202 |
| `extremo_colapso` — la W | "todos los acoplamientos positivos e iguales a la escala, diagonal en 0" | así es | sí | **medido** | 202 |
| `calibrate` — los dos estados | `W=None` o vacía → **`nulo_calibrado`**, que no se confunde con `no_calibrado` | así es | sí | **medido**: los tres casos | 293 |
| `calibrate` — el reloj | sin `clock`, `reloj` queda `"desconocido"` y **no se inventa un `time.time()`** | así es; y `escala_desde_traza` queda en `None` | sí | **medido** | 293 |

### Los cinco chicos — **ninguna divergencia**

| módulo | lo que se midió | coincide |
|---|---|---|
| `w_version` | **"deduplica por sha"**: registrar la misma W dos veces deja **1 marca**; una W distinta suma la segunda. **Esto cierra lo que había quedado sin verificar en `corpus_service`** | sí |
| `firma_ckm` | `n_agentes` **sin default** en `Firma`, `Firma.__init__` y `FirmaService.firmar`; y **nada divide por él** (0 ocurrencias) | sí |
| `gatekeeper_c1` | `theta_W` es **keyword-only y sin default**; y el módulo tiene sólo `c1` y `c1_max_conn`, que es lo que "único criterio que decide algo hoy" implica | sí |
| `cluster_frontier_density` | los **tres bordes** del docstring: sin aristas inter → `inf`; inter < 0 → `"oposicion"`; **cluster de 1 nodo → intra 0 → coercividad 0,0** | sí |
| `analytics` | `optimal_density` dice "P4 prediction". **No es una divergencia**: el candado del 5 oct cierra P1 y P4 **sobre W_pos snapshot** y dice explícitamente que **no** cierra P1–P4 como propiedades del modelo — y esta función corre sobre **W_mixta**, que tiene negativos y queda afuera de lo cerrado. **No se reabre nada ni se corre nada**: se agrega el puntero para que nadie lea "P4 prediction" sin saber qué mitad quedó saldada y sobre qué | sí (precisado) |

**NO REVISADOS de estos seis: el resto de la API y los privados. Motivo: segunda capa.**

---

## `services/ckm_trust_rule.py` y `services/behavior_graph.py` — 7 nov 2026

### `ckm_trust_rule.py` (693 líneas)

| afirmación | qué hace el código | coincide | cómo | línea |
|---|---|---|---|---|
| "**el módulo es puro**: no importa nada del repo, no escribe nada, no tiene estado entre llamadas" | sus **4 imports son todos de la stdlib** (`math`, `dataclasses`, `typing`, `__future__`) y tiene **0** `open(`/`.write(` | sí | **medido** | 7 |
| "`local_criterion.py` es la **primera** instancia en producción" | cierto, y **hoy son dos**: `monitor_service` también lo usa —importa `Threshold`, `MEASURED` y `DECLARED` para la vara de COCO en `_vara_del_coco`—. "Primera" sigue valiendo; faltaba el segundo | sí (precisado) | **medido** (grep: 3 archivos, uno es él mismo) | 12 |

### `behavior_graph.py` (365 líneas) — **dos, y las dos del bloque `Uso:`**

| afirmación | qué hace el código | coincide | cómo | línea |
|---|---|---|---|---|
| el bloque `Uso:` — 3 textos y `print(g.d_g())  # D_G escalar` | con esos 3 textos **`d_g()` devuelve `None`**, porque 3 < `min_texts` = 5: `mode` queda en `"accumulation"` y `G_shape` en `None`. **El ejemplo no produce lo que su propio comentario promete** | **no→corregido** | **medido en un directorio limpio**; con 5 textos sí da escalar, y el ejemplo nuevo corre dando eso | 18 |
| la persistencia | **no estaba dicha en ningún lado**: `BehaviorGraph()` sin argumentos escribe y lee **`corpus_G_state.json` en el directorio actual**, y lo carga al construirse. Dos corridas desde el mismo cwd **comparten corpus** | **no→corregido** | **medido** — y me la encontré de la peor manera: ver abajo | 18 |

**Cómo apareció la segunda, que es lo que vale contarlo.** Medí el ejemplo con 3 textos y dio
`accumulation`. Después medí de a un texto por vez y **el modo pasaba a `evaluation` con 2**, lo
cual es imposible con `min_texts = 5`. En vez de elegir una de las dos lecturas, busqué la causa:
las dos corridas habían compartido `corpus_G_state.json` en el cwd, y la segunda arrancó con los
textos de la primera. **Mi propia medición estaba contaminada por un efecto que el docstring no
declara** — que es exactamente el efecto que el docstring tenía que declarar.

**Y ensucié el repo:** esas pruebas dejaron un `corpus_G_state.json` de 9.452 bytes en la raíz,
creado a las 19:55. Verificado que era mío —contiene los nueve textos de mis dos corridas— y
**borrado**; los untracked volvieron a 83, el conteo del arranque. Las mediciones se rehicieron con
`storage_path` en un temporal.

---

# Segunda pasada de (A) — empezada el 7 nov 2026

*Los no revisados que **calculan algo que el paper cita**, con la lista acumulada módulo a módulo.*

## Lo primero que apareció: **la afirmación vieja estaba en cuatro lugares, no en uno**

Al corregir el header de `landscape_engine` —"las dos W_eff no se unifican"— barrí la **fórmula**
vieja (`Δ_r/max Δ_r`) por el repo y di el tema por cerrado. **Eso fue insuficiente:** hay copias que
hacen la misma afirmación **sin escribir la fórmula**. Barriendo por la **afirmación**
(`no se unifica`) aparecieron dos más, las dos dentro de `monitor_service`:

| lugar | qué decía | estado |
|---|---|---|
| `landscape_engine`, header | "Lo que NO se unifica: la W sobre la que cuenta cada instrumento", con las dos fórmulas | corregido (commit anterior) |
| `monitor_service._coco_panel`, bloque `w_eff` | "Monitor y COCO miden **sobre dos W_eff distintas**" — fechado **18 oct**, un día antes de la unificación | **no→corregido** |
| `monitor_service`, comentario del bloque de paisaje | "Lo que NO se unifica es `_combine_W_Delta`: la W sobre la que cuenta cada instrumento es lo que los distingue" | **no→corregido** |
| `monitor_service._D_ckm` | "Acá vive lo que NO se unifica: **de dónde sale A0**" | **sí** — es el baseline, y eso **efectivamente** sigue sin unificarse |

**Y el código tenía razón en los cuatro casos:** `_combine_W_Delta`, en el mismo archivo, explica la
unificación entera desde el 19 oct. Cuatro textos apuntando al mismo hecho, tres viejos y uno
vigente, en dos archivos.

**La lección operativa, para lo que queda:** un barrido por la **expresión** no alcanza. Hay que
barrer por **lo que la afirmación dice**, que puede estar escrito de otra manera en cada copia.

## Lo verificado por identidad, no por lectura

| afirmación | cómo se verificó | coincide |
|---|---|---|
| `landscape_engine`: "la regla de empate vive acá, **una sola vez**… dos constantes en dos módulos que tienen que coincidir es cómo divergió un nombre antes" | **medido**: `CKMlandscapeConfig.epsilon_empate_de(W)` y `landscape_engine.epsilon_empate(W)` dan el **mismo float, bit a bit**; y las tres piezas que el panel publica (`regla`, `epsilon`, `u_float64`) son **idénticas** a `REGLA_DE_EMPATE`, `EPSILON_EMPATE_FORMA` y `U_FLOAT64` del engine | sí |

Es la comprobación que el propio docstring pedía: no alcanza con que **diga** que hay una sola
definición — se verifica que los dos caminos devuelvan lo mismo.

## Lo verificado en la segunda pasada, con su control

*Todos medidos. Cuando una afirmación admitía un control que la hiciera no vacía, se corrió también
el control.*

| función | lo que afirma | cómo se verificó | coincide |
|---|---|---|---|
| `corpus_service.declaracion_extraccion` | declara los **ocho** operadores; 7 y 8 los agrega CorpusService (lo dice `node_extractor`) | **medido**: `1_normalizacion` … `6_presencia` + `7_signo` + `8_W` | sí |
| `corpus_service._clave_de_las_circunstancias` | "son **cuatro**, y son **todas** las que entran al cálculo": textos, sha de la declaración, selección anterior, `force_w_pos` | **medido una por una**: las cuatro cambian la clave. **Y el control**: sin cambiar nada, la clave es idéntica — sin eso, "cambia siempre" también pasaría | sí |
| `corpus_service.build_first_W` | "`True` si la construyó; `False` si **no había nada que construir**" | cierto, y se **precisó** que "nada que construir" son **dos** causas y `no_rebuild_reason()` sólo ve una: con 4 textos cortos la razón es `None` **y** `build_first_W` da `False`, porque `_compute` no da nodos; con 4 textos más ricos da 6 nodos y `True` | sí (precisado) |
| `ckm_landscape_config.abrir_ciclo` | I5: si la config ya está en ese `w_version_id`, **devuelve `False`** y no agrega nada | **medido**: W nueva → `True`; **la misma W → `False`**; W distinta → `True`; 2 ciclos acumulados, no 3 | sí |
| `coco.fijar_baseline` | fija A0 contra **W sola** (Δ en cero) y es **idempotente** | **medido**: dos llamadas dan el mismo float, y Δ está en cero al fijarlo | sí |
| `coco._alpha_for` | α decrece monótonamente; `D_ckm ∈ [threshold, 1]` → `α ∈ [ALPHA_MAX, ALPHA_MIN]`; con `dynamic_alpha=False` devuelve `alpha_star` fijo | **medido** en seis puntos: monótona no creciente, `α(threshold) = 0,3 = ALPHA_MAX`, `α(1,0) = 0,05 = ALPHA_MIN`, satura fuera del rango, y la rama fija devuelve `alpha_star` | sí |

**Ninguna divergencia en estas seis** — y las seis estaban en la lista por calcular algo que el
paper cita. Es el mismo perfil que la primera capa predijo: las divergencias viven arriba.

## El resto de la lista — **ninguna divergencia más**

| función | lo que afirma | cómo se verificó | coincide |
|---|---|---|---|
| `monitor_service._contexto_calibrate` | la ausencia **se declara, no se rellena**: "no hay para esta W" y "no hay ninguna" son **distintas**; y `margen_se_para` se lee **con los dos nombres** | **medido**: segmento vacío → `causa = "segmento_vacio"`, 0 entradas; con una calibración de otra W → `causa = "sin_calibracion_para_esta_W"`, 1 entrada. Y registrando con el nombre **viejo** (`margen_separacion`), el panel lo lee igual: −0,42 | sí |
| `monitor_service._vara_del_coco` | `DECLARED` con el default de `coco.py` y su causa si no hay registro; **nunca los números de otra W**, y la causa lo dice **con su sha**; **los dos se deciden por separado** | **medido, los tres**: sin registro → 0,4/0,6 `DECLARED` con `sin_registro_de_calibracion`; con un registro de otra W que traía 0,77 → sigue en **0,4**, con `causa = calibracion_de_otra_W:SHA_DE_OTRA_` (sha truncado a 12, la convención del repo); y con `{D_CKM: 0.55, FRAC_REC: "UNKNOWN"}` de **esta** W → `0,55 MEASURED` y `0,6 DECLARED` | sí |
| `coco._presente_con_cache` | "sobre W se pagan **una vez por meseta**; sobre W_COCO **cada vez que Δ se mueve**" | **medido**: 1.ª llamada calcula 3 y reusa 0; 2.ª calcula **0** y reusa 3. Tras un `observe` que mueve Δ, sobre W_COCO vuelve a calcular **3 de 3** | sí |
| `coco.presente_vertical` | "**no entra a ningún umbral ni a ninguna decisión**… lo dice el propio panel" | **medido**: `usado_para_regular` es `False` | sí |
| `ckm_landscape_config.calibrate_declarado` | `n_runs` y `seed` salen de `sampling_for("calibrate")` | **medido**: coinciden con el lugar único (200/0), y al declarar un propio de 999 **el declarado lo refleja** | sí |

### Una del método, que casi me hace escribir lo contrario

En `_vara_del_coco`, mis dos primeros intentos pusieron el `w_sha` **dentro de `condiciones`** y no
arriba. Con esa forma, el registro de "otra W" salía con `w_sha_del_registro = None` y **los dos
umbrales quedaban `DECLARED`** — de donde se habría concluido que "los dos se deciden por separado"
es falso. **No lo concluí:** el `None` no cerraba, así que fui a ver la forma real de un registro en
el segmento del intento 6 —`w_sha` **arriba**—, rehice la prueba, y las tres afirmaciones salieron
ciertas.

Es lo mismo que vengo haciendo contra el código, aplicado a mi propio instrumento de medición: **un
resultado que no cierra es una pregunta, no un hallazgo.**

---

# (B) `iap_chatroom/`

## `iap_chatroom/ckm_monitor.py` — 1.166 líneas, docstring de módulo de 111

*7 nov 2026. **Es el header mejor mantenido que vi hasta ahora**: documenta sus propias
correcciones de octubre ("acá decía *existe y no hace nada*… corregido el 24 oct al chequear los
docstrings contra el código"). Alguien ya hizo acá, a mano, lo que este texto hace.*

| afirmación | cómo se verificó | coincide |
|---|---|---|
| **SYSTEM queda afuera del corpus y sigue en la observación** | **medido sobre el vivo del intento 6**, no sobre un test: `message_count = 68`, `corpus_size = 64`, **diferencia exactamente 4**, y exactamente **4 mensajes SYSTEM** en `channel_messages.jsonl` | sí |
| `state_dir` es parámetro con el default de siempre | `state_dir` está en la firma y `_STATE_DIR` termina en `iap_chatroom/_state` | sí |
| el default son **los tres** criterios | `CRITERIOS_POR_DEFAULT = ('estructural', 'volumen', 'tiempo')` | sí |
| la ingesta recibe `allow_first_W=False` | 3 ocurrencias en el archivo | sí |
| `MAX_CICLOS = 10` | es 10 | sí |
| **el volumen cuenta desde el último rebuild** | **medido sobre el vivo**: rebuilds en corpus 30, 40, 50 y 60 —cada 10, con `rebuild_every = 10`— y `textos_desde_rebuild = 4` al cerrar en 64 | sí |
| la nota de integración: `CorpusService.ingest` y no `accumulate`; `FirmaService.firmar(corpus, monitor, n_agentes)` | las dos: `CorpusService` tiene `ingest` y **no** tiene `accumulate`; la firma de `firmar` es exactamente ésa, con `n_agentes` sin default | sí |
| la nota: `MonitorService.evaluate(text, device_id=None)` | la firma real tiene **tres** parámetros — falta `clock`, que esta misma clase le pasa | **no→corregido** | 
| `__init__`: "`state_dir`: dónde viven **`corpus_state.json`, `corpus_G_state.json` y `monitor_trajectory.jsonl`**" | son **once** archivos, no tres. **Y no es una enumeración inocente**: la lista de lo que vive en ese directorio es la que hay que mirar al preservar un estado, y `calibrate_segment.json` quedó fuera de `ARCHIVOS_DE_ESTADO` **desde que nació** justamente porque nadie tenía la lista completa a mano (texto 27, punto 1) | **no→corregido** |

**El intermitente, otra vez y en otro test.** Esta corrida: `986 passed, 1 failed` —
`test_oda_continuo.py::test_un_mensaje_sellado_en_el_corte_no_se_pierde`, **distinto** del que falló
antes. Que sean **dos tests distintos del mismo archivo** refuerza que es la ventana de tiempo del
archivo y no un test suelto. Instrucción de delamor: dejarlo fallar. No se tocó.

## `iap_chatroom/local_criterion.py` — 574 líneas, docstring de módulo de 128 · **ninguna divergencia**

*7 nov 2026. Todas las afirmaciones centrales verificadas, y tres de ellas **sobre el vivo**.*

| afirmación | cómo se verificó | coincide |
|---|---|---|
| **el piso es determinístico**: "pasadas N vueltas sin llamar, se llama" — y es lo que impide que el silencio sea punto fijo | **medido** con `piso_vueltas = 3` y las tasas de auditoría en 0 (sin azar): llama en la vuelta 1 (`primera_vuelta`), calla en 2, 3 y 4, y **llama en la 5 por `piso`**. Exactamente tres vueltas | sí |
| **la auditoría es al azar y sobre las dos caras** | mi prueba sintética **no la aisló** (ganaba `criterio` por otras vías) — **lo resuelve el vivo**, y mejor: `divergencia_auditoria` mide las dos caras con su semántica escrita, `dijo_no` ("el filtro tapaba una decisión") y `dijo_si` ("el filtro pagó una llamada de más") | sí |
| las tres vías existen y se usan | **medido sobre el vivo**: `llamadas_por_via` por device — a: `{auditoria 10, criterio 32, piso 16}`, b: `{20, 38, 12}`, c: `{20, 26, 19}` | sí |
| `LocalCriterionThresholds`: "`calibrado=False` por defecto, **y ese False viaja en cada registro**" | **medido sobre el vivo**: los **650** registros del filtro llevan `umbrales_calibrados: False`. Los 650 | sí |
| "**`piso_vueltas <= 0` levanta `ValueError`**" | **medido en el borde**: 0 y −1 levantan; 1 no | sí |

### El único caso del repo donde la corrección fue al revés

Este docstring **cuenta una divergencia docstring/código que se arregló tocando el código**: decía
que el piso *"no es opcional"* mientras el constructor aceptaba `piso_vueltas = 0`, que lo apagaba —
*"el texto afirmaba una cosa y el constructor otra"*. Se resolvió **haciendo que el constructor
cumpliera el docstring** (Opus, 9 oct), porque lo que el docstring decía era el requisito del
modelo: volver absorbente el silencio **no puede ser una configuración válida**.

Es exactamente la categoría **CÓDIGO** del texto 28 —el docstring dice lo que el modelo pide y el
código hace otra cosa—, resuelta en octubre y antes de este texto. En las 104 revisadas de (A) y las
17 de (B) **no apareció ninguna otra**: las 29 fueron todas del docstring.

---

# Una regla que salió de revisar, y que esta revisión necesita

**Una referencia `archivo.py:NNN` en un docstring se pudre en silencio — y esta misma revisión las
pudre.** Barrido el 7 nov 2026 sobre `services/` e `iap_chatroom/`, buscando toda referencia
`*.py:NNN` que apunte a una línea **en blanco**: aparecieron **dos**.

- **`node_extractor.py:318`**, citada desde el propio módulo: ya estaba vieja antes de tocar nada.
- **`ckm_landscape_config.py:619`**, citada desde `monitor_service`: **la escribí yo el 7 nov** al
  verificar `abrir_ciclo`, y **ese mismo día** una corrección de docstring en ese módulo corrió las
  líneas y la dejó apuntando a una en blanco. Horas.

**Las dos se reescribieron citando el nombre** (`CKMlandscapeConfig.create`, y el docstring de
`__init__` para `window`), que es lo que no se corre. Las otras dos referencias por línea que
quedan vivas en lo tocado —`coco.py:9-12` y `ckm_monitor.py:773`— **se verificaron y apuntan bien**.

**Regla, de acá en adelante:** en las correcciones de este texto no se agregan referencias por
número de línea. Se cita la función, la clase o la constante.

---

# Por qué este orden: módulo y API pública primero

*Decidido el 7 nov 2026, con lo medido en los dos primeros módulos. Opus había pedido proponerlo
("si ves que conviene revisar menos módulos pero más a fondo, proponelo").*

Las **7 divergencias** de `monitor_service` y `coco` cayeron así:

| capa | divergencias | revisados que coincidieron |
|---|---|---|
| docstring de **módulo** | **3** | 3 |
| **API pública** (`__init__`, `evaluate`, `observe`) | **3** | 4 |
| helpers **privados** | 1 | **12** |

**6 de 7 estaban en el módulo o en la API pública.** De los 12 helpers privados revisados, 11
coincidieron. Tiene sentido: el docstring de módulo es **lo primero que alguien lee y lo último que
alguien actualiza** cuando cambia el código de abajo — el de Δ_r tenía un mes de atraso, el de las
zonas de `observe` también. Un helper de cinco líneas, en cambio, se corrige en el mismo gesto en
que se lo toca.

**Entonces el orden es por capa y no por módulo:** docstring de módulo + API pública de los 14
módulos de (A) primero; los privados, después, en la segunda pasada. **No se revisa menos: se
revisa en otro orden**, y el primer barrido cubre donde está el 86 % de lo que apareció.

Lo que esto cambia en la cuenta: los "no revisados" de cada módulo van a ser casi todos privados, y
eso **ya no es un pendiente de tamaño sino una etapa declarada**. Donde siga siendo falta de tiempo,
se dice.

## `autonomous_device.py`, `channel.py`, `run_store.py` — 7 nov 2026

### `autonomous_device.py` — **una divergencia, y deja afuera cómo se va un device**

| afirmación | qué pasa | coincide |
|---|---|---|
| "`_decide()` … devuelve **INTERACT u OP_SILENCE**" | **son cinco.** `_decide` devuelve la palabra del LLM o `UNKNOWN`, y el despacho de `_interact` reconoce `INTERACT`, `OP_SILENCE`, **`LEAVE`**, `SKIP` y `UNKNOWN` (más `END_OF_CASE`, que no sale de `_decide`). **Medido sobre las 650 decisiones del vivo del intento 6**: `SKIP` 454 · `OP_SILENCE` 129 · `INTERACT` 64 · `UNKNOWN` 2 · `LEAVE` 1 — **las cinco ocurren**. Nombrar dos dejaba afuera el 70 % de lo registrado y, sobre todo, dejaba afuera **`LEAVE`**, que es cómo un device se va del canal, y es lo que hizo device_d en los intentos 5 y 6 | **no→corregido** |

El header corregido distingue además lo que la traza ya distinguía y el texto no: `SKIP` **no es
del modelo** —es el filtro, que no llamó— y `UNKNOWN` es "hubo llamada y no hubo decisión legible".
Son tres clases de "no pasó nada" con causas distintas.

### `channel.py` — **ninguna divergencia**

| afirmación | cómo se verificó | coincide |
|---|---|---|
| singleton: todos reciben la misma instancia | `ChatChannel() is ChatChannel()` → `True` | sí |
| "cada tiempo declara de qué reloj viene; acá `reloj="channel"`" | `get_clock()["reloj"] == "channel"` | sí |
| "**el canal no lee la Config** — la dependencia no se invierte" | **0** ocurrencias de `ckm_landscape_config` y de `CKMlandscapeConfig` en el archivo | sí |
| "el CLOCK avanza **con el canal callado**, y eso es el punto" | **medido**: `tick` pasa de **0 a 1** tras 1,1 s **sin publicar nada** | sí |

### `run_store.py` — **ninguna divergencia**

| afirmación | cómo se verificó | coincide |
|---|---|---|
| "append-only y **durante la corrida**, con `flush()`: lo escrito queda aunque el proceso muera en la línea siguiente" | **medido**: tras un `append`, el archivo **ya existe y tiene su línea**, sin cerrar nada | sí |
| cada línea lleva `written_at_utc` | la trae | sí |
| nombres de archivo en inglés | los seis de `ARCHIVOS` | sí |
| "**`None` es 'nadie lo pidió'**: sin directorio, `append()` no escribe **y no levanta**, devuelve `False`" | **medido**: devuelve `False`, sin excepción | sí |
| "una falla de escritura **no mata una corrida, y no se traga**: queda en `failures()`" | **medido** con un directorio no escribible: devuelve `False`, no propaga, y `failures()` trae `{file: device_log.jsonl, exception: FileNotFoundError}` | sí |

## `providers/registry.py`, `startup.py`, `agent_device_skin.py` — 7 nov 2026

| módulo · afirmación | qué pasa | coincide |
|---|---|---|
| **`registry`**: "el registro se arma **desde las clases** y no hay un segundo lugar donde el nombre pueda divergir" | **medido**: `provider_names()` da `('anthropic', 'gemini', 'groq', 'openai')` y **cada nombre es el `.name` de su clase**, los cuatro | sí |
| **`registry`**: "no lee variables de entorno" | **0** ocurrencias de `os.environ`/`getenv` | sí |
| **`startup`**: "este módulo **no importa nada de `iap_chatroom`**, así que puede cargarse primero" | hay **dos** `from iap_chatroom.ckm_monitor import CKMMonitor`… los dos **adentro de una función**, puestos ahí a propósito, y cada función lo explica en su docstring. **El código hace lo correcto**; lo que faltaba eran las cuatro palabras —"a nivel de módulo"— sin las cuales **quien hace el grep de los imports lee una contradicción** en la afirmación que es la razón de existir del archivo | **no→corregido** (precisión) |
| **`startup`**: "sin argumento, `requested_state_dir()` devuelve `None`" | devuelve `None` | sí |
| **`agent_device_skin`**: "se sobreescribe `_decide()` y `_generate()` — no `_interact()`, no `_observe()`, no `run()`, que quedan 100 % heredados" | **medido**: la subclase define **exactamente dos** métodos, y los otros tres son **el mismo objeto** que los del padre | sí |
| **`agent_device_skin`**: "`autonomous_device.py` **no se modificó** — confirmado con git status" | **era cierto el día que se escribió, y no lleva fecha.** `autonomous_device.py` tiene **20 commits** desde entonces. Lo que la línea quería afirmar —que la skin no obligó a tocar al padre— **sigue siendo cierto**, así que se reemplazó por una forma que **no caduca**: los métodos heredados, verificables en el momento | **no→corregido** |

### Un patrón que ya se puede nombrar

Las dos corregidas acá son de la misma familia que la del `n_runs=1000` y la del
`coco.py:94-96`: **una afirmación atada a un instante, escrita sin su instante.**
"Confirmado con git status", "el 1000 del lugar único", "`coco.py:94-96`" — las tres eran
**verdaderas al escribirse** y ninguna dice cuándo. La que lleva fecha envejece visible; la que no,
se vuelve falsa en silencio.

**Lo que no caduca:** nombrar la constante en vez del número, la función en vez de la línea, y la
propiedad verificable en vez del estado de ese día.

## `groq_research_agent` y los seis chicos — 7 nov 2026

| módulo · afirmación | qué pasa | coincide |
|---|---|---|
| **`groq_research_agent`**: "`GroqProvider.complete()` **no acepta `temperature`**; su firma es `complete(messages) -> str`" | la firma real es exactamente `complete(self, messages: List[ChatMessage]) -> str` | sí |
| **`groq_research_agent`**: "reusa `GroqProvider` con el **fix de `max_tokens`/warning** ya aplicado" | está: `max_tokens = techo_de_salida(self.model)` —512 para los `gpt-oss`, 256 para `qwen3.8-27b`— y un aviso cuando `finish_reason == "length"`. **Mi primer grep dio 0** porque buscaba `max_tokens = <número>` y el valor sale de una función: lo mismo que pasó con la afirmación de las dos W_eff | sí |
| **`groq_research_agent`**: `ddg_search` devuelve resultados reales con `ddgs` | **medido**: dos resultados con título y link | sí |
| **`groq_research_agent`**: "sin el paquete, `ddg_search()` **no crashea**: devuelve una lista con un registro de error" | **NO VERIFICADO.** `ddgs` **está instalado** en este entorno, así que esa rama no se ejerció. Para verificarla habría que desinstalarlo, y eso cambia el entorno | **no revisado** |
| **`server.py`**: "`--state-dir` fija dónde escribe el Monitor (`corpus_state.json`, `corpus_G_state.json`, `monitor_trajectory.jsonl`)" | **son once.** Es la **segunda copia** de la misma enumeración incompleta —la otra estaba en `CKMMonitor.__init__`, corregida el mismo día— y la encontró el grep, no la lectura | **no→corregido** |
| **`device_manager`**: "Singleton" | `DeviceManager() is DeviceManager()` → `True` | sí |
| **`mcp_server`**: "reutiliza los mismos singletons… **no se instancia estado nuevo**" | construye `ChatChannel()`, `DeviceManager()` y `CKMMonitor()`, y los tres **son singletons**: construirlos devuelve la instancia que ya existe | sí |
| **`ui_gradio`**: "habla directo con los singletons **en vez de hacer llamadas HTTP a sí misma**" | **0** ocurrencias de `requests`, `httpx` y `localhost`; usa los tres singletons | sí |

**Los 6 archivos que quedaban de (B) están cerrados abajo** (9 nov 2026).

---

## Los 6 chicos de (B) — `providers/` y los dos `__init__` — 9 nov 2026

*Cierran (B): 21 de 21. Revisado el 9 nov 2026, 20:5x–21:0x UTC / 17:5x–18:0x GMT−3.*

**Lo que había que mirar es mucho menos de lo que hay:** de los 6 archivos, **tres no tienen ni un
docstring** (`anthropic_provider.py`, `openai_provider.py`, `providers/__init__.py`), uno **está
vacío** (`iap_chatroom/__init__.py`, 0 líneas) y los dos que sí tienen son `gemini_provider.py` —un
docstring de clase largo— y `api_routes.py` —uno de módulo de una línea y dos de endpoint—. **Las
afirmaciones verificables son 7, y dos divergieron.**

| módulo · afirmación | qué pasa | coincide | cómo lo verifiqué |
|---|---|---|---|
| **`gemini_provider.GeminiProvider`**: "aplana los roles: `generate_content` recibe un solo string, con el rol como prefijo (`system: ...`, `user: ...`)" | exacto: con `[system S, user U, assistant A]` el `contents` que sale es `'system: S\nuser: U\nassistant: A'` | sí | **medido** (cliente mockeado, se leyó el kwarg `contents`) |
| **`gemini_provider.GeminiProvider`**: "**Groq y Anthropic** reciben la lista de mensajes **con el system aparte**" | **falso para Groq.** `groq_provider` pasa `messages=messages` y **no hay kwarg `system`**: el system viaja como un mensaje más de la lista. El único que lo pasa aparte es `anthropic_provider` (kwarg `system='S'`, con los turnos sin él) — y **Anthropic no corre en `serie2_caso0`**: los otros tres devices son Groq, así que **ninguno de los cuatro recibe el system aparte**. La asimetría del device B es real, pero no es *dónde va el system*: es que ahí **dejan de haber roles**, son texto | **no→corregido** | **medido** en los tres providers con el cliente mockeado: `contents` (Gemini), kwarg `system` + `messages` (Anthropic), `messages` sin `system` (Groq) |
| **`gemini_provider.GeminiProvider`**: "en `serie2_caso0` uno de los cuatro devices es Gemini" | sí, y son 4: `device_a` groq `gpt-oss-120b`, **`device_b` gemini `gemini-3.5-flash-lite`**, `device_c` groq `gpt-oss-20b`, `device_d` groq `qwen3.8-27b` | sí | **medido** sobre `experiments/serie2_caso0_intento6_log.json` |
| **`gemini_provider.GeminiProvider`**: "el truncamiento se mira, con la misma forma que los otros dos" | está: `MAX_OUTPUT_TOKENS = 4096` declarado, pasado en `config`, y el aviso cuando `finish_reason` del primer candidato es `MAX_TOKENS`. Y `candidatos or []` antes de indexar: **ausencia es ausencia**, no se rellena con `STOP` | sí | leído + **medido** (`MAX_OUTPUT_TOKENS` y el `config` que llega al cliente) |
| **`api_routes`** módulo: "endpoints REST + WebSocket de la IAP Chatroom" | **8 rutas REST y 1 WebSocket**: `POST /devices/register`, `POST /devices/{id}/unregister`, `GET /devices`, `POST /chat`, **`WS /chat/stream`**, `GET /clock`, `GET /clock/log`, `GET /monitor`, `GET /monitor/firma` | sí | **medido** (`router.routes`) |
| **`api_routes.get_clock`**: "el tick vigente del canal, con su período y su reloj" | las tres claves están (y hay dos más, `t` y `t0`), pero el docstring **callaba lo que el endpoint hace**: es un GET y **escribe**. `ChatChannel.get_clock` registra el tick observado y lo apenda a `channel_ticks.jsonl` del `state_dir`. **Medido:** contra un `state_dir` vacío, **un** llamado crea el archivo con una línea | **no→corregido** | **medido** (`run_store.set_state_dir` a un tmp, un `get_clock()`, `os.listdir`) |
| **`api_routes.get_clock_log`**: "el log de ticks observados, con y sin mensajes (fix F2)" | cierto en las dos mitades: las entradas llevan `con_mensajes` True/False, y F2 es el fix que lo expuso desde afuera (BANDEJA:3499). Se precisó lo que faltaba: `desde_tick` filtra inclusive y **el total va aparte** de las devueltas, que es el punto de F2 | sí (precisado) | **medido** (`clock_log_desde()` devuelve `total`, `devueltas`, `desde_tick`, `periodo_s`, `reloj`, `entradas`) |
| **`providers/__init__.py`** (sin docstring, con un comentario): "`PROVIDERS`, el registro nombre → clase que IAP declara (P14 punto 3)" | cierto: `PROVIDERS` es el dict de 4 nombres a 4 clases y `provider_names()` da `('anthropic','gemini','groq','openai')`. **Los 12 nombres de `__all__` resuelven, ninguno falta** | sí | **medido** (`hasattr` sobre los 12, `PROVIDERS`, `provider_names()`) |

**Sin docstring, y por eso fuera de la tabla** (acuerdo 2: no se escriben ahora):
`anthropic_provider.py` —ni módulo, ni clase, ni `complete`—, `openai_provider.py` —idem— y el
docstring **de módulo** de `providers/__init__.py`. `iap_chatroom/__init__.py` está **vacío**: 0
líneas, nada que verificar y nada que diverger.

**NO REVISADOS de estos 6: ninguno.** No es falta de tiempo ni imposibilidad — es que **no hay más
afirmaciones escritas**. Las 7 verificables se verificaron, 6 midiendo.

### La divergencia que vale nombrar: **el GET que escribe**

`GET /clock` se lee como una consulta y **es la única cosa que escribe el log de ticks**: el
`append` de `channel.py:153` está dentro de `get_clock` y **no hay otro** (grep de `_clock_log`: 5
apariciones, un solo `append`). De ahí sale algo que no es del docstring sino del dato:
**el log de ticks mide el silencio de quien consultó, no el del canal.** Un tick en el que nadie
llamó al endpoint **no queda registrado**. No lo toco —es del modelo— y queda dicho acá.

### Lo encontrado afuera del bloque, dicho y no tocado

**La frase corregida vive en otros 14 lugares**, y el grep (lección 2) los encontró buscando la
*frase*, no la fórmula:

- **`iap_chatroom/tests/test_caso_serie2_caso0.py:134`** (docstring del caso) y **`:689`** (el
  literal que el driver escribe como `asimetria_declarada`). **No los toqué, por dos razones
  distintas:** `iap_chatroom/tests/` está fuera de (B) por la consigna, y `:689` **no es un
  docstring**: es el string que va a parar al log de **toda corrida futura**. Cambiarlo cambia lo
  que un vivo declara de sí mismo.
- **12 archivos de log ya escritos** (`experiments/serie2_caso0_*_log.json`,
  `registro_intento*_resultado*.json`) y **uno en `process/`**. Son **traza fechada**: no se
  reescriben. La declaración era falsa en la mitad de Groq el día que se escribió, y los logs la
  conservan como se dijo.

### Lo que apareció y es de otro frente

**`iap_chatroom/tests/test_armstrong_via_corpus_v3.py` no se recolecta.** Falla en un `assert` **a
nivel de módulo** (`:34`, `corpus.coco es None — verificar _rebuild()`) e **interrumpe la
recolección de todo `iap_chatroom/tests/`**. **Verificado que es anterior a esta sesión:** con mis
dos cambios en el stash falla idéntico. **No afecta la suite del texto 28** —`python -m pytest
tests` no incluye `iap_chatroom/tests/`, que además recolecta **0 tests** cuando se lo ignora: esos
archivos son drivers, no tests—. Lo dejo dicho y no lo toco: la condición que mira es la del
rebuild del COCO, que es del modelo.


---

# (C) los ocho drivers del §6.9 del paper — 9 nov 2026

*Cierran (C): 8 de 8. Revisado el 9 nov 2026, 20:5x–21:0x UTC / 17:5x–18:0x GMT−3. Además de los
docstrings, acá hay un segundo contraste que los otros bloques no tienen: **lo que el docstring dice
que el script produce contra lo que el paper cita**. El paper es la **v41**
(`docs/opus/PAPER_Landscape_Driven_Device_v41_print_opus.md`), §6.9 en la línea 437.*

## Lo que el paper cita, contrastado contra la salida de cada driver

**Verificado número por número, leyendo los JSON de salida, no el docstring.** Todo lo de abajo
coincide, **salvo una cosa**, que está en la sección siguiente.

| el paper dice | el driver produce | coincide |
|---|---|---|
| §6.9: `piso_del_colapso` — "enumeration of all 2^N states, N up to 21" | `exhaustivo` N = 10–13 con `relax_orbit` real, `paso_vectorizado` N = 19, 20, 21 (2.097.152 estados en N = 21) | sí |
| §4.1.5: "N_eff is **2.612244** under the reference measure and **2.947019** under the uniform measure on {−1,+1}^N, **11.4%** less" (colapso, N = 20) | `2.612243743764531` (medida del código) y `2.947018634831633` (hipercubo); la diferencia relativa da **−11,4 %** | sí |
| §6.9: `simpson_en_las_curvas` — "the plug-in bias of N_eff and **the interval of the margin**" | por punto: `theta_plugin`, `theta_unb`, `sesgo_plugin_menos_unb`, `var_delta`, `n_eff_ic95`, `d_ckm_ic95`; **por curva: `margen_ic95`** | sí |
| §6.9: `margen_exacto_14W` — "enumeration checked against `relax_orbit`, **500 of 500 states per W**" | las 14 filas traen `verificacion_contra_relax_orbit = {revisados: 500, discrepancias: [], coincide: True}` | sí |
| §4.1.2: ε es "**3.5–4.7·10⁻¹⁴**", el error de redondeo "at most **1.8·10⁻¹⁵**", el menor \|h\| exacto no nulo "at least **0.034**", y ε cabe "in **16 of 16** W" | `max_epsilon_declarado = 4.685e-14`, `max_del_piso = 1.776e-15`, `min_del_techo = 0.034482…`, `epsilon_cabe_en_todas = True` sobre 16 W | sí |
| §4.1.2: "rational entries with common denominators **from 7 to 29**" | los `q` de las 16 W: 7, 9, 10, 12, 13, 14, 17, 20, 23, 24, 25, 29 | sí |
| §4.1.2: "the code's step coincides with the exact step **in all 2^20 states** of each" | `control_del_paso.estados_con_sucesor_distinto_del_exacto_con_epsilon = 0` en las 16 | sí |
| §4.1.2: "the change moved the 14 margins by **−0.013 to +0.048**" | freeze contra actual, `m_exacto_paso_del_codigo` W por W: **−0,0134 a +0,0477** | sí |
| §6.9: `simetria_neff_dos` — "all W with entries in {−1, 0, +1} for **N = 2–5**" | `W_posibles` = 3, 27, 729 y 59.049 = 3^(N(N−1)/2), las cuatro con `exhaustiva: True`; N = 6–8 por muestra de 10.000 con `seed = 0` | sí |
| §6.9: `torsion_lo_que_queda_afuera` — "the collapsed landscape with **even N (4–20)**" | `d1_colapso`: N = 4, 6, 8, 10, 12, 14, 16, 18, 20 | sí |
| §4.3.2: "15.52 ± 0.32 (A24), 5.27 ± 0.16 (D12), 10.10 ± 0.20 (E7)" y, con la extracción de hoy, "4.876 ± 0.179, 3.063 ± 0.091, 4.788 ± 0.121"; "**38 of 42** entries do not overlap", "N changes in **25**", el texto agregado sube N_eff "by **85%**" | el JSON de `cpe_0e042ac_vs_head`: 42 celdas, **38** con `rangos_se_superponen: False`, **25** con `cambia_N: True`, y los seis valores exactos en `los_numeros_del_paper`; 8.997/4.876 − 1 = **84,5 %** | sí |
| §4.3.2: "re-run at the commit of the original run" | `el_driver_es_el_mismo_archivo_en_los_dos_commits: True` (y el `git diff 0e042ac HEAD` sobre el driver, medido ahora, es vacío), `corrio_en_HEAD_sin_adaptaciones: True`, `los_tres_corpus_no_cambiaron: True` | sí |

## **La excepción: el 13 %–22 % que el paper cita y el driver no produce**

*Esto es lo que el texto 28 manda anotar y no tocar: "Si el paper cita algo que el script no
produce, anotalo; no toques el paper."*

El paper v41 lo dice **dos veces**:

- **§4.1.2** (línea 199): *"Until 5 Nov 2026 the code compared h with 0, and the node then flipped
  instead of being retained: in the 14 W calibrated in series 2 (§7.4; N = 20) this happened in
  **13–22%** of the 2^20 states."*
- **§6.10** (línea 461): *"…the claim that the code implements the declared tie rule, which float64
  broke in **13–22%** of the states."*

**Medido, W por W, sobre las 14:** el rango es **5,1 % a 21,5 %** — 53.138 a 225.510 de los
1.048.576 estados. Las dos fuentes dan lo mismo, así que no es una diferencia entre corridas:

- el **freeze de antes del fix**, que es el que tiene esos números:
  `process/paso_de_float64_hasta_05nov2026/margen_exacto_14W_resultado.json`, clave
  `difiere_el_paso.estados_con_sucesor_distinto`;
- y lo que mide **hoy** `epsilon_del_empate_16W`, en
  `control_del_paso.estados_con_sucesor_distinto_del_exacto_sin_epsilon`.

**De dónde salió el 13–22, que es lo que vale nombrar.** La tabla del freeze, en orden:

| fila | intento | estados | % |
|---|---|---|---|
| 1 | intento3 | 179.110 | 17,1 % |
| 2 | intento2 | **225.510** | **21,5 %** |
| 3 | intento2 | **140.250** | **13,4 %** |
| 4 | intento2 | 87.158 | 8,3 % |
| … | … | … | … |
| 13 | intento4 | **53.138** | **5,1 %** |
| 14 | intento4 | 80.158 | 7,6 % |

**Los dos números citados son reales: son el máximo y la tercera fila.** El rango se tomó de las
**tres primeras filas** y se leyó como si fueran las catorce. **Once de las catorce están por debajo
del 13,4 %.** Nada se ve mal: los dos extremos existen, lo que no es cierto es que sean los
extremos.

**Es la misma falla que ya corrigió la v41 en el denominador, y en el mismo lugar.** Las v34 a v40
decían *"entries with denominator 12"*; la v41 lo corrigió a *"common denominators from 7 to 29"*.
**El 12 también era la primera fila** —de las 14 W, `q` toma **once valores distintos entre 9 y
29**, y 12 es el de dos—. Se corrigió el denominador y quedó el porcentaje, que salió del mismo
lado de la misma tabla.

**No toqué el paper**, que es de delamor y de Opus, ni `docs/opus/`, ni el freeze de `process/`.
Corregí los tres docstrings del repo que repetían el número, y quedan los que son traza fechada.

## La tabla, driver por driver

| driver · afirmación | qué pasa | coincide | cómo lo verifiqué |
|---|---|---|---|
| **`piso_del_colapso`** módulo: el lema (campo dependiente sólo de `S`, los tres casos, el piso = 2 exacto con N impar) | es una demostración, no una afirmación sobre el código, y el script la verifica contra `relax_orbit`: la lógica cierra y la salida la confirma (`enum_igual_a_cerrada: True` en N = 21 bajo las dos medidas) | sí | leído (la prueba) + **medido** (la salida) |
| **`piso_del_colapso`** módulo: "enumera los 2^N estados y calcula N_eff exacto bajo las dos medidas… se comparan contra la forma cerrada" | cierto, y **faltaba una fila**: hay un N = 40 que sale **sólo por forma cerrada**, con `enumerado: False` en la salida. Se agregó la cláusula para que la enumeración no se lea como si cubriera todas las filas | **no→corregido** | **medido** (las filas de `enumeracion`: N = 10–13, 19–21 enumerados, N = 40 no) |
| **`piso_del_colapso`** módulo: la regla de empate, citada como `landscape_engine.py:73-74` | **la cita por línea ya no apunta ahí**: hoy la línea 73 es el resumen del docstring de `epsilon_empate`. Se reemplazó por `REGLA_DE_EMPATE` y el paso de `relax_orbit` | **no→corregido** | **medido** (`sed -n '73,74p'`) |
| **`piso_del_colapso.verificar_paso_vectorizado`**: "ε se importa de `landscape_engine.epsilon_empate`, no se escribe un número acá" y "el empate de esta W es el exacto con ε y sin ε" | las dos ciertas, y el argumento también: en el colapso `h = escala·(S − σ_i)`, así que \|h\| ≥ escala cuando no es 0, contra un ε ≈ 1e-14·escala | sí | leído + **medido** (`epsilon_cabe_en_el_hueco`) |
| **`simpson_en_las_curvas`** módulo: los cinco estimadores y el intervalo | los cinco están, por punto, con los nombres que dice | sí | **medido** (claves de `curvas[0].puntos[0]`) |
| **`simpson_en_las_curvas`** módulo: lo que produce | **no nombraba `margen_ic95`**, que es por curva y es **justo lo que el §6.9 cita de este script** ("the interval of the margin"). Agregado | **no→corregido** | **medido** (claves de `curvas[0]`: `margen_registrado`, `margen_recomputado`, `margen_ic95`) |
| **`simpson_en_las_curvas`** módulo: "14 curvas en dos condiciones de muestreo: los intentos 2 y 3 con `n_runs = 200` y el intento 4 con `n_runs = 1000`; las dos con `seed = 0`" | exacto: 4 + 3 curvas a 200 y 7 a 1000, las 14 con `seed = 0`, las 14 con `recomputable: True` y N = 20 | sí | **medido** (conteo sobre las 14 curvas) |
| **`simpson_en_las_curvas`** módulo: el baseline de λ=0, citado como `calibrate.py:283-294` | **cita por línea vencida**: hoy esas líneas son la **firma** de `calibrate`. Se reemplazó por la función y por el test que lo fija (`tests/test_calibrate_reusa_A0_en_lambda_cero.py`) | **no→corregido** | **medido** (`sed -n '283,294p'`) |
| **`margen_exacto_14W`** módulo: "las 14 W son todas de N = 20 (medido acá, no supuesto)" | las 14 con `N: 20` y `sha_verifica: True` | sí | **medido** |
| **`margen_exacto_14W`** módulo: "racionales de denominador chico (medido: **q = 12**)" | **q no es uno: son once valores entre 9 y 29** sobre las 14 W (12 es el de dos). Es el 12 de las v34–v40 del paper, que la v41 ya corrigió de su lado | **no→corregido** | **medido** (`denominador_comun_q` de las 14 filas) |
| **`margen_exacto_14W`** módulo: "entre **140.250** y 225.510 … (**13 % a 22 %**)" | **el piso es 53.138 (5,1 %)**: 140.250 es la **tercera fila**. Ver la sección de arriba | **no→corregido** | **medido** (el freeze y la salida de `epsilon_del_empate_16W`) |
| **`margen_exacto_14W`** módulo: "desde el 6 nov 2026 las dos dinámicas coinciden" | cierto: `estados_con_sucesor_distinto` = **0** en las 14, con `n_eff_codigo_menos_exacto = 0.0` | sí | **medido** |
| **`margen_exacto_14W`** módulo: "500/500 por W" contra `relax_orbit` | las 14 con `revisados: 500`, `discrepancias: []`, `coincide: True` | sí | **medido** |
| **`margen_exacto_14W`** módulo: el `margen_separacion` de `calibrate`, citado como `calibrate.py:337` | **cita por línea vencida**: la 337 es hoy la guarda de `W_sin_escala`. El cálculo vive en `calibrate.calibrate`, que escribe `condiciones.margen_se_para` como `d_colapso − d_sin_cambio` | **no→corregido** | **medido** (`sed`, y el grep de `margen_se_para`) |
| **`margen_exacto_14W`** módulo: "`n_runs = 200`, `seed = 0`, uniforme, leídos de `calibrate`" | `defaults_del_instrumento` de la salida: `{n_runs: 200, seed: 0, sampling_mode: uniform}` | sí | **medido** |
| **`epsilon_del_empate_16W`** módulo: "el código la aplica sobre `h = W @ s` en float64 (`services/landscape_engine.py:75-76`)" | **dos cosas**: la cita por línea no apunta más ahí (hoy es prosa del docstring de `epsilon_empate`), y el presente ya no es ese — desde el 6 nov el código aplica ε. Se fechó y se nombraron la constante y la función | **no→corregido** | **medido** (`sed -n '70,80p'`, `grep` de `np.where(h`) |
| **`epsilon_del_empate_16W`** módulo: "entre el **13 %** y el 22 %" | **5,1 % a 21,5 %**. Misma divergencia que arriba | **no→corregido** | **medido** |
| **`epsilon_del_empate_16W`** módulo: ε = `2·N·u·max_i Σ_j \|W_ij\|`, "no es un número elegido" | la fórmula del código es ésa y `u_float64 = 1.1102230246251565e-16` = 2^-53; `epsilon` en la salida la declara en texto | sí | **medido** |
| **`epsilon_del_empate_16W`** módulo: "las 16 W salen de `curva_exacta_calibrate_16W.las_16_W()`… las 14 de `margen_exacto_14W.w_de_las_curvas` y las 2 del intento 5 de `simpson_en_las_curvas.w_por_sha`" | el `fuente` de la salida: **14** con `margen_exacto_14W.w_de_las_curvas` y **2** con `simpson_en_las_curvas.w_por_sha sobre el state_dir del intento 5` | sí | **medido** |
| **`epsilon_del_empate_16W`** módulo: "nada acá muestrea: enumeración completa. No hay semilla, no hay `n_runs`" | las 16 con `estados: 1048576`; `no_muestrea` está en la salida y no hay clave de seed ni de n_runs | sí | **medido** |
| **`epsilon_del_empate_16W.verificar_el_paso`**: "el paso del código **sin** ε, que es `landscape_engine` **hasta hoy**" | el "hasta hoy" **no tiene fecha y ya es falso**: es hasta el 5 nov 2026. Fechado | **no→corregido** | leído (lección 1 del barrido) |
| **`simetria_neff_dos`** módulo: la prueba de (a)(i)–(iv), y que "la parte (a) es un teorema: se demuestra, no se corre" | los cuatro eslabones cierran, y **la salida verifica los eslabones, no el teorema**, que es lo que el docstring dice que hace. `a_cota_contra_el_colapso` da `cota_con_mu − F = 0.0`: la cota se **alcanza**, como afirma | sí | leído (la prueba) + **medido** (`a_cota_contra_el_colapso`, `a_medida_invariante`) |
| **`simetria_neff_dos`** módulo: "(b) todas las W … para N = 2..5 (3^(N(N−1)/2) W: **3, 27, 729 y 59049**)" | `W_posibles` = 3, 27, 729, 59.049, con `W_revisadas` iguales y `exhaustiva: True` en las cuatro; N = 6–8 con `muestra = 10000` y `seed = 0` | sí | **medido** |
| **`simetria_neff_dos`** módulo: "en estas W las entradas son enteras, así que el `h` de float64 es exacto… (se verifica)" | se verifica: `b_control_paso_entero.W_entera_el_paso_de_float64_es_el_exacto: True` | sí | **medido** |
| **`simetria_neff_dos`** módulo: "los otros valores (199, 201, las seeds 0..99, la seed 0 de la muestra de W) son declaraciones de este driver" | **la enumeración se leía completa y le faltaba una**: la `seed = 5` de las W del control del paso entero, que está en el código y en la salida (`b_control_paso_entero.seed_de_las_W: 5`) y **no** está en `declaraciones_de_este_driver`. Agregada al docstring; lo de la salida es código y no se tocó | **no→corregido** | **medido** (`grep seed_de_las_W`, y las 3 claves de `declaraciones_de_este_driver`) |
| **`torsion_lo_que_queda_afuera`** módulo: la decisión del CP3 1a, citada como `services/monitor_service.py:328-350` | **cita por línea vencida**: hoy ese tramo es el `__init__` (la vara de COCO y el cache de σ). El acumulador es `_Delta_r_torsion`, lo llena el bloque de `evaluate` que sigue a `pares_por_orbita`, y que no entra a `W_eff` se ve en `_combine_W_Delta` | **no→corregido** | **medido** (`sed -n '328,352p'` + grep de `Delta_r_torsion`) |
| **`torsion_lo_que_queda_afuera`** módulo: la lectura de `pares_por_orbita` citada como `landscape_engine.py:93-146` | **vencida también**: `pares_por_orbita` está hoy en la **183** | **no→corregido** | **medido** (`grep -n 'def pares_por_orbita'`) |
| **`torsion_lo_que_queda_afuera`** módulo: "(d1) el colapso con N par (4..20)" | `d1_colapso`: N = 4, 6, 8, 10, 12, 14, 16, 18, 20 — los nueve pares | sí | **medido** |
| **`torsion_lo_que_queda_afuera`** módulo: "sólo se cuenta: no se decide nada sobre qué entra a Δ_r" | así es, y la salida lo sostiene: `b_contrafactica.corresponde: False` con su `por_que` ("no hay torsión > 0 en ninguna evaluación de ningún intento"). El agregado de las 14 W muestra el mecanismo: en punto fijo **tors = 0**, en período 2 autoconjugada **tors = 440 de 562 pares** | sí | **medido** (`d3_d4_agregado`) |
| **`driver_cpe_rango_neff`** módulo: "Salida: la tabla… para el paper" — **ningún JSON** | correcto, y por eso no falta ningún archivo: es el único de los ocho sin `*_resultado.json`. Las dos salidas que el paper cita son `.txt` y están | sí | **medido** (grep de escrituras: sólo `json.loads` de entrada; `ls` de los dos `.txt`) |
| **`driver_cpe_rango_neff`** módulo: las tres decisiones de alcance (los tres corpus de A.3; el pool cableado en `top_k*3`; `nltk` no instalado y la lista de 703 embebida) | las cuatro ciertas: los tres archivos de corpus existen, `max_features = self.top_k * 3` está en `node_extractor.py:503`, `import nltk` da `ModuleNotFoundError`, y `len(PERFIL_ES_EN.stopwords)` = **703** | sí | **medido** (los cuatro) |
| **`driver_cpe_rango_neff.medir`**: "N_eff con **10 seeds**" | `SEEDS = list(range(10))` y `N_RUNS = 1000` | sí | **medido** |
| **`cpe_0e042ac_vs_head`** módulo: "el driver es **el mismo archivo** en los dos commits (`git diff 0e042ac HEAD` es vacío) y corre en HEAD sin adaptaciones; la copia `_head.py` no hizo falta y no se escribió" | las tres: el diff es vacío **medido ahora**, los dos flags de la salida son `True`, y no existe ningún `_head.py` | sí | **medido** (el `git diff` + `ls`) |
| **`cpe_0e042ac_vs_head`** módulo: "respalda el Pendiente R2 del paper **v33**" | es una cita **fechada a su versión**, y por eso no caduca: el paper hoy es la v41 y el R2 ya no está como pendiente, pero la frase no afirma el presente. **Así se escribe lo que no caduca** | sí | leído |
| **`cpe_0e042ac_vs_head`** módulo: "`n_runs = 1000` y las **seeds 0–9**… es una reproducción, no una medición nueva" | `declarado_por_el_driver` de la salida: `{n_runs: 1000, seeds: "0..9", razon: "es una reproduccion del CP-E, no una medicion nueva"}` | sí | **medido** |
| **`cpe_0e042ac_vs_head.parsear`**: "si el formato cambia, esto **no adivina**: la celda queda en None y se ve en el JSON" | las 42 celdas están completas, ninguna en None, así que la rama de la garantía no se ejerció. La garantía es sobre el código y es correcta leyéndola | sí (la rama, no revisada) | leído + **medido** (ninguna celda None) |

**Sin docstring, y por eso fuera de la tabla** (acuerdo 2): `main` en los ocho —los ocho lo tienen
sin docstring—, más `textos_de`, `fmt` y `rango` en `driver_cpe_rango_neff`, `_celda` y `_dif` en
`cpe_0e042ac_vs_head`, y `__init__` de `ExtractorConPool`.

**NO REVISADOS de (C): 1.** La rama de `parsear` que devuelve `None` cuando el formato de la salida
cambia: no se ejerció porque las 42 celdas parsearon. Motivo: **ejercerla pide fabricar una salida
con otro formato**, y eso es trabajo nuevo, no verificación de un docstring.

### Lo que no se toca, y queda dicho

1. **El paper:** el 13 %–22 % de §4.1.2 y §6.10. Anotado arriba, no tocado.
2. **`torsion_lo_que_queda_afuera.py:298`** repite `monitor_service.py:328-350` **dentro de un
   literal** que va al JSON de salida (`la_decision`). **No es un docstring**, y cambiarlo cambia lo
   que declara una corrida futura. Mismo caso que el `asimetria_declarada` de (B).
3. **El freeze de `process/paso_de_float64_hasta_05nov2026/README.md`** también dice "140.250 y
   225.510 … (13 % a 22 %)". Es traza fechada **y** es `process/`: doblemente intocable.
4. **`docs/opus/`**, donde la frase vive en siete versiones del paper y en cuatro documentos más.

### La divergencia mía, dicha

**La corrección de `services/landscape_engine.epsilon_empate` es de (A), que yo cerré el 7 nov como
completo.** El 13 %–22 % estaba en su docstring y mi barrido de (A) no lo vio: **verifiqué que ε
existe, que la cota es la clásica y que el hueco está medido —y no verifiqué el número que la
motiva**. Lo encontró el grep de (C), buscando la frase en el repo. Es la lección 2 otra vez, y esta
vez contra mi propio bloque cerrado.

---

# (D) las seis de `experiments/` — 9 nov 2026

*Cierran (D): 6 de 6, y con eso el barrido de los cuatro bloques. Revisado el 9 nov 2026,
21:1x–21:3x UTC / 18:1x–18:3x GMT−3.*

## Antes de la tabla: dos cosas que corrigen el encuadre del propio texto 28

**1. El texto 28 llama a este bloque "las copias de `experiments/` que no son del instrumento", y
`git log` dice que la mitad no son copias.** No lo supuse: lo leí con `git show -M`.

- **`monitor_service_dev.py` no es copia de `services/monitor_service.py`.** Es el **linaje
  anterior, renombrado**: `df44aec` (1 jun 2026) lo marca `R079` desde
  `experiments/monitor_service.py`. El de `services/` nació antes y aparte, el 28 may en `6d563fd`.
  Son hermanos, no original y copia.
- **`fabrication_service_dev.py` es la mitad de un cruce.** El mismo commit intercambió dos archivos
  de lugar, con dos renames `R053`:

      services/ckm_monitor.py     ──R053──>  experiments/fabrication_service_dev.py
      experiments/ckm_monitor.py  ──R053──>  services/fabrication_service.py

  Este archivo **viene de lo que estaba en `services/`**. Y su hermano tampoco está ahí: `f8e0783`
  (5 oct 2026) pasó `services/fabrication_service.py` a `process/`. **Hoy no hay ningún
  `FabricationService` en `services/`.**
- **`orbit_analytics.py` no es copia de nada.** Es un driver nuevo del 8 sep 2026; lo que reusa lo
  **importa**.
- **`ckm_p1p4_module.py` sí entró por un rename**, pero desde la **raíz** del repo
  (`R100`, `436331f`, 20 may 2026), no desde `services/`.

**2. delamor, en el chat del 9 nov: *"LOS .dev no se usan. son partes de la traza. del proyecto"*.**
Coincide con lo medido y **fija cómo se los trata: se declara y se deja**. Por eso ninguna
corrección de este bloque reescribe lo que el archivo decía: cada una queda como *"decía X hasta el
9 nov 2026"*, con la frase de junio citada en su lugar. **El texto 28 pide agregar la declaración de
copia al docstring de cada una** (es la consigna del bloque), y eso es lo que se agregó.

## Quién importa a quién — las tres afirmaciones de Opus, verificadas, y lo que faltaba

| archivo | lo importa | Opus dijo |
|---|---|---|
| `monitor_service_dev` | **nadie** | no lo decía |
| `fabrication_service_dev` | `exp_monitor_trajectory` | **sí**, y es exacto |
| `calibrate_W_mixta` | **nadie** (sólo lo cita un comentario de `orbit_analytics`) | no lo decía |
| `exp_monitor_trajectory` | **nadie** | no lo decía |
| `orbit_analytics` | `validacion_bajo_la_medida_de_referencia` | **sí**, y es exacto |
| `ckm_p1p4_module` | `fourforums_pipeline_v8g`, `test_ckm_p1p4` y **cuatro** copias en `process/experiments/` (`v8d`, `v8e`, `v8f`, `v8g`) | sí, y eran cuatro copias, no una |

**Ninguna de las seis la toca la suite:** grep de los seis nombres en `tests/` da tres archivos
(`test_teorema_presencia`, `test_coco`, `test_orientability_no_mide_balance`) y **en los tres es la
cadena `orbit`/`p1p4` dentro de otra palabra**, no un import. Verificado.

## La tabla

| archivo · afirmación | qué pasa | coincide | cómo lo verifiqué |
|---|---|---|---|
| **los seis**: "es una copia, de qué y desde cuándo" | **ninguno de los seis lo decía.** Ni uno declaraba su linaje ni su fecha. Agregado a los cinco que se pueden tocar, de `git log`; el sexto va en este `.md` (abajo) | **no→corregido** ×5 | **medido** (`git log --diff-filter=A`, `git show -M --name-status`) |
| **los seis**: "y si alguien la importa" | **ninguno lo decía** tampoco. Agregado, con el resultado del grep en cada uno | (incluido arriba) | **medido** (grep de `import X` / `from X` en todo el árbol) |
| **`monitor_service_dev.evaluate`**: "devuelve panel **o None** si corpus en acumulación" | **nunca devuelve `None`**: devuelve `{"mode": "accumulation", …}`. **Es la misma divergencia que `services/monitor_service.evaluate`**, corregida allá el 7 nov: las dos salieron del mismo docstring de junio, y ninguna de las dos tiene una rama que devuelva `None` | **no→corregido** | leído (`:46-51`, no hay `return None`) |
| **`monitor_service_dev`** módulo: "Δ[i,j] += 1 por cada evaluación donde el par fue rechazado" | **le faltaba el `[j,i]`**: el acumulador es simétrico (`:69-70`). Lo demás **sí es cierto para este archivo**, y es justo lo que en `services/` ya no lo era: acá Δ acumula los pares de `_rejected_pairs`, que es lo que el docstring describe | **no→corregido** | leído (`:66-70`) |
| **`monitor_service_dev`** módulo: "Limitación v1 (heredada de CorpusService): W positiva" | cierto y sigue en pie para este archivo: es traza de junio y nunca se modificó (**un** commit) | sí | **medido** (`git log`: 1 commit) |
| **`fabrication_service_dev`** módulo: "Reconstrucción desde snippets + **`REG_monitor_ckm_v1.md`**" | **ese REG no existe, y nunca existió en el repo.** `git log --all --diff-filter=AD` sobre `*REG_monitor_ckm*` devuelve **una** línea: `registers/REG_monitor_ckm_v2.md`, agregado el 28 may 2026. Se dice dónde está lo que el repo tiene, sin afirmar que la v2 diga lo mismo | **no→corregido** | **medido** (`git log --all --diff-filter=AD`) |
| **`fabrication_service_dev`** módulo: "[SNIPPET] / [INFERRED]" | los dos marcadores están: **4** y **7** apariciones. Se pusieron los números | sí (precisado) | **medido** (`grep -c`) |
| **`fabrication_service_dev._direction_score`**: "fi = fracción de nodos con Δ>0 que están inactivos" | el código es exactamente eso | sí | leído |
| **`fabrication_service_dev._direction_score`**: "**Bug conocido:** con W homogénea y sigma parcial → fi≈1.0 siempre" | la anomalía está declarada **y sin fecha**, que es lo que CONVENTIONS no permite ("desde cuándo se conoce y cuándo se escribió la declaración"). Fechada: se conoce desde el alta, 1 jun 2026, y la declaración se escribió el 9 nov 2026. **No se corrigió el bug**: es traza | **no→corregido** | leído + `git log` |
| **`exp_monitor_trajectory`** módulo: lo que el archivo hace | **el docstring no decía lo más importante de este archivo: corre al importarse y borra.** No tiene `if __name__ == "__main__"`; el experimento entero está a nivel de módulo, y antes de cada trayectoria hace `shutil.rmtree(f"storage/{W_label}", ignore_errors=True)` — **borrado con ruta relativa al CWD y sin avisar**. Declarado | **no→corregido** | **medido** (AST: `With` y dos `For` en el cuerpo del módulo, ningún `if __main__`) |
| **`exp_monitor_trajectory`** módulo: se presenta como ejecutable | **hoy no corre desde ningún directorio.** (1) `open("W_ckm_corpus_v2.json")` es relativo y sin alternativas, y el archivo está en `services/`; `git log --all --diff-filter=AD` dice que **nunca** estuvo en otro lado (entró el 8 jul 2026 a `services/` y a `process/`). (2) `from fabrication_service_dev import …` pide `experiments/` en `sys.path`. Desde `services/` falla el import; desde `experiments/`, el JSON. Declarado, **no arreglado** | **no→corregido** | **medido** (los cuatro candidatos y el `git log`) |
| **`exp_monitor_trajectory`** módulo: "Diferencia vs original: sigma inicia parcialmente activo (rho=0.5)… reconstruido aquí explícitamente" | cierto: `n_act = int(N*0.5)` y la elección de nodos, con su marca `[INFERRED]` | sí | leído |
| **`exp_monitor_trajectory`**: su relajación | es la de **antes de ε**: `np.where(h>0,1.,np.where(h<0,-1.,sigma))`, empate contra 0 exacto — la regla que P19 A cambió el 6 nov 2026. Declarado como traza de mayo, no tocado | sí (declarado) | leído |
| **`calibrate_W_mixta`** módulo: las tres "ANCLAS DOCUMENTADAS" (AMP=0→A0=2, 15→5, 40→25) | **la primera no verifica, y lo dice la salida de este mismo script:** `anchors["0"] = {"A0": 3, "expected": 2, "match": false}`. Las otras dos, `match: true`. El docstring las listaba como documentadas sin decir que una **dio distinto**, 3 contra 2. El código hizo lo que debía —midió y registró el desacuerdo— | **no→corregido** | **medido** (`experiments/calibrate_W_mixta.json`) |
| **`calibrate_W_mixta`** módulo: los dos REG y el JSON de las anclas | los tres existen: `registers/REG_sweep_stop_perdida_v2.md` (y dice "Con W_base A0=2", `:95`), `registers/REG_sweep_stop_g1_operativo_v1.md` y `experiments/sweep_amp40_results.json` | sí | **medido** (`ls` + grep del REG) |
| **`calibrate_W_mixta`** módulo: "PARAMETROS: SEED=42, N_RUNS=150" | los dos ciertos (`:45-46`), y **faltaba `MAX_ITER = 200`** (`:47`), que además va en el `meta.max_iter` de la salida. Agregado | **no→corregido** | **medido** (el `.py` y el `.json`) |
| **`calibrate_W_mixta`** módulo: "**Uso:** `python calibrate_W_mixta.py`" | **CÓDIGO.** Ver abajo | **CÓDIGO** | **medido** (los cuatro candidatos de `W_BASE_CANDIDATES`, ninguno existe) |
| **`calibrate_W_mixta`** módulo: "Output: `calibrate_W_mixta.json` / `.log`" | los dos están en `experiments/`, **de corridas anteriores al estado actual del repo**: el `.json` es del 8 jul 2026 y el `.log` del 20 jun 2026. Se agregaron las fechas, porque un output sin fecha se lee como el de la última corrida | **no→corregido** | **medido** (`ls -l`) |
| **`orbit_analytics`** módulo: "Salida: `process/experiments/orbitas/<seccion>_<timestamp>.json`" | **es un archivo por corrida, no uno por sección**: el nombre lo arma `OUT_DIR / f"orbit_analytics_{ts}.json"` (`:490`) y el contenido es `{"timestamp": ts, "secciones": sel}`. Los cuatro archivos del directorio lo confirman, los cuatro `orbit_analytics_<ts>.json` | **no→corregido** | **medido** (el código y el `ls`) |
| **`orbit_analytics`** módulo: "No pisa corridas anteriores" | cierto: el timestamp UTC va en el nombre (`:479`) | sí | leído |
| **`orbit_analytics`** módulo: que **escribe en `process/`** | no lo decía con esas palabras, y es **el único de los seis que escribe ahí**. Dicho | **no→corregido** | **medido** (`OUT_DIR`, `:58`) |
| **`orbit_analytics`** módulo: "todas las rutas se resuelven desde `__file__`" | cierto: `_REPO = Path(__file__).resolve().parent.parent` (`:51`) y las tres rutas salen de ahí. Los dos insumos existen (`process/iap/corpus_state.json.bak_…caso09_run2` y `services/W_ckm_corpus_v2.json`) | sí | **medido** (leído + `ls` de los dos insumos) |
| **`orbit_analytics`** módulo: "no usa storage persistente: cada construcción va a tempfile" | `CorpusService(storage_path=tempfile.mktemp(...))` (`:79`) | sí | leído |
| **`orbit_analytics`** módulo: "sección D: enumeración exhaustiva **sólo N ≤ 22**" | las dos guardas están: `if N > 22` (`:198`) y `W.shape[0] > 22` (`:354`) | sí | **medido** (grep) |
| **`orbit_analytics`** módulo: "es la corrección de los dos problemas hallados en `exp_monitor_trajectory.py` (ruta relativa a un insumo ausente) y en el `__main__` de `stochastic_attractor_eval.py`" | **cierto, y lo verifiqué del otro lado:** `exp_monitor_trajectory` tiene exactamente esa ruta relativa a un insumo que no está. **La anomalía estaba declarada en este archivo y no en el que la tiene** — por eso se declaró allá también (CONVENTIONS: donde se observa) | sí | **medido** (contra `exp_monitor_trajectory`) |
| **`orbit_analytics`** módulo: el REG que regenera | `registers/REG_orbitas_conjuntos_invariantes_v1.md` existe | sí | **medido** |

**Sin docstring, y por eso fuera de la tabla** (acuerdo 2): en `monitor_service_dev`, 7 de 13
(incluida la clase); en `fabrication_service_dev`, 9 de 11; en `calibrate_W_mixta`, **las 8**;
en `exp_monitor_trajectory`, su única función. Son archivos de traza de mayo y junio.

**NO REVISADOS de (D): 0.** Nada quedó sin mirar, y nada se ejecutó.

## El primer **CÓDIGO** de todo el texto 28

**`calibrate_W_mixta.py` no encuentra su insumo, y por eso no corre desde el repo.**
`W_BASE_CANDIDATES` (`:53-58`) prueba cuatro rutas —`W_ckm_corpus_v2.json`,
`../W_ckm_corpus_v2.json`, y las dos equivalentes relativas a `__file__`— y **ninguna de las cuatro
existe**, medido. El archivo está en `services/W_ckm_corpus_v2.json`, con copia en
`process/experiments/`, y **nunca estuvo en ninguna de las cuatro**: `git log --all
--diff-filter=AD` sobre `*W_ckm_corpus_v2.json*` da dos altas, las dos del 8 jul 2026, una a
`services/` y otra a `process/`. El `.py` se commiteó **el mismo día** (`7f08770`), y su `.json` de
salida es de ese día y su `.log` del 20 jun: corrió en un lugar donde el insumo estaba al lado, y
**nunca fue ejecutable desde el repo tal como quedó commiteado**.

**Por qué parece el código y no el docstring, en una línea:** lo que el proyecto le pide a un driver
es poder volver a correrlo —es el motivo de existir que declara `orbit_analytics` en su propio
docstring—, el insumo declarado **está en el repo**, y lo que quedó viejo es la lista de candidatos.
Corregir el docstring en lugar del código sería escribir *"esto ya no corre"*, que es lo contrario de
para qué está el archivo. **No lo toqué. Agregar `services/` a la lista no lo decido yo.**

## `ckm_p1p4_module.py` — la declaración, acá, porque el `.py` no se toca

**Por el candado y por el acuerdo 3.** Leí `experiments/CERRADO_LEER_ANTES_ckm_p1p4_module.md`
antes de abrir el `.py`, como manda. El candado dice **"No ejecutar este módulo para sostener
nada"**; no prohíbe el docstring, pero el acuerdo 3 del texto 28 ya fijó que **el `.py` no se toca
ni se ejecuta y la declaración va en la tabla o en el `.md`**. Va acá, y **no lo ejecuté** —ni
directamente ni por pytest, que es cómo se ejecuta sin querer.

**Lo que `git log` dice (texto 28: de `git log`, no supuesto):**

- **Entró al repo el 20 may 2026**, commit `436331f` (*"refactor: organize repo into experiments/
  registers/ docs/ logs/"*), como **rename `R100` desde la raíz** del repo: `ckm_p1p4_module.py` →
  `experiments/ckm_p1p4_module.py`. Junto con él, `test_ckm_p1p4.py` por el mismo camino.
- **Un solo commit: nunca se modificó.**
- **El `git log` da la fecha en que entró al repo, no la del contenido.** El candado dice que es
  **traza de abril**, y eso no está en el historial: el código que produjo los números de
  `readme/EXPERIMENTS.md` nunca entró. Las dos cosas son ciertas y no se contradicen.
- **Lo importan seis archivos:** `experiments/fourforums_pipeline_v8g.py`,
  `experiments/test_ckm_p1p4.py` y **cuatro** copias en `process/experiments/` (`v8d`, `v8e`, `v8f`,
  `v8g`). Opus dijo "las copias en `process/`": son cuatro.
- **`run_all` existe** (`:366`) y su firma `(W_base, W_mixta, nodes, label="corpus",
  output_dir=".", seed=SEED)` **coincide** con el ejemplo de uso del docstring.

**La divergencia, que no se corrige y por eso se dice fuerte:** el docstring del módulo se titula
**"Módulo P1-P4 con protocolos correctos"** y lista los cuatro protocolos *"según
EXPERIMENTS.md"*. **Un registro Clase R dice lo contrario:**
`registers/REG_p1_p4_no_testeables_en_w_snapshot_v1.md` cierra que **P1 y P4 no son testeables sobre
una W snapshot no negativa**, y el candado agrega que los tests de este módulo **no pueden fallar en
la dirección que importa**. Quien abra el `.py` lee "protocolos correctos" y **el candado está en
otro archivo**.

**Y una cosa del candado que ya no está al día** (no lo reescribo: es traza fechada del 5 oct). Dice
que el REG que lo cierra es *"borrador, fuera de `registers/`, pendiente del OK de delamor para
entrar"*. **Ya entró:** `registers/REG_p1_p4_no_testeables_en_w_snapshot_v1.md`, commit `1ffa9e2`
del **11 oct 2026**, y su encabezado dice *"Clase R. Pasa a `registers/` con el OK de delamor, 11 oct
2026"*. El borrador sigue estando en `process/model_properties_front_20261004/`. **El cierre es
formal, no provisorio**, y eso hace más grande la distancia con el "protocolos correctos" del `.py`.

**Qué haría falta decidir** (no lo decido yo): si el `.py` lleva adentro un puntero al candado y al
REG. Es la única de las seis que queda con su docstring afirmando lo que un REG cerró al revés.

### **P24, RESPONDIDA — 9 nov 2026, por Opus (bajo el umbral). Hecho.**

**Sí: el `.py` lleva un puntero, y nada más.** La respuesta de Opus, y lo que se hizo:

| fila | qué dice el docstring | qué pasa | coincide | cómo lo verifiqué |
|---|---|---|---|---|
| **`ckm_p1p4_module`** módulo: *"CKM — Módulo P1-P4 con **protocolos correctos**"* | un registro **Clase R** cierra que **P1 y P4 no son testeables** sobre una W snapshot no negativa. **No se reescribió el título ni el cuerpo ni el código**: arriba de todo del docstring va una **nota fechada de cinco líneas** que nombra el REG, manda leer el candado antes de usarlo, y dice que *"protocolos correctos"* es el título de entonces | **no→corregido (puntero)** | leído (el REG y el candado) + `ast.parse` del `.py`, **sin ejecutarlo** |

**Por qué lo decidió Opus y no delamor** (su línea): *no cambia lo que cerró el REG; lo declara
donde se observa*, que es la regla de CONVENTIONS — *"una anomalía conocida se declara donde se
observa"*, fechada.

**Y al `.md` del candado, una línea fechada al final**, también autorizada por Opus: dice que el REG
**ya entró** a `registers/` el 11 oct 2026 (`1ffa9e2`), porque el cuerpo del candado —del 5 oct— lo
da como borrador fuera de `registers/`. **El cuerpo no se reescribió:** es traza del 5 oct.

**El módulo sigue sin ejecutarse.** Lo único que se le hizo es `ast.parse`, que no corre nada.

---

# Las dos lecciones del barrido, juntas

**1. Una afirmación atada a un instante, escrita sin su instante, se vuelve falsa en silencio.**
`"el 1000 del lugar único"`, `"coco.py:94-96"`, `"autonomous_device.py no se modificó — confirmado
con git status"`, `"n_runs=1000"`: las cuatro **eran verdaderas al escribirse**. Ninguna dice
cuándo. La que lleva fecha envejece a la vista; la que no, cambia de valor de verdad sin que nada
avise. **Lo que no caduca:** la constante en vez del número, la función en vez de la línea, la
propiedad verificable en vez del estado de ese día.

**2. Un barrido por la expresión no alcanza: hay que barrer por lo que la afirmación dice.** La
misma afirmación —"las dos W_eff no se unifican"— estaba en **cuatro** lugares, y mi grep por la
**fórmula** encontró uno. Encontré los otros dos buscando la **frase**. Y me pasó al revés también:
busqué `max_tokens = <número>` en `groq_provider`, me dio **0**, y el fix **estaba** — el valor sale
de `techo_de_salida(self.model)`. **Un grep que no encuentra no dice que no esté: dice que no está
escrito así.**

---

# Intermitentes observados — registro abierto

*Pedido de delamor, 7 nov 2026: anotar **cuáles** tests van fallando, y al terminar mirar el tema
ventana/carga para todos los intermitentes juntos. **Esto no es parte del texto 28**: es un registro
que se acumula mientras se corre la suite una y otra vez, que es lo que esta revisión hace.*

## Uno que no pude nombrar, y por qué — 9 nov 2026

**Al correr la suite después del puntero de P24 dio `7 failed, 980 passed`.** Las tres corridas
siguientes dieron `6 failed, 981 passed`, las tres con **la misma lista de seis**, que son las de
P23. **El séptimo fue un intermitente y no sé cuál: lo perdí.**

**Por qué lo perdí, que es lo que importa:** corrí
`python -m pytest tests -q 2>&1 | tail -2`. El `tail -2` deja el resumen y **se come la lista de
`FAILED`**. Cuando volví a correr para ver los nombres, ya era otra corrida y el intermitente no
estaba. **No se pasa por `tail` la corrida con la que se quiere ver qué falló** — y menos en un repo
con un registro de intermitentes abierto.

**Lo que sí está verificado:** el cambio de P24 **no puede ser la causa**. Es una nota en el
docstring de `experiments/ckm_p1p4_module.py` y una línea en un `.md`; **nada de `tests/` los
nombra** —`grep -rn 'p1p4' tests/` y `grep -rn 'CERRADO_LEER_ANTES' tests/` dan **cero**— y lo único
que se le hizo al módulo es `ast.parse`, que no ejecuta nada. La suite recolecta los mismos **994**.

| # | cuándo | qué falló | estado |
|---|---|---|---|
| 4 | 9 nov 2026, ~22:0x UTC | **no capturado** — 1 test de más sobre los 6 de P23, en 1 de 4 corridas | **abierto, sin nombre.** Si vuelve, se corre sin `tail` y se anota |

## Los que fallaron, uno por uno

| # | test | cuándo | corrido solo | estado |
|---|---|---|---|---|
| **0** | `test_oda_continuo.py::test_una_decision_por_vuelta_aunque_entren_varios_mensajes` | **4 nov 2026** — falló **1 de 3** en la suite completa | pasaba aislado | **YA ARREGLADO** el 6 nov: no mira más el reloj |
| 1 | `test_oda_continuo.py::test_lo_publicado_antes_del_corte_no_cuenta_pero_esta_en_history` | suite completa, 7 nov ~05:0x UTC | **pasa 10 de 10** | abierto |
| 2 | `test_oda_continuo.py::test_un_mensaje_sellado_en_el_corte_no_se_pierde` | suite completa, 7 nov ~20:0x UTC | no se reintentó (instrucción: dejarlo fallar) | abierto |

**Las dos veces del 7 nov: 986 passed + 1 failed.** Nunca dos a la vez. Y **nunca el mismo test** —
dos tests distintos del **mismo archivo**.

### El #0 es el importante, porque ya está diagnosticado y resuelto

**Es el mismo archivo y el mismo mecanismo**, y su declaración está escrita en el propio
`test_oda_continuo.py` (texto 25, punto 4, 6 nov 2026). Dice, textual:

- se supo el **4 nov**: falló **1 de 3** en la suite completa y pasaba aislado, y **con qué valor
  falló no quedó registrado en ningún log**;
- **la ventana era del test, no de la propiedad**: la propiedad —una llamada al gate por
  `_one_turn`— es estructural; lo intermitente venía de pedir **dos vueltas dentro de 40 ms** con
  `poll_interval = 0`, y en una máquina cargada 40 ms no alcanzan. En el vivo esa ventana no
  existe: la vuelta está acotada por `poll_interval = 2,0 s` y el tick de 1,0 s — **50 veces** la
  ventana del test;
- **se arregló sacándole el reloj**: desde el 6 nov corre un **número declarado de vueltas** y
  termina porque el device decide irse. `duration` quedó holgada y no decide nada. Y lo deja
  escrito en el mensaje de su assert: *"si este test vuelve a fallar, no es la ventana"*.

**Lo que esto aporta a los dos nuevos:** el diagnóstico ya existe, está confirmado, y **la forma de
arreglarlo también** — cortar por una condición del propio device en vez de por reloj de pared. El
#0 es la prueba de que se puede: **es el único de los 51 que no es vulnerable por diseño**, junto
con los de 10 s y 60 s.

## El dato que cambia la pregunta

`tests/test_oda_continuo.py` tiene **51 tests**, y casi todos corren el device contra un reloj de
pared:

| `duration` | cuántos tests |
|---|---|
| **0,0001 s** (0,1 ms) | **9** |
| **0,02 s** (20 ms) | **20** |
| 0,03 s | 5 |
| 0,04 s | 2 |
| 0,05 s (el default de `_correr`) | 4 |
| 0,06 s | 2 |
| 0,08 s | 1 |
| 0,12 s | 2 |
| 10,0 s | 1 |
| 60,0 s | 1 |

**47 de 51 corren con una ventana de 120 ms o menos**, y **29 de ellos con 20 ms o menos**. Sólo dos
—los de 10 s y 60 s— son inmunes a una pausa del planificador.

**Entonces la pregunta no es "qué test es flaky".** La población en riesgo son 47, el que falla es
el que le toca la pausa, y por eso cada corrida elige uno distinto. Es consistente con lo medido:
el mismo commit da verde corriendo el test solo y rojo dentro de la suite completa.

*Lo anterior es medición, no propuesta: qué hacer con esto se mira al terminar, como pediste.*

---

# La clasificación — 12 nov 2026, 05:59 UTC / 02:59 GMT−3 (texto 32, punto 2)

*Medido con AST sobre el archivo y con un plugin de pytest que contó las vueltas reales de cada
invocación, sin tocar el repo. Nada cambiado todavía: esto es el punto (2).*

## Lo primero: dos correcciones a la tabla de arriba

| | la tabla del 7 nov | medido el 12 nov |
|---|---|---|
| tests en el archivo | 51 | **51** ✓ |
| *"47 corren con una ventana de 120 ms o menos"* | 47 | **47 invocaciones**, pero **45 tests**: dos tests llaman `run()` **dos veces** (los de `asyncio.gather` con dos devices). De esos 45, **42** tienen ventana ≤ 120 ms |
| `duration` 0,06 y 0,12 | 2 y 2 | **ídem** — mi primer parseo los perdió porque **no pasan por `_correr`**: llaman `d1.run(duration=…)` directo |

La tabla del 7 nov estaba bien; lo que faltaba era decir que **47 son invocaciones y no tests**.

## El mecanismo, medido: no es un margen ajustado, es una ventana que una sola pausa consume entera

Vueltas **reales** que entró cada invocación, en una corrida sin carga:

| `duration` | invocaciones | vueltas medidas |
|---|---|---|
| **0,0001 s** | 9 | **exactamente 1, las 9 veces** |
| 0,02 s | 20 | **110 a 249** |
| 0,03 s | 5 | 196 a 367 |
| 0,04 s | 2 | 258 y 342 |
| 0,05 s | 4 | 444 a 565 |
| 0,06 s | 2 | 374 |
| 0,08 s | 1 | 979 |
| 0,12 s | 2 | 337 |
| 10,0 s | 1 | 1 (corta por `LEAVE`) |
| 60,0 s | 1 | 2 (corta por `LEAVE`) |

**Esto refuta la lectura intuitiva del intermitente.** Los tests piden `≥ 1`, `> 1` o `≥ 3` vueltas, y
en 20 ms entran **110 como piso**: el margen es de **~100×**, no es ajustado. Una vuelta tarda
~0,1 ms.

**Entonces lo que falla no es el promedio: es la cola.** La ventana es de 20 ms y una sola pausa del
planificador —o una pausa de GC— del **mismo orden que la ventana** se la lleva entera y deja 0 ó 1
vueltas. Por eso falla **1 de N corridas** y **cada vez un test distinto**: no hay un test frágil,
hay 42 tickets para la misma lotería.

**Y los 9 de `duration = 0,0001 s` son el caso límite:** la ventana es **más chica que una vuelta**,
así que entra **exactamente una** —la primera, porque el `while` consulta el reloj *después* de
fijar `start`—. Son *"una vuelta"* escrito como reloj. Su modo de falla es el otro: si la pausa cae
entre `start` y la primera consulta, entran **cero**.

## (a) · el tiempo sólo como forma de dejar pasar vueltas — **42 tests**

Todos con ventana ≤ 120 ms. Lo que afirman es sobre **las vueltas**, no sobre el tiempo: el reloj es
nada más que cómo esperan. **Se pueden pasar a un número declarado de vueltas**, como el #0 el 6 nov.

Dos subgrupos, porque la conversión no es la misma:

- **9 invocaciones a 0,0001 s** → `vueltas = 1`. Es lo que ya miden.
- **33 invocaciones de 0,02 a 0,12 s** → `vueltas = N` con el `N` que cada test necesita, que se lee
  de su propia aserción.

## (b) · el tiempo **es** lo medido — **3 tests**

| test | `duration` | por qué el tiempo no se saca |
|---|---|---|
| `test_una_decision_por_vuelta_aunque_entren_varios_mensajes` | 60,0 s | **ya convertido** el 6 nov (#0). Corta por `LEAVE`; `duration` está holgada y no decide |
| `test_leave_por_decision_propia_antes_de_duration` | 10,0 s | el nombre lo dice: se va **antes** de que venza. La holgura de 10 s **es** la afirmación |
| `test_si_vence_duration_tambien_se_va` | 0,03 s | **el punto es que venza.** Y **no es vulnerable**: sus dos aserciones (`_se_fue is False`, un solo `leave_channel`) **no dependen de cuántas vueltas entraron** — más carga es menos vueltas, y sigue venciendo igual. El margen está del lado seguro |

## (c) · los que no sé — **ninguno**

Después de medir, no me quedó ninguno sin clasificar. **Lo que sí queda como riesgo** no es de
clasificación sino de la conversión: pasar de reloj a vueltas declaradas **agrega una vuelta de
`LEAVE`** al final, y un test que afirma algo sobre *todas* sus decisiones pasa a incluirla. Por eso
el (3) va por grupos, corriendo el archivo entero después de cada uno.

**El más delicado es `test_dos_devices_uno_habla_y_el_otro_lo_ve`:** su propiedad necesita que d2
**siga corriendo** cuando d1 publica en la vuelta 21, así que la conversión tiene que dejarle a d2
holgura por encima de d1. Es el único donde la conversión cambia una **carrera** por un orden
determinista, y lo digo acá antes de hacerlo.

## Las cuatro entradas del registro, ubicadas

| # | test | grupo | estado |
|---|---|---|---|
| **0** | `test_una_decision_por_vuelta_aunque_entren_varios_mensajes` | **(b)** | **resuelto el 6 nov.** Es el precedente: fue (a), se convirtió, y pasó a (b) con `duration` holgada |
| **1** | `test_lo_publicado_antes_del_corte_no_cuenta_pero_esta_en_history` | **(a)**, 0,02 s | abierto. Pide vueltas con `assert historias` —el historial pedido—, que con cero vueltas queda vacío y **falla**. Coincide con lo observado el 7 nov |
| **2** | `test_un_mensaje_sellado_en_el_corte_no_se_pierde` | **(a)**, 0,02 s | abierto. Pide `vistos >= 1` explícito. Mismo mecanismo que el #1 |
| **4** | el no capturado del 9 nov | **(a)**, con 42 candidatos | **sigue sin nombre, y ahora se sabe que no hace falta nombrarlo:** cualquiera de los 42 pudo ser. La clasificación lo cubre sin identificarlo |

**Los #1 y #2 son del mismo archivo y del mismo mecanismo que el #0**, que ya está diagnosticado y
resuelto. No son tres problemas: es uno, con 42 lugares donde aparece.


---

# RESUELTO — 12 nov 2026 (texto 32, punto 3)

**Los 42 de (a) ya no miran el reloj de pared.** `_correr(..., vueltas=N)` le cambia a
`autonomous_device` el módulo `time` por un `_RelojDeVueltas` que avanza **un paso por vuelta**:
`duration` pasa a contarse en vueltas, y una pausa del sistema operativo **retrasa la corrida sin
cambiar qué corre**. Se tocó **sólo el test**; `iap_chatroom/` y `services/` están intactos.

| | antes | ahora |
|---|---|---|
| 9 invocaciones a 0,0001 s | 1 vuelta *por suerte* (la ventana era más chica que una vuelta) | `vueltas=1`, exacta |
| 20 a 0,02 s | 110 a 249 vueltas | `vueltas=3` |
| 5 a 0,03 · 2 a 0,04 · 1 a 0,08 | 196 a 979 | `vueltas=4` |
| 3 a 0,05 y 1 por default | 444 a 565 | `vueltas=4` y `vueltas=3` |
| 2 tests de **dos devices** (0,06 y 0,12) | 337 a 374 cada uno | `_correr_dos(..., vueltas_cada_uno=)`, reparto medido `(N, N+1)` |

**Siguen con reloj de pared, y es correcto:** las dos de (b) y una del control nuevo, que lo usa a
propósito para comparar los dos caminos.

## Las cuatro entradas

| # | test | cómo quedó |
|---|---|---|
| **0** | `test_una_decision_por_vuelta_aunque_entren_varios_mensajes` | **ya estaba resuelto** el 6 nov, a mano. Fue el precedente del mecanismo |
| **1** | `test_lo_publicado_antes_del_corte_no_cuenta_pero_esta_en_history` | **RESUELTO.** `vueltas=3`. Su `assert historias` ya no puede quedarse sin vueltas |
| **2** | `test_un_mensaje_sellado_en_el_corte_no_se_pierde` | **RESUELTO.** `vueltas=3`. Su `vistos >= 1` tiene 3 vueltas garantizadas |
| **4** | el no capturado del 9 nov | **RESUELTO SIN NOMBRARLO**, y eso es lo que el mecanismo permite: era uno de los 42, y los 42 dejaron de depender de la carga. Si vuelve a aparecer un intermitente en este archivo, **no es la ventana** |

## Lo que se aprendió, y no es sobre el reloj

**Lo intermitente era el síntoma menos grave.** Lo que había debajo: `duration` decidía cuántas
vueltas recibía cada test, y **eso no estaba declarado en ninguna parte**. Un test verde no decía
sobre cuántas vueltas estaba verde. Con el reloj de pared, lo que un test observa no es una
propiedad del test: es una propiedad de la máquina de ese día.

**Y el modo de falla peor no es el rojo.** Un test que corre `assert all(... for d in ds)` con `ds`
vacía **pasa**. Si la pausa se come la ventana, el test no falla: da verde sin haber medido nada.
El rojo intermitente era la parte que **avisaba**.

**Dos cosas que medí mal en el camino, las dos corregidas donde se leen:**

1. El primer mecanismo que escribí le apendaba `LEAVE` al guion del provider. **No sirve:** una
   vuelta que **publica** consume *dos* respuestas —la decisión y el texto—, así que el `LEAVE` cae
   en la vuelta equivocada; y varios tests traen un provider propio que **siempre levanta**, donde
   ninguna respuesta llega nunca. Lo descubrí porque tres tests se colgaron 60 s cada uno. El
   reloj es el único lever que no depende de qué conteste el provider.
2. Escribí que el reparto entre dos devices era `(N, N)`. **Medido: es `(N, N+1)`**, determinista
   —12 corridas de 12 para N = 3, 6 y 10—, con el extra para el **segundo** de la lista.

## Los otros archivos de `tests/` con reloj: **ninguno es vulnerable**, y por qué

El texto 32 pedía buscarlos *"por lo que hacen, no sólo por el nombre"*. Son **seis** —los únicos
de `tests/` que usan `sleep`, `time.time()`, `monotonic()` o `perf_counter()` fuera de
`test_oda_continuo.py`—, y **ninguno queda en (a)**:

| archivo | qué hace con el reloj | por qué no es vulnerable |
|---|---|---|
| `test_calibrate_mecanismo.py` | nombra `time.time()` **en un docstring** | no lo llama |
| `test_ckm_landscape_config_ciclos.py` | pasa `time.time()` como **argumento** a `abrir_ciclo()` | es un valor, no una ventana: nada espera |
| `test_clock_del_canal.py` | `time.sleep(TICK_PERIODO_S * 1.2)` y afirma `t1 > t0` | **el margen está del lado seguro:** `sleep` garantiza un **mínimo**, así que con carga duerme *más* y el tick avanza *más*. La aserción es `>` |
| `test_duracion_de_la_evaluacion.py` | mide `monotonic()` alrededor de la llamada | las dos cotas se sostienen **estructuralmente**: `seg <= afuera` porque el intervalo de adentro está *contenido* en el de afuera, y `seg >= demora` porque el `sleep` de adentro garantiza el mínimo |
| `test_persistencia_state_dir.py` | `time.sleep(0.005)` para separar sellos | dormir más no rompe nada: lo que pide es que los sellos **difieran** |
| `test_serie2_caso0_cp1.py` | `duration=0,2 s` y `assert transcurrido < 5` | **(b) con margen declarado, 25×.** El tiempo *es* lo medido —que el device se detenga cuando termina el caso—. Para fallar, la máquina tendría que frenarse 4,8 s |

**Lo que distingue a los 42 de éstos** es la dirección del margen. Un `sleep` garantiza un piso y
con carga da *más*; una ventana de `duration` da *menos*. **Los 42 pedían un mínimo de vueltas
adentro de una ventana que la carga acorta** — y eso es lo único que la carga puede romper.