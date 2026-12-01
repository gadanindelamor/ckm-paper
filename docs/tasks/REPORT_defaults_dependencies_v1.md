# REPORT — los defaults y sus dependencias — v1 — 18 nov 2026 (Code, Opus 5)

*Unidades 1 y 1b de `docs/tasks/TASK_defaults_dependencies_v1.md`, pedidas juntas por el texto 43.
Sondeo: sólo leí y medí. **No cambié ningún valor, ni código, ni tests.** Escrito a las 20:08 UTC /
17:08 GMT−3 del 18 nov 2026, sobre `eea0b15`.*

**Dónde está la traza de lo medido** (camino A: lo que se genera se trackea):
`process/defaults_dependencies_probe_20261118/` — `measure_n_runs_vs_N.py` y su
`n_runs_vs_N_result.json` (§2.1 y §2.2), `sweep_n_runs_fixed_N.py` y `sweep_n_runs_result.json`
(§2.3), `measure_rebuild_alignment.py` y `rebuild_alignment_result.txt` (§3.2), y
`measure_same_W.py` con `same_W_result.txt` (la CORRECCIÓN). Los tres se corren
con `python -I <script>` desde la raíz del repo y **sólo leen**: ninguno escribe en `process/` fuera
de su propio resultado. No son tests y no van a `pytest`.

*Advertencia aplicada en todo el reporte (texto 43): `D_max = 1 − ln F(N) / ln N_eff₀` **no se usa
como techo en ninguna fila**. La divergencia va declarada en §4, sin corregirla.*

---

## CORRECCIÓN — 18 nov 2026 (20:21 UTC / 17:21 GMT−3), por delamor (A3 de Code)

**Lo que dijo delamor**, leído el mismo día, media hora después de este reporte: *"es CORRECTO no son
los mismos insumos para monitor que para coco. los Weff no son iguales. No deben serlo. no es Weff lo
que se iguala"*, y enseguida, a la pregunta de qué es: *"es W" / "la construida" / "la del rebuild"*.

**Mi error, nombrado.** Medí los dos baselines, vi que dan números distintos y lo reporté como una
**desalineación** (§3.2, §5.1 y la tensión 4 del paso (0)), como si coincidir fuera lo esperado. No
lo es. Monitor mide sobre `W + Δ_r` y COCO sobre `W + Δ_coco`: son **dos representaciones distintas
a propósito**, y el baseline de cada uno es el de **su propia** representación. Que difieran es
correcto. Haberlo clasificado como E3 y haber hecho A1.PAUSA por eso **no tenía base**.

**Lo que se alinea en el rebuild es W, la construida.** Y el instrumento para verlo ya existe, no
hubo que inventarlo: `monitor_service.py:886`, `w_matches = (sha del ciclo de COCO == sha del corpus)`,
con los dos ids al lado (`w_version_id`, `w_version_id_monitor`). El comentario de arriba
(`:881-883`) dice por qué está: *"no se infiere, se mira"*.

**Medido con él, en los tres vivos con traza** (16, 17 y 18 nov): **209 de 209 evaluaciones con
`w_matches = True`**, 0 falsas, incluidas **todas** las evaluaciones de rebuild. **W co-alinea
siempre.** La respuesta a la pregunta de la unidad 1b, en esa dimensión, es que no hay nada que no
co-alinee: los dos sostienen la misma Wᵢ.

**Qué sobrevive de §3.2, y es menos de lo que dije.** Un hecho sobre el **momento**, no sobre el
valor: COCO toma su baseline **en el instante** del rebuild (Δᶜ = 0, su W_eff = Wᵢ); Monitor toma el
suyo **una evaluación después**, cuando los expulsados del primer texto ya entraron a Δ_r. La
consecuencia es que **la deformación del primer texto de cada ciclo entra al baseline de Monitor en
vez de medirse contra él**. No lo clasifico: no sé si eso importa, y no es lo que la unidad
preguntaba.

> **Restaurado el 18 nov 2026 (20:55 UTC / 17:55 GMT−3) por NEWTON.** El párrafo de arriba es el que
> escribí a las 20:23 y **lo había reemplazado** a las 20:24 en vez de agregarle una capa. Eso
> viola NEWTON (*«los reportes se agregan, no se reescriben»*, `fuente/codigos.toml:39`; paper §3.9).
> Queda como estaba, y lo que vino después va acá abajo, con su hora:
>
> - **20:24, delamor:** *«luego coco nace toma W y monitor, del_pares, arma su Weff»*. Ésa es la
>   secuencia, y es la que está en el código: el rebuild construye **W**; **COCO nace y toma W**
>   (`monitor_service.py:1277` y `:1280`, baseline sobre W sola); **Monitor arma su W_eff desde los
>   pares** (`pares_por_orbita` en `:485`, `expulsados` → Δ_r en `:500-502`, y `_combine_W_Delta`
>   dentro de `_D_ckm`). Así que lo del *momento* **no es un desfasaje de un paso**: es Monitor
>   armando su representación como la arma siempre.
> - **20:27, delamor:** *«el baseline de Monitor es W construida y delta pares vacío, se vacía en el
>   rebuild»* — ver la CORRECCIÓN 2, y el aviso de que lo tomé como criterio está retirado en la
>   CORRECCIÓN 3.

**Qué queda sin cambios.** Las mediciones (los números de §2 y las 23 filas de §3.2) son las mismas:
lo que cambia es qué significan. Las **2 reglas no alineadas** de §3.1 —el reloj de
`BASIN_DISTANCE_CADA` y las series de `trace_ip`— no tienen nada que ver con esto y siguen en pie:
son estado que no se recalcula, no dos representaciones.

**§3.2 y §5.1 quedan escritos como estaban** —son traza— y se leen bajo esta corrección.

---

## CORRECCIÓN 2 — 18 nov 2026 (20:27 UTC / 17:27 GMT−3), por delamor: el criterio es Δ_pares vacío

**delamor:** *"el baseline de Monitor es W construida y delta pares vacío, se vacía en el rebuild"*.

**Esto cambia la corrección de arriba, y también mi over-corrección.** En la CORRECCIÓN anterior
escribí "no queda residuo", y me pasé al otro lado: acepté que no quedaba nada sin preguntar lo
único que había que preguntar, que es **si el baseline de Monitor se fija con Δ_pares vacío**. Es la
pregunta que delamor acaba de contestar: **sí, ése es el criterio**.

**El criterio, dicho con precisión.** No es que los dos baselines tengan que ser iguales —eso sigue
siendo falso como criterio—. Es que **el baseline de Monitor se toma sobre la W construida con
Δ_pares vacío**, y Δ_pares **se vacía en el rebuild**. Que los dos baselines coincidan en ese
instante es una **consecuencia** de eso (misma W, misma función, mismo `n_runs` y misma `seed`), no
el criterio. Y que las dos W_eff divergan **después** es lo correcto, porque desde ahí Δ_r acumula.

**Medido: el código no cumple el criterio en 18 de 23 ciclos.**
El vaciado **sí** ocurre en el rebuild (`monitor_service.py:1120-1123`: Δ_r y Δ_r_torsion a ceros,
`_A0` y `_N_eff0` a `None`). Lo que pasa después, en la **misma** llamada a `panel()`, es que los
expulsados del texto en curso entran a Δ_r (`:500-502`) **antes** de que `_D_ckm` fije `_A0`
(`:1429-1445`). Así que el baseline queda sobre `W + Δ_pares(primer texto)`, no sobre la W construida
con Δ_pares vacío.

Verificación directa, en los tres vivos con traza: en los **23** ciclos el baseline se fija **en esa
misma evaluación** —`N_eff0 == N_eff` en las 23, que es lo que pasa por construcción cuando el
baseline nace ahí— y **`Delta_r_sum > 0` en 18 de 23**. Los **5** que sí quedaron sobre W sola lo
hicieron **por accidente**: ese texto no expulsó ningún par (`Delta_r_sum = 0,0`). Medidor y salida:
`process/defaults_dependencies_probe_20261118/measure_baseline_empty_delta.py` y
`baseline_empty_delta_result.txt`.

**Qué sería cumplirlo** (no lo aplico — sondeo, y es E3): fijar `_A0` y `_N_eff0` **en el momento en
que W cambia**, dentro de `_invalidar_si_W_cambio`, contando sobre W sola — que es exactamente lo que
COCO hace en `fijar_baseline()` al renacer (`coco.py:422`, llamado en `monitor_service.py:1280`).
Hoy Monitor lo hace de forma perezosa y COCO de forma eager, y esa asimetría es el mecanismo entero.

**Entonces sí hay algo de §3.2 que queda, y es esto** — pero en su referente correcto: no "los dos
baselines no coinciden", sino **"el baseline de Monitor no se toma con Δ_pares vacío"**. Las mismas
23 filas de §3.2 son la evidencia, leídas contra el criterio que delamor acaba de declarar.

**Es E3** (de qué se divide `D_ckm`) y lo dejo escrito sin tocar el código.

*(Retirado por la CORRECCIÓN 3: el párrafo "qué sería cumplirlo" era una propuesta mía y no
corresponde. Queda escrito como traza y no se sigue.)*

---

## CORRECCIÓN 3 — 18 nov 2026 (20:31 UTC / 17:31 GMT−3): lo que digo yo no es definición — sólo lo que veo

**delamor:** *"puedo estar desactualizado. yo."* · *"vos Code anotá lo que veas. Lo que yo digo no es
una definición"* · *"no corrijas el código"*.

**Lo que retiro**, de mis dos correcciones anteriores: tomar sus palabras como **criterio** y derivar
de ahí una "divergencia código vs criterio", y haber escrito **qué sería cumplirlo** (una propuesta de
implementación). Las dos cosas son lectura, y la lectura no es mía. Queda sólo lo medido y lo leído,
con fecha.

### Lo que veo, con fechas y desde dónde miré

Miré: `docs/tasks/DECISIONES_opus.md`, `docs/opus/decisiones_en_el_acto.md`,
`docs/tasks/BANDEJA_opus.md`, `docs/tasks/BANDEJA_code_historico_hasta_20261109.md`, `registers/` y
los docstrings de `services/monitor_service.py` y `services/coco.py`.

1. **8 oct 2026, delamor (CP3 punto 3, E4, decidido)** — `DECISIONES_opus.md:124`: el baseline **de
   COCO** se fija al nacer el ciclo, con Δ_r en cero y por lo tanto W_eff = W. **Implementado y
   verificado hoy**: `coco.fijar_baseline()` cuenta sobre W sola, llamado en el instante del
   renacimiento (`monitor_service.py:1280`).
2. **No encontré ninguna decisión sobre el baseline de Monitor** en ninguno de esos lugares. Lo que
   hay es una **lectura de Opus del 10 oct**, que la propia entrada marca como *"(lectura, no
   decidida)"* (`DECISIONES_opus.md:330`): *"al nacer el ciclo ya se fijan baselines (`N_eff0`,
   Δ_r = 0)"*. Incluye el `N_eff0` de Monitor.
3. **El código dice lo contrario, y lo declara** — `monitor_service.py:1434-1436`: *"Lo que queda sin
   unificar, y es lo único: de dónde sale el baseline. La W_eff ya es una sola (decisión de delamor,
   19 oct, tras el CP1b); el Delta también, mientras COCO no comprima. **El baseline, no**"*. Y
   `:1428-1433`: A0 de Monitor se cuenta sobre `_combine_W_Delta(W, Δ_r)`, *"desde el 19 oct, W + Δ_r
   crudo"*.
4. **Ya estaba medido, y no es de hoy** — `BANDEJA_code_historico_hasta_20261109.md:12282`, de antes
   del 9 nov: *"los baselines difieren en 41 de 41 filas, salvo donde coinciden por construcción: al
   nacer el ciclo con Δ = 0 … y distintos cuando el baseline de Monitor se fija con Δ ya presente"*.
   **Lo de hoy es una réplica con más corridas, no un hallazgo.**
5. **Medido hoy** (23 ciclos de 3 vivos): el baseline de Monitor nace en la primera evaluación del
   ciclo —`N_eff0 == N_eff` en las 23, que es lo que ocurre por construcción cuando nace ahí— y en
   **18 de 23** esa evaluación ya tenía `Delta_r_sum > 0`. Los **5** que quedaron sobre W sola son
   los 5 con `Delta_r_sum = 0`.

### Sobre "coinciden en t(0)" (observación de delamor, medida)

Tres lecturas posibles, las tres medidas, porque no sé a cuál se refería:

| lectura | resultado |
|---|---|
| **t = 0 global** (primera evaluación de la corrida) | coinciden en **1 de 3** vivos (16 nov, con `Delta_r_sum = 0`); en los del 17 y 18 el t = 0 ya tenía Δ cargado (42 y 22) y **no** coinciden |
| **t₀ de cada ciclo** (primera evaluación después de cada rebuild) | coinciden en **5 de 23**, en t = 0 y 35 (16 nov), 11 y 41 (17 nov), 58 (18 nov) — y las 5 son exactamente las de `Delta_r_sum = 0` |
| **el instante del rebuild** | **no hay dos números que comparar**: ahí `_A0` de Monitor es `None` (recién vaciado) y el de COCO ya existe |

### Sobre "divergen comprima o no comprima" (observación de delamor, dicha como creencia — medida)

**Se replica, y se separan dos fuentes.** Medidor:
`process/defaults_dependencies_probe_20261118/measure_two_series_divergence.py`.

| vivo | compresiones | sin comprimir: los dos `D_ckm` difieren | de ésas, con baseline distinto | con baseline **igual** |
|---|---|---|---|---|
| 16 nov | 6 | 25 de 36 | 20 | **5 — las 5 después de una compresión** |
| 17 nov | **0** | **86 de 106** | 86 | 0 |
| 18 nov | **0** | **58 de 61** | 58 | 0 |

- **Sin ninguna compresión divergen igual** (86/106 y 58/61): la creencia se sostiene.
- En esos dos vivos la correspondencia es **exacta**: difieren los `D_ckm` **exactamente** donde
  difieren los baselines (86 de 86, 58 de 58), y **cero** casos de uno sin el otro.
- La compresión agrega una **segunda** fuente, independiente: los 5 casos con baseline igual y
  `D_ckm` distinto son todos posteriores a un `stop_applied`. Es lo que el docstring ya decía: el
  Δ es uno solo **mientras COCO no comprima**.

**No propongo nada y no clasifico.** La lectura es de delamor.

---

## CORRECCIÓN 4 — 18 nov 2026 (20:38 UTC / 17:38 GMT−3): el paper ya lo tiene, y trae el reparo que me faltó

**delamor:** *"lo que es igual es el engine. ese código es único"* · *"todos relajan órbitas, la
función en landscape_engine"* · *"lee el PAPER última versión porfa code"* · *"fijate que se
reemplaza, la W, como que se 'cuelga' primero en CorpusServices"*.

Leí `docs/opus/PAPER_Landscape_Driven_Device_v41.8_borrador_opus.md`. **Está todo ahí**, y además
está el reparo que yo no apliqué.

### 1. El engine es único — lo dice el paper y lo verifiqué

**§4.2.3:** *"**landscape_engine**: one engine, shared. Monitor and COCO relax through it
(`relax_orbit`, `relax`), and all three instances sample σ₀ and estimate N_eff with its functions…
**none has a relaxation of its own. A difference between their D_ckm therefore comes from the
representation each one measures, not from the code that measures it**."*

Medido (`measure_engine_is_single.py`): en el camino vivo (`services/`, `iap_chatroom/`) hay **una
sola definición** de `relax_orbit`, `relax`, `basin_masses`, `basin_counts`, `count_attractors`,
`n_eff`, `sample_s0`, `fases_de_orbita` y `pares_por_orbita`, todas en `landscape_engine.py`. Los
duplicados que existen (`relax` ×3, `relax_orbit`, `count_attractors`, `n_eff`) están **todos en
`experiments/`**, que son drivers y no el camino vivo.

**Y las dos puertas dan el mismo número.** Monitor entra por `count_attractors`
(= `n_eff(basin_masses(…))`) y COCO por `basin_counts` + `n_eff(cuentas/n)`: sobre la misma W, el
mismo `n_runs` y la misma `seed`, **18 de 18 exactamente iguales** (N = 12, 20, 32 × n = 50, 200 ×
seed 0, 1, 7). El docstring de `coco.py:1119-1128` lo afirmaba; queda verificado.

### 2. El paper ya documenta los dos baselines, con su cuenta

**§4.3.1:** *"**It is computed by three instances with the same formula and different baselines.**…
Monitor fixes N_eff_0 on **its own W + `Δ_r_pares` at the first evaluation after W changes**, and
resets it with every new W; COCO fixes it on W alone (Δ = 0) when its cycle is born, by decision of
the author (8 Oct 2026)… **In attempt 3 of series 2, with no compression applied, they differ in 24
of 27 evaluations**."*

**Entonces lo que reporté como hallazgo está en el paper, con su número.** Es la tercera vez que lo
digo en este reporte y la anoto una vez más: estaba en el paper (§4.3.1), estaba en la BANDEJA
histórica de antes del 9 nov, y lo mío es réplica.

### 3. El reparo del paper, aplicado — y cambia el conteo

El paper cierra ese párrafo con lo que yo no hice: *"**differences smaller than the seed spread of
N_eff are not distinguished from sampling**"*.

Medí la dispersión **de la diferencia** (no la de N_eff), sobre **la W real de cada vivo**, tomada de
`corpus_state.json`, con Δ del tamaño de los `Delta_r_sum` medidos y 20 semillas
(`measure_baseline_diff_vs_sampling.py`):

| vivo | `n_eff(W)` | sd de la diferencia |
|---|---|---|
| 16 nov | 8,2653 | **5,2 % a 7,9 %** de `n_eff` |
| 17 nov | 2,0274 | **1,1 % a 2,2 %** |
| 18 nov | 2,0288 | **1,2 % a 2,7 %** |

Clasificando las 18 diferencias contra **2 sd** (con la sd del `Delta_r_sum` que le corresponde, en
su colocación más desfavorable):

| | cuántas | cuáles |
|---|---|---|
| **superan 2 sd** | **6** | 16 nov gen 2, 3 y 4 (+15,37 %, −16,22 %, +21,07 %; 2,7 sd); 17 nov gen 1 (+10,48 %; 5,9 sd); 18 nov gen 4 (+10,80 %; 5,0 sd) y gen 6 (+3,85 %; 2,1 sd) |
| **ambiguas (1–2 sd)** | **4** | 17 nov gen 3 y 7; 18 nov gen 1 y 3 |
| **dentro del muestreo (< 1 sd)** | **8** | el resto |
| exactamente 0 | 5 | las de `Delta_r_sum = 0` |

**Así que "18 de 23" era la cuenta equivocada de informar sola.** La que corresponde es **6 de 23
distinguibles del muestreo, 4 ambiguas, 8 dentro del muestreo y 5 nulas**. El paper tenía razón en
pedirlo y yo no lo había aplicado.

**Sobre la seed, que el paper deja abierto** (*"whether the two instances share sampling seeds is not
established here"*): en la traza, el `count_seed` de Monitor es **0 en las 23**; el de COCO **no
viaja en el panel** —lleva su `n_runs` pero no su `seed`—, así que la traza sola no lo establece, y
leído en el código los dos salen del mismo lugar único (`sampling_for`, `SEED_DEFAULT = 0`). Eso es
**por qué** el paper lo deja abierto: el panel no lo lleva.

### 4. W se cuelga primero en CorpusService — medido

El rebuild instala W en `CorpusService` (`corpus_service._rebuild`, `:790`); Monitor se alinea en su
**evaluación siguiente** (`_invalidar_si_W_cambio`, por comparación de sha) y COCO renace cuando
cambia el ciclo de la Config. Medido (`measure_W_hung_vs_evaluated.py`):

| vivo | W colgadas en CorpusService | W que Monitor evaluó | colgadas que Monitor **nunca** evaluó |
|---|---|---|---|
| 16 nov | 5 | 5 | 0 |
| 17 nov | **12** | **11** | **1** — `2dfd8125a2f0`, la última |
| 18 nov | 7 | 7 | 0 |

**En el vivo del 17 una W quedó colgada y Monitor nunca la midió**: el rebuild la instaló y la
corrida terminó antes de la evaluación siguiente.

**Y una corrección de método:** el `t` de `rebuild_decisions.jsonl` y el de
`monitor_trajectory.jsonl` **son relojes distintos** —ingestas contra evaluaciones—, así que la
ventana entre el colgado y la primera evaluación **no se mide restando los dos `t`**. Lo intenté y
daba `dt` negativos (−24, −17, −8); no es una anomalía, es que resté dos relojes.

---

## Paso (0) — la TASK contra el repo: las tensiones

Cuatro. Ninguna impide medir, así que seguí de corrido con la lectura declarada acá.

1. **"Los defaults que la calibración ajusta" es un conjunto más chico de lo que parece.** Hoy
   `calibrate` mide **dos** cosas y nada más: `d_ckm_threshold` y `frac_rec_min` (el par que sale de
   `calibrate.calibrate()` y que COCO lee por `_vara_del_coco`). Todos los demás defaults del
   instrumento —`alpha_star`, `gamma`, los rangos de `alpha`, los umbrales de β, la grilla de λ— **no
   pasan por calibrate ni hay código que los pueda ajustar**. La TASK dice "o que debería ajustar",
   así que los incluí, marcando en la columna `calibrate` si hoy los toca o no. **Lo que esto
   cambia:** la mayoría de las filas de (a) son candidatas, no defaults calibrados.
2. **La banda 0.3–0.7 de `sample_s0` no es un default con valor**: son dos números dentro de una
   expresión (`landscape_engine.py:337`), sin constante con nombre. No se puede "ajustar" sin editar
   la línea, y no hay ningún parámetro que la exponga. La anoté como fila igual, declarando eso.
3. **`n_runs = 200` no es un default de COCO.** La firma de `COCO.__init__` dice 80
   (`coco.py:290`) y **ese 80 no llega a ningún vivo**: el valor sale de
   `ckm_landscape_config.N_RUNS_DEFAULT = 200` vía `sampling_for("coco")`. El propio docstring lo
   declara (`coco.py:331-334`). La fila es la del lugar único; el 80 va como nota.
4. **La premisa de la unidad 1b no se sostiene como está escrita.** La unidad parte de que "en el
   rebuild, Δᴹ = Δᶜ = 0 y los dos W_eff valen Wᵢ". **Medido en tres vivos: en 18 de 23 ciclos los
   dos baselines difieren**, de −16,22 % a +21,07 % (§3.2). No bloquea el sondeo —es justamente lo
   que la unidad pregunta—, pero cambia la respuesta: el rebuild alinea a COCO con Wᵢ y **no** a
   Monitor. Es el hallazgo principal de este reporte.

---

## §1 — Unidad 1: inventario

### (a) Los defaults que la calibración ajusta, o que debería ajustar

| dónde | valor | qué gobierna | dependencia | de dónde salió | engine/analytics | ¿lo ajusta calibrate hoy? |
|---|---|---|---|---|---|---|
| `coco.py:171` `D_CKM_THRESHOLD` | 0.2483 | D_ckm por encima del cual STOP puede disparar | **N_eff₀ y F(N)** — vía `D_THRESHOLD_FRACTION · D_max` (`coco.py:860`) | medido + delamor (texto 39, 17 nov) | engine | **sí** |
| `coco.py:173` `FRAC_REC_MIN` | 0.7076 | A/A0 por debajo → zona `deep` | **N_eff₀ y F(N)** — vía `piso + FRAC_REC_POSITION · (1 − piso)` | medido + delamor (texto 39) | engine | **sí** |
| `coco.py:224` `D_THRESHOLD_FRACTION` | 0.543 | qué fracción del rango alcanzable es el umbral de D | **fija** — es adimensional (fracción de `D_max`); el que depende es `D_max` | medido: 0,525–0,576 en las cinco del 16 nov | engine | no (es su regla) |
| `coco.py:225` `FRAC_REC_POSITION` | 0.473 | posición del umbral de FR entre el piso y 1 | **fija** — adimensional, misma razón | medido: 0,442–0,489 en las mismas cinco | engine | no (es su regla) |
| `coco.py:172` `ALPHA_STAR` | 0.10 | α fijo si `dynamic_alpha=False` | **no sé** — no encontré qué cantidad del sistema lo fijaría; el comentario dice "sweep AMP=40" y AMP no es un parámetro vivo | heredado, con fuente de medición vieja y sin REG citado | engine | no |
| `coco.py:228-229` `ALPHA_MIN` / `ALPHA_MAX` | 0.05 / 0.30 | el rango dentro del que α se mueve con D_ckm | **no sé** — el interpolador usa el umbral y 1.0 como extremos de D, pero los extremos de α no salen de ninguna cantidad medida | heredado sin fuente | engine | no |
| `coco.py:294` `gamma` (firma) | 0.01 | peso del componente histórico en α compuesto | **no sé** — "conservador por default", sin medición | heredado sin fuente | engine | no |
| `ckm_landscape_config.py:100` `N_RUNS_DEFAULT` | 200 | muestras de σ₀ de los tres casos (Monitor, COCO, calibrate) | **N_eff y la masa más chica que se quiere ver** — medido y confirmado en §2 | delamor, 27 oct 2026 (*"fijar como default n runs 200 y seed 0"*) | engine | no (es su insumo) |
| `ckm_landscape_config.py:105` `SEED_DEFAULT` | 0 | cuáles σ₀ | **fija** — es la identidad de la corrida, no una cantidad del campo | delamor, 27 oct 2026 | engine | no |
| `ckm_landscape_config.py:119` `ESTIMADOR_N_EFF_DEFAULT` | `"plugin"` | qué estimador de N_eff es el operativo | **fija** — es una elección declarada; Simpson viaja al lado | delamor / texto 24 | engine (Simpson: analytics) | no |
| `landscape_engine.py:337` (dentro de `sample_s0`) | banda 0.3–0.7 | qué σ₀ se sortean: entre 30 % y 70 % de nodos activos | **fija por decisión** — pero cambia **qué masas** se miden, y por lo tanto F(N) y N_eff | heredado; la alternativa (`full_space`) entró el 17 nov con decisión de delamor | engine | no |
| `calibrate.py:172` `GRILLA_LAMBDA_DEFAULT` | (0, .25, .5, .75, 1) | el grano con el que se busca el umbral | **no sé** — el propio comentario la declara "declarada, no calibrada", y dice que concentrarla es el CP4 | declarado, sin medición | engine (de calibrate) | no (es su grano) |
| `calibrate.py:176` `FRACCION_EXPANSION_DEFAULT` | 0.5 | fracción de pares invertidos en el extremo de expansión | **fija** — declarada | declarado, sin medición | engine | no |
| `calibrate.py:182-183` `N_RUNS_DEFAULT` / `SEED_DEFAULT` | 200 / 0 | ídem, **por punto de la grilla** | igual que las dos de la Config | delamor, 27 oct | engine | no |
| `coco.py:242-243` `BETA_TOO_COLD` / `BETA_TOO_HOT` | 2.0 / 0.5 | cortes de `temp_signal` sobre β_collective/β_c | **fija** — el ratio ya es adimensional: β_c normaliza por N y μ_W (`coco.py:696`), así que una octava arriba/abajo no depende de N | el docstring los declara **provisionales**, sin fuente | **analytics** — `temp_signal` no regula nada | no |
| `monitor_service.py:1627` `BASIN_DISTANCE_CADA` | 5 | una de cada 5 evaluaciones calcula `basin_distance` | **el costo por evaluación**, no el campo | heredado sin fuente; el comentario dice "por su costo" | **analytics** | no |
| `landscape_engine.py:77` `epsilon_empate(W)` | *función* | la regla de empate del paso | **ya es dependiente**: `2·N·u·maxᵢΣⱼ|Wᵢⱼ|` — depende de N y de la escala de W | P19, delamor 30 oct + forma de Opus 5 nov | engine | no |
| `landscape_engine` `BETA_RHO_STAR` | 0.5 | ρ* de β_c | **fija por identidad algebraica** (`relax(−σ) = −relax(σ)`) | demostrado, no medido | engine | no |

### (b) Los defaults cero: con qué arranca una config o una sesión de IAP chatroom

| dónde | valor al iniciar | cómo se fija hoy | ¿hereda de una sesión anterior? | dependencia |
|---|---|---|---|---|
| `ckm_monitor.py:230` `MIN_TEXTS_FIRST_W` | 30 | constante de módulo | no | declarada contra la extracción: con 7–24 textos N_eff se mueve 3–34× más por la extracción que por el muestreo (CP-E) |
| `ckm_monitor.py:231` `MIN_DEVICES_FIRST_W` | 2 | constante | no | **fija** — "una W de un solo device no es interacción" |
| `ckm_monitor.py:232` `REBUILD_EVERY` | 10 | constante | no | declarada; antes era `min_texts*2`, que la ataba al umbral del primer W |
| `ckm_monitor.py:165` `MAX_CICLOS` | 10 | constante | no | **no sé** — el comentario la declara "provisional, no especificada por la task" |
| `ckm_monitor.py:229` `TOP_K` | 20 | constante | no | declarada (pool ×3) |
| `node_extractor.py:327` `MIN_DF` | 2 | constante | no | **fija** — un nodo en un solo mensaje no co-ocurre con nada |
| `ckm_monitor.py:187` `CRITERIOS_POR_DEFAULT` | los tres | constante | no | **fija** — es qué criterios votan, no un umbral |
| `monitor_service.py:353` `_A0`, `_N_eff0` | `None` | se fijan en la **primera evaluación** con corpus establecido | no | de la W **y de Δ_r de ese primer texto** — ver §3.2 |
| `monitor_service.py:1120-1121` `_Delta_r`, `_Delta_r_torsion` | ceros | se arman al tamaño N en la primera evaluación | no | de N |
| `monitor_service.py:301` `_n_evaluaciones` | 0 | contador en memoria | no | **reloj de `BASIN_DISTANCE_CADA`**; §3.1 |
| `monitor_service.py:307` `_trace_ip_series` | 4 listas vacías | en memoria | no | la serie de la corrida |
| `coco.py` `_t`, `_Delta`, `_Delta_leido`, `_history` | 0 / ceros / ceros / vacío | nacen con la instancia | no | de N |
| `coco.py:412` `_rejections_per_device` | `{}` | nace con la instancia | no | **mientras esté vacío, `beta_collective()` es `None` y `temp_signal` es `UNKNOWN`** |
| `ckm_monitor.py:401-425` `_ciclos_sin_rebuild`, `_textos_desde_rebuild`, `_d_ckm_history` | 0 / 0 / `[]` | **se restauran desde `rebuild_state.json`** si existe y el `w_sha` coincide (`:888`) | **sí** — es la única herencia real que encontré | del `state_dir` y del `w_sha` guardado |
| `ckm_monitor.py:934` `calibrate_segment.json` | `{}` | se lee del `state_dir` si existe | **sí** | del `state_dir`; cada entrada dice de qué W es |
| `ckm_landscape_config` `ciclos` | vacío | el primer ciclo lo abre Monitor con causa `bootstrap` | no | de cuándo aparece la primera W |
| COCO: la vara | los **defaults declarados** | `_vara_del_coco(w_sha)`: sin calibración para esa W, los dos umbrales llegan como `DECLARED` y entonces se escalan a la W | vía el segmento de calibrate | de N_eff₀ y F(N) |

### Conteos de la unidad 1

Sobre **35 filas** (18 de (a) + 17 de (b)):

- **dependientes** (tienen una cantidad del sistema declarada o medida): **12**
  — los dos umbrales de COCO, `n_runs`, `epsilon_empate`, `MIN_TEXTS_FIRST_W`, `_A0`/`_N_eff0`,
  `_Delta_r`(+torsión), `_t`/`_Delta` de COCO, `_rejections_per_device`, los contadores de rebuild,
  el segmento de calibrate, la vara.
- **fijos** (no dependen de nada, con razón escrita): **11**
  — las dos fracciones del escalado, `SEED_DEFAULT`, el estimador, la banda, `FRACCION_EXPANSION`,
  los dos de β, `BETA_RHO_STAR`, `MIN_DEVICES_FIRST_W`, `MIN_DF`, `CRITERIOS_POR_DEFAULT`.
- **"no sé"**: **5** — `ALPHA_STAR`, `ALPHA_MIN`/`ALPHA_MAX` (cuentan como una fila), `gamma`,
  `GRILLA_LAMBDA_DEFAULT`, `MAX_CICLOS`.
- **sin fuente** (heredados, sin decisión ni REG que los respalde): **6** — `ALPHA_STAR`,
  `ALPHA_MIN`/`ALPHA_MAX`, `gamma`, `BASIN_DISTANCE_CADA`, los dos de β (`BETA_TOO_COLD`/`HOT`,
  declarados "provisionales"), `MAX_CICLOS`.
- **engine 27 / analytics 3** (los dos de β, `BASIN_DISTANCE_CADA`), y 5 filas de (b) que no son ni
  una ni otra: son estado inicial, no parámetro.

---

## §2 — `n_runs`: lo que pide medir la TASK

Medido hoy en el Codespace, dos scripts, ~10 s en total. Las dos W: el **extremo de colapso**
(`calibrate.extremo_colapso`, donde el verdadero `F(N)` se conoce en forma cerrada) y una
**aleatoria** reproducible (densidad 0,35, seed 7). `n_runs = 200`, 20 semillas distintas.

### 2.1 Qué parte del espacio cubre el muestreo cuando cambia N

| N | 2^N | soporte de la banda | banda / 2^N | **200 / soporte** |
|---|---|---|---|---|
| 12 | 4 096 | 3 498 | 85,4 % | 5,7 × 10⁻² |
| 16 | 65 536 | 60 502 | 92,3 % | 3,3 × 10⁻³ |
| 20 | 1 048 576 | 1 005 176 | 95,9 % | 2,0 × 10⁻⁴ |
| 24 | 16 777 216 | 16 397 114 | 97,7 % | 1,2 × 10⁻⁵ |
| 32 | 4,29 × 10⁹ | 4,21 × 10⁹ | 98,0 % | 4,8 × 10⁻⁸ |
| 40 | 1,10 × 10¹² | 1,09 × 10¹² | 99,4 % | 1,8 × 10⁻¹⁰ |

La respuesta a la pregunta de delamor, en una línea: **la fracción del espacio que se cubre se va a
cero como 1/2^N**, y a N = 40 es 2 × 10⁻¹⁰. La banda 30–70 % **no es lo que recorta** —a N grande
contiene casi todo el hipercubo (99,4 %)—; lo que recorta es `n_runs`.

### 2.2 Y sin embargo la estimación no se degrada con N — lo contrario

Con `n_runs = 200`, 20 semillas distintas:

| N | colapso: media ± sd (cv) | aleatoria: media ± sd (cv) | F(N) exacto | órbitas vistas (colapso / aleatoria) |
|---|---|---|---|---|
| 12 | 3,1975 ± 0,3147 (9,84 %) | 5,4157 ± 0,6685 (12,34 %) | 3,190179 | 47 / 34 |
| 16 | 2,7215 ± 0,1224 (4,50 %) | 3,9081 ± 0,3356 (8,59 %) | 2,809298 | 39 / 35 |
| 20 | 2,5768 ± 0,0931 (3,61 %) | 3,2735 ± 0,2700 (8,25 %) | 2,612244 | 20 / 43 |
| 24 | 2,5260 ± 0,1454 (5,76 %) | 2,2987 ± 0,0982 (4,27 %) | 2,492158 | 22 / 14 |
| 32 | 2,3513 ± 0,1258 (5,35 %) | 2,0852 ± 0,0527 (2,53 %) | 2,353347 | 24 / 10 |
| 40 | 2,2496 ± 0,0949 (4,22 %) | 2,0154 ± 0,0239 (1,19 %) | 2,275556 | 14 / 4 |

**Confirma la nota de Opus del 18 nov, y la confirma contra el código:** la dispersión **no crece con
N**. Baja (cv de 12,3 % a 1,2 % en la aleatoria), porque lo que la fija son las masas y `n`, no 2^N.
Mantener `n / 2^N` constante no hace falta — y a N = 40 sería imposible.

**Lo que sí pasa con N**: el campo colapsa, las órbitas vistas caen de 47 a 14 (y de 34 a 4), y por
eso la varianza baja. El sesgo del plug-in es **hacia abajo** y chico: la media queda por debajo de
F(N) en los cinco N pares con `F` conocido (−2,4 % a −3,1 %), coherente con lo medido en el texto 14
a N = 20.

### 2.3 La misma semilla, y la forma de la dependencia

- **Con la misma semilla el resultado es idéntico**, bit a bit, en las 12 combinaciones medidas
  (`N_eff_seed0_repetido_igual: true`). Es reproducibilidad, y es lo que delamor señaló: fuerza la
  comparación.
- **Pero la misma semilla no da "el mismo muestreo" cuando N cambia**, y eso es demostrable sin
  correr: `sample_s0` consume `rng.uniform(0.3, 0.7)` y después `rng.choice(N, n_act)`. El segundo
  consumo **depende de N**, así que dos corridas con seed 0 y N distinto no comparten ni la
  secuencia ni los estados. La seed fija compara **corridas sobre la misma W**, no corridas a
  distinto N.
- **Barrido de `n_runs` a N fijo** (50 → 1600, 20 semillas): `sd × √n` se queda aproximadamente
  constante — N = 20 aleatoria: 3,58 / 3,45 / 3,64 / 3,38 / 2,83 / 3,75; N = 32 aleatoria: 0,89 /
  0,84 / 0,78 / 0,53 / 0,56 / 0,70. Es `sd ∝ n^(−1/2)`, con la constante dependiendo de **la W**
  (de sus masas), no de 2^N.
- **La masa más chica visible es exactamente `1/n`** en las 24 filas del barrido (0,02 a 200 → 0,005;
  a 1600 → 0,00063). Esto es lo que hace que la dependencia de `n_runs` sea **la masa más chica que
  se quiere ver**: es una elección, no una consecuencia de N.

**La dependencia candidata de `n_runs`, para la unidad 2:** la precisión deseada sobre N_eff y la
masa mínima visible. `n ≈ 1/m_min`, y `sd/N_eff ≈ c(W)/√n`. **No** 2^N.

---

## §3 — Unidad 1b: el rebuild como punto de alineación

### 3.1 Tabla 1 — qué se recalcula en el rebuild y qué no

| cantidad con estado | dónde | ¿se recalcula en el rebuild? | de qué depende | si no, por qué |
|---|---|---|---|---|
| COCO: la instancia entera | `monitor_service.py:1277` | **sí** — COCO renace con el ciclo | de la W del ciclo vigente | — |
| COCO `A0` (`fijar_baseline`) | `coco.py:422`, llamado en `:1280` | **sí**, en el instante, sobre **W sola** | de W y de `n_runs`/`seed` | — |
| COCO `A0_simpson` | `coco.py:444` | sí, en el mismo muestreo | ídem | — |
| COCO `_Delta`, `_Delta_leido` | `coco.py:405-407` | sí → ceros | de N | — |
| COCO `_t`, `_history`, `_alpha_trajectory` | `coco.py:410-413` | sí → 0 / vacío | — | — |
| COCO `landscape_history` | `monitor_service.py:1250` | **sí, se descarta explícitamente** | — | decidido: se midió sobre otra W y no es comparable (CP3 2(b)) |
| COCO caché del presente vertical (`_orbitas_sobre_W`, `_orbitas_sobre_eff`) | `coco.py:399`, `:1029-1038` | **sí** — muere con la instancia; y la de `W_coco` se invalida por huella de Δ | de W y de Δ | — |
| COCO `_threshold_scaling` (el default por W) | `coco.py:860-889` | **sí**, una vez por ciclo, con su `A0` | de `N_eff₀`, `F(N)` y la medida de σ₀ | — |
| COCO la vara (los dos umbrales) | `monitor_service.py:1261-1263` | **sí**, se relee por `w_sha` | del segmento de calibrate | — |
| COCO `_rejections_per_device` (β por device) | `coco.py:413` | **sí → se vacía** | de los rechazos acumulados | — (pero ver §3.2, nota) |
| COCO `beta_c_corpus` | `coco.py:696` | **sí** — es función de N y μ_W de la W nueva | de N y μ_W | — |
| Monitor `_A0`, `_N_eff0` | `monitor_service.py:1122-1123` | **sí se resetean** a `None`… pero se **vuelven a fijar una evaluación después**, sobre W + Δ_r de ese texto | de W **y de Δ_r del primer texto** | **no alineada — §3.2** |
| Monitor `_Delta_r`, `_Delta_r_torsion` | `:1120-1121` | sí → ceros | de N | — |
| Monitor `_sigma_por_texto` | `:1125` | sí → `{}` | de los nodos | — |
| Monitor `_n_evaluaciones` (**reloj de `BASIN_DISTANCE_CADA`**) | `:301`, `:1673`, `:1749` | **NO** | del arranque del Monitor | **no alineada**: cuenta desde que se construyó el Monitor, no desde el rebuild. Nadie lo decidió: el comentario sólo explica por qué no se lee del archivo |
| Monitor `_trace_ip_series` (4 series) | `:307`, `:686-693` | **NO** | de la corrida entera | **no alineada**: las series cruzan mesetas, y el punto de cambio se calcula sobre la mezcla. El comentario dice que el punto de cambio "es una propiedad de la serie", así que es deliberado para la serie — pero **no está dicho** qué significa un punto de cambio que cruza un rebuild |
| Monitor `_field_metrics_seconds` | `:297` | NO | — | son tiempos; no mide el campo |
| Monitor `_coco_generacion` | `:368`, `:1282` | NO (incrementa) | — | es el contador del ciclo: así tiene que ser |
| CKMMonitor `_d_ckm_history` | `ckm_monitor.py:606`, `:715` | **sí → `[]`** | de las evaluaciones del ciclo | — |
| CKMMonitor `_ciclos_sin_rebuild`, `_textos_desde_rebuild` | `:706`, `:710` | sí → 0 | — | — |
| Corpus: nodos, W, normalización (`max|raw|`) | `corpus_service.py:754-757` | **sí** — la escala se recalcula entera | de los conteos del corpus | — (pero la escala **cambia de meseta a meseta**: μ_W y β_c no son comparables entre ciclos, y eso ya está declarado como acople casual en `coco.py:690`) |
| Corpus: declaración de extracción, registro del borde | `corpus_service.py:818-823` | sí | del extractor | — |
| Corpus `_compute_cache` | `:758` | sí (el rebuild llama `_compute`) | de la clave del corpus | — |
| `calibrate` | `calibrate.py:290` | **en otro momento** — no se dispara en el rebuild | de W | nadie lo decidió: el rebuild no la llama, y `_vara_del_coco` usa lo que haya para ese `w_sha` |
| `w_version.register` | `corpus_service.py:839` | sí | de W | — |

**Conteo de la tabla 1: 25 filas. Se recalculan en el rebuild: 20. No se recalculan: 4. En otro
momento: 1 (`calibrate`). "No sé": 0.**
**No alineadas (no se recalculan y dependen de algo que cambia en el rebuild): 2** — el reloj de
`BASIN_DISTANCE_CADA` y las series de `trace_ip`. Las otras dos que no se recalculan
(`_field_metrics_seconds`, `_coco_generacion`) no dependen del campo: son tiempos y un contador de
ciclos.

### 3.2 El hallazgo: los dos baselines **no** coinciden en el rebuild

> **Corregido dos veces el mismo día por delamor — ver las CORRECCIÓN y CORRECCIÓN 2 arriba.**
> El criterio no es que coincidan, es que el baseline de Monitor se tome con **Δ_pares
> vacío**; medido, el código no lo cumple en 18 de 23 ciclos. Que no coincidan es
> **correcto**: son los baselines de dos representaciones distintas. Lo que se alinea en el
> rebuild es **W**, y W co-alinea en 209 de 209 evaluaciones. De esta sección sobrevive sólo el
> **momento** en que cada uno toma su baseline, no la diferencia de valores.

**La premisa de la unidad es que ahí Δᴹ = Δᶜ = 0 y los dos W_eff valen Wᵢ. Medido, no es así.**

Leído en el código (`monitor_service.py:440-530`): dentro de **la misma** llamada a `panel()` en la
que W cambió, el orden es (1) `_invalidar_si_W_cambio` pone Δ_r en ceros y `_A0`/`_N_eff0` en `None`;
(2) se calcula la órbita del texto y **los expulsados se suman a Δ_r** (`:500-503`); (3) recién
entonces se llama a `_D_ckm(W)`, que fija `_A0` sobre `_combine_W_Delta(W, Δ_r)`. Así que el baseline
de Monitor queda fijado sobre **W + Δ_r de ese primer texto**, mientras el de COCO quedó fijado sobre
**W sola** en el instante del renacimiento.

**Medido en los tres vivos de la serie 2 que tienen traza** (`process/serie2_caso0_20261116T034400Z`,
`…20261117T230350Z`, `…20261118T061730Z`), en la primera evaluación de cada generación de COCO:

| vivo | ciclos con los dos baselines | iguales | distintos | rango de la diferencia |
|---|---|---|---|---|
| 16 nov | 5 | 2 | 3 | −16,22 % a +21,07 % |
| 17 nov (caso 2) | 11 | 2 | 9 | −1,13 % a +10,48 % |
| 18 nov (caso 3) | 7 | 1 | 6 | −1,20 % a +10,80 % |
| **total** | **23** | **5** | **18** | **−16,22 % a +21,07 %** |

**Y el mecanismo está confirmado, no inferido**: en las **5** evaluaciones donde los baselines son
idénticos, `Delta_r_sum = 0` (ningún expulsado); en las **18** donde difieren, `Delta_r_sum > 0`
(4 a 90). **23 de 23, sin excepción.** `n_runs` es 200 en los dos lados en las 23, así que el
muestreo no es la causa.

Qué significa, dicho sin interpretar: **el rebuild alinea a COCO con Wᵢ, y no alinea a Monitor.** El
baseline de Monitor es el de Wᵢ más la deformación del primer texto del ciclo nuevo, y por eso los
dos `D_ckm` del panel se dividen por denominadores distintos durante todo el ciclo. El docstring de
`_D_ckm` (`monitor_service.py:1429-1437`) ya declara que "lo que queda sin unificar es de dónde sale
el baseline"; lo que no estaba medido es **cuánto** y **que la diferencia es Δ_r del primer texto**.

**Nota, en el sentido inverso:** `_rejections_per_device` **sí** se vacía en el rebuild, y eso hace
que `beta_collective()` sea `None` y `temp_signal` sea `UNKNOWN` al abrir cada ciclo, hasta que los
devices vuelvan a acumular rechazos. Es información que **no depende de W** y se pierde en un punto
definido por W. No lo arreglo; lo declaro.

### 3.3 Tabla 2 — lo que no se puede calcular en el rebuild

| qué | qué necesita | cuándo existe |
|---|---|---|
| `D_ckm` del ciclo nuevo | un `N_eff` del ciclo nuevo contra su propio `A0` | en el rebuild vale **0 por construcción** (A_actual = A0). No es "estable": es que no hay distancia todavía |
| el gradiente de `should_rebuild` | `n + 1 = 4` puntos de `_d_ckm_history`, que se vacía | **4 evaluaciones después** del rebuild. El criterio estructural **no puede disparar** en ese tramo |
| `temp_signal` / `beta_collective` | rechazos acumulados por device, que se vacían | cuando al menos un device vuelve a tener `fi` estimable (§3.2) |
| `basin_distance` | que `_n_evaluaciones % 5 == 0` | en un instante que **no tiene relación con el rebuild** (§3.1) |
| el punto de cambio de `trace_ip` | una serie larga | existe, pero mezcla mesetas (§3.1) |
| la calibración de la W nueva | correr `calibrate` sobre Wᵢ | no se corre en el rebuild; si no hay entrada para ese `w_sha`, rige el default escalado |
| `D_max` y el piso | `A0` y N | **sí se pueden** calcular en el rebuild, y se calculan (`coco.py:889`). Van acá para dejar dicho que no son de esta tabla |

### 3.4 Tabla 3 — `should_rebuild` y el rebuild

**Las que entran a la decisión** (`ckm_monitor.py:629-645`, tres criterios que votan):

| variable | dónde | dependencia |
|---|---|---|
| gradiente de `D_ckm` sostenido `n = 3` | `corpus_service.py:329` | de las 4 últimas evaluaciones del ciclo; `n = 3` es **fijo y sin fuente medida** |
| `_textos_desde_rebuild >= REBUILD_EVERY` | `ckm_monitor.py:636` | del volumen; 10, declarado |
| `_ciclos_sin_rebuild >= MAX_CICLOS` | `:644` | del tiempo; 10, **declarado provisional** |
| las dos compuertas de `no_rebuild_reason` | `corpus_service.py` | de `min_texts` y `min_devices_first_w` |

**Las que cambian el campo o su medición y NO disparan rebuild:**

| variable | por qué cambia el campo o su medición | dependencia |
|---|---|---|
| Δ_r de Monitor | entra a `W_eff`, con la que se mide todo | de los expulsados de cada texto |
| Δ de COCO (compresiones) | `W_eff` de COCO se mueve en cada STOP | de α y de los STOP |
| la escala de normalización de W (`max|raw|`) | cambia μ_W y β_c | de los conteos; **cambia en el rebuild**, no lo dispara |
| `_rejections_per_device` | mueve β_collective y `temp_signal` | de los rechazos |
| la llegada o salida de un device | mueve β_collective y el presente vertical por autor | del canal |
| una calibración nueva para el `w_sha` vigente | **cambia los dos umbrales de COCO a mitad de ciclo** | de cuándo corrió `calibrate` |
| `sampling_mode` | cambia qué masas se miden, y con ellas N_eff, F(N) y D_max | declarado por corrida |

**Conteo de la unidad 1b: 2 reglas no alineadas** (el reloj de `BASIN_DISTANCE_CADA` y las series de
`trace_ip`), **más 1 desalineación de baselines medida** (§3.2), que es de otra clase: ahí las dos se
recalculan, y lo que no coincide es **sobre qué**.

---

## §4 — Divergencia: `D_max` presentado como cota de `D_ckm`

No la corregí (orden del texto 43). Dónde lo dice el repo hoy, leído en el momento:

- `services/landscape_engine.py:640` — *"Ese número es **el techo de `D_ckm`** para esa W"*.
- `services/landscape_engine.py:680` — *"**El techo de `D_ckm` para esta W:** `D_max = 1 − ln F(N) / ln N_eff₀`"*.
- `services/coco.py:872-874` — *"el campo no tiene hacia dónde degradarse y **ningún umbral positivo es alcanzable**"*.
- `services/coco.py:920-923` — la `causa` de `below_collapse_floor`, con el mismo texto.
- `registers/REG_iap_serie2_caso3_v1.md:74-75` — *"no había `D_ckm` positivo alcanzable"*.

**Lo medido, leído de los dos REG hoy:** caso 2, `D_ckm` **máximo +0,028** con `D_max < 0` en las 106
(`REG_iap_serie2_caso2_v1.md:70`); caso 3, `D_ckm` de −0,146 a **+0,039** con `D_max` de −0,374 a
−0,313 en las 61 (`REG_iap_serie2_caso3_v1.md:68-70`). Hubo `D_ckm` positivo con techo negativo: el
techo no es techo.

**Por qué, en una línea, y es lo que hace falta para la unidad 2:** `D_max` se calcula con el `N_eff`
del extremo de colapso de `calibrate` —una W donde todos los acoplamientos son iguales—, y el `D_ckm`
del vivo se mide sobre `W + Δ_r`, que **no es esa W**. Son dos campos distintos, así que el valor de
uno no acota al otro. **No lo uso como techo en ninguna fila de este reporte.**

---

## §5 — Fuera del árbol

Tres cosas que no caen en ninguna rama de la TASK.

1. **~~Con impacto~~ — la desalineación de los baselines (§3.2). CORREGIDO por delamor: no es
   una desalineación, ver la CORRECCIÓN arriba. Este punto no tiene impacto y no dispara nada.** Cae "dentro" de la tabla 1 como fila,
   pero la rama prevista era "se recalcula / no se recalcula", y acá **las dos se recalculan y no
   coinciden**. Es una tercera cosa, y es exactamente lo que la unidad preguntaba. **A1.PAUSA por
   esto.**
2. **Sin impacto para el sondeo — un rebuild con `ocurrio: true` no siempre cambia W.** Medido: 5 /
   12 / 7 rebuilds ocurridos contra 4 / 10 / 6 cambios de `w_sha` en la traza. Uno por vivo "ocurre"
   sin cambiar W, y entonces **no abre ciclo y no es un punto de alineación**. Lo anoto y sigo.
3. **Sin impacto — la banda 0.3–0.7 no tiene nombre** (tensión 2 del paso 0). Es un default sin
   constante, así que no se puede ni declarar ni declararle una dependencia sin tocar el código.

## §6 — Lo que no sé

- **Qué cantidad del sistema fijaría `ALPHA_STAR`, `ALPHA_MIN`/`ALPHA_MAX` y `gamma`.** Leí sus
  comentarios y no encontré ninguna medición ni REG que los ate a algo. No elegí la rama más
  parecida.
- **Si la mezcla de mesetas en `trace_ip` es deliberada.** El comentario dice que el punto de cambio
  es una propiedad de la serie, lo que explica **que se acumule**, pero no dice qué significa un
  punto de cambio que cruza un rebuild. No lo clasifico como decidido ni como olvidado.
- **Si el reloj de `BASIN_DISTANCE_CADA` desalineado tiene algún efecto sobre lo que se afirma.**
  `basin_distance` es analytics —no regula nada—, así que la desalineación no cambia ninguna
  decisión; lo que no sé es si cambia alguna lectura de las que se hacen sobre esas filas.
- **Si `calibrate` debería correr en el rebuild.** Es la fila "en otro momento" de la tabla 1. No
  encontré ninguna decisión que diga ni que sí ni que no.

---

**A1.PAUSA.** ~~Lo que la dispara es §5.1: la premisa de la unidad 1b no se sostiene como está
escrita, y el hallazgo (18 de 23 ciclos con baselines distintos, mecanismo confirmado 23/23) toca de
qué se divide `D_ckm`, que es E3.~~ **Esa base se cayó con la corrección de delamor de las 20:21
UTC**: la diferencia de baselines es correcta, y lo que se alinea —W— co-alinea en 209 de 209. **No
hay nada de E3 acá y la pausa no tiene esa base.** La A1.PAUSA del cierre de la unidad sigue, pero
por lo que la unidad misma pide (cerrar sondeo y esperar el OK para la unidad 2), no por un hallazgo.
No toqué nada.

---

## CORRECCIÓN 5 — 18 nov 2026 (20:51 UTC / 17:51 GMT−3): los vivos no se agrupan

**delamor:** *«si es un vivo anterior a la funcionalidad, bueno no estará»* · *«leer cada cosa en su
MARCO fechado»* · *«los vivos no son comparables»* · *«no son determinísticos ni reproducibles, son
vivos»* · *«hay LLMs de verdad»*.

**Qué hice mal.** Agrupé los tres vivos como si fueran **réplicas** del mismo experimento, y di
números cruzados. Un vivo es un **evento**, no una muestra: hay LLMs de verdad decidiendo adentro,
así que no es determinístico ni reproducible. **Retiro estos números como números**, y la palabra
«réplica» con ellos:

- «los baselines difieren en **18 de 23** ciclos»;
- «**209 de 209** evaluaciones con `w_matches`»;
- «**6 superan, 4 ambiguas, 8 dentro del muestreo**» como un solo conteo;
- «mecanismo confirmado **23 de 23**».

Lo observado sigue siendo cierto **dentro de cada vivo**. Lo que no vale es la suma.

### Los tres marcos, medidos — son tres instrumentos distintos

| vivo | evaluaciones | N_eff₀ | compresiones | `basin_distance` | `threshold_origin` |
|---|---|---|---|---|---|
| **16 nov** | 42 | **3,457–10,460** | **6** | **0** — la compuerta no existía | **ausente** — el campo no existía |
| **17 nov** | 106 | 1,997–2,209 | 0 | **106 de 106**, sin compuerta | **ausente** |
| **18 nov** | 61 | 1,987–2,236 | 0 | **12 de 61**, compuerta 1-de-5 | `valor_de_arranque` en 61 |

Las dos ausencias **no son huecos**: son vivos anteriores a la funcionalidad. El 1-de-5 nació de la
medición del vivo del 17 y el `threshold_origin` entró con el texto 41, también el 17. **No son tres
corridas de un instrumento: son tres instrumentos.** Y el campo tampoco es el mismo — el del 16 nov
es el único con N_eff₀ por encima de `F(20)` y el único que comprimió.

### Lo observado, por vivo y en su marco

| | 16 nov | 17 nov | 18 nov |
|---|---|---|---|
| ciclos con los dos baselines | 5 | 11 | 7 |
| con baseline distinto | 3 | 9 | 6 |
| `Δ_r = 0` ⟺ baselines iguales | 5 de 5 | 11 de 11 | 7 de 7 |
| contra 2 sd: supera / ambigua / dentro / nula | 3 / 0 / 0 / 2 | 1 / 2 / 6 / 2 | 2 / 2 / 2 / 1 |
| sd de la diferencia | 5,2–7,9 % | 1,1–2,2 % | 1,2–2,7 % |
| `w_matches` | 42 de 42 | 106 de 106 | 61 de 61 |
| W colgadas / evaluadas | 5 / 5 | 12 / **11** | 7 / 7 |
| los dos `D_ckm` difieren, sin comprimir | 25 de 36 | 86 de 106 | 58 de 61 |

### Qué sí es determinístico, y por eso se sostiene como está

- **El engine es uno** (CORRECCIÓN 4 §1): código y W sintéticas. Las dos puertas dan el mismo
  número, 18 de 18.
- **La forma cerrada de `n_runs`** y su verificación (unidad 2 §2): W fijas, semillas variadas.
- **Las `sd` de la diferencia**: varían **la semilla sobre una W fija**, tomada de cada vivo. Son
  mediciones **sobre el estimador**, no sobre el vivo, y son reproducibles. Por eso la clasificación
  contra 2 sd vale — **pero vivo por vivo**, con la `sd` de esa W, como está en la tabla de arriba y
  no como la sumé.

**La regla que me faltaba, anotada:** un conteo que cruza vivos no es un conteo. Cada vivo se lee en
su marco fechado, con el instrumento que tenía ese día.

### Y lo que faltaba decir: entre los vivos el código cambia

**delamor:** *«y todo ello, sin mencionar que se aplican fixes, o nuevas funcionalidades al código»*
· *«son series de TESTING del INSTRUMENTO»*.

Medido con `git log` sobre `services/` y `iap_chatroom/`:

- **entre el vivo del 16 y el del 17: 3 commits** que tocaron el instrumento — las dos unidades de
  `TASK_metrics_integration_v1` (las métricas de CRITERIOS adentro, las dos medidas, SALAMANCA, Neel
  y `trace_ip`) y el arranque del 17;
- **entre el del 17 y el del 18: 3 commits** — el texto 39 (`3d26b9d`, el default de COCO escalado a
  cada W y el piso declarado), el texto 42 (`cebe655`, α como rango y el origen del umbral) y la
  verificación de COCO como comando.

**Seis commits al instrumento en dos días, entre tres vivos.** Así que mi tabla de marcos **no es la
lista de diferencias**: es el subconjunto que medí porque lo encontré en la traza (la compuerta de
`basin_distance` y el `threshold_origin`). Hay más, y no las enumeré.

**Lo que esto es, y es la razón por la que no se agrupan:** la serie IAP es **testing del
instrumento**. Cada vivo prueba el instrumento del día; los cambios entre vivos son **el producto de
la serie**, no ruido. El paper lo declara, y es la regla que pasé por encima — **§4.2.4**: *«The IAP
series (§7) ran under **instrument conditions that differ from the current instrument**, and **none
of its observations is promoted to a premise**»*. Y **§7.5** es *«What the Series Does Not
Establish»*.
