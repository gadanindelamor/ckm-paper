# REG_iap_serie2_caso0_intento6 — serie2_caso0, intento 6

> **Aprobado por delamor antes de escribirse** (6 nov 2026, en el chat: *"EL REG que vas a escribir, lo apruebo ahora. pasa de borrador a registers"*, y *"sin leerlo.. así de simple lo leo ya registrado"*). Por eso nace en `registers/` y no hay etapa de borrador en `docs/`. La regla general sigue siendo la otra: un REG nuevo va como borrador afuera, salvo orden de delamor. Ésta es la orden.

Lo escribe Code (Claude Opus 5) en el Codespace el 6 nov 2026, por el texto para Code 26
(`docs/opus/TEXTO_PARA_CODE_26_REPO_CKM_caso0_intento6_vivo_instrumento_24_25_06nov2026.md`),
punto (3). Estructura tomada de `registers/REG_iap_serie2_caso0_intento5_v1.md`.
**No interpreta**: lo que no se midió no está, y dice que no está.

| | |
|---|---|
| corrida | `experiments/serie2_caso0_20261106T043301Z_log.json`, copiado a `experiments/serie2_caso0_intento6_log.json` |
| `repo_commit` del log | `6bb0a086746794021163037ecb7837ddca0c8de9` |
| modo | `ZERO_SHOT`, corpus de partida 0, sin seed, sin agentes, sin coordinador |
| duración real | **1203,54 s** (`DURATION = 1200`), de 04:33:01 a 04:54 UTC |
| estado | `process/state_S2-C0_intento6_20261106T043301Z/` — **trackeado**, copiado al cerrar |
| datos de este REG | `experiments/registro_intento6_resultado.json`, de `experiments/registro_intento6.py` |
| máquina | AMD EPYC 7763 64-Core, `nproc` 2, Python 3.12.1, numpy 2.4.6 |
| orden | delamor, 6 nov, en el chat: *"SI. .CONFIRMO, ejucutar el VIVO"* |

## 1. Para qué corrió, y qué cambió respecto del intento 5

Para qué, declarado por el texto 26: **probar en vivo, con devices reales, lo que los textos 24 y 25
cambiaron en el instrumento y que sólo se había probado en la suite y en la simulación acotada** —
Simpson al lado del plug-in, el segmento de `calibrate` persistido y leído por Monitor como contexto,
el rebuild que no repite la extracción, el presente vertical medido, y la regla de empate con ε. **Es
una prueba del instrumento, no un hallazgo sobre el campo.** Sin predecir el resultado.

Lo que cambió, medido con `git log` y `git diff` entre el `repo_commit` del intento 5 (`180844e`) y
HEAD, sobre `iap_chatroom/`, `services/` y el driver:

| | intento 5 | intento 6 |
|---|---|---|
| commits que tocan `iap_chatroom/` o `services/` | — | **8**, todos de los textos 24 y 25 |
| `iap_chatroom/ckm_monitor.py` | — | **1 archivo, +67** líneas |
| `services/` | — | **8 archivos, +1.180 / −59** (con `ckm_monitor.py`: 9 archivos, +1.247 / −59) |
| el caso (`tests/test_caso_serie2_caso0.py`) | — | **sin cambios** (`git log` entre los dos commits no devuelve nada) |
| el driver (`correr_caso0.sh`) | — | **sin cambios**, ídem |
| `DURATION` / `POLL_INTERVAL` | 1200 / 5,0 | **iguales**: 1200 / 5,0 |
| los cuatro modelos, la consigna, las ventanas | — | **iguales** |
| muestreo de los tres (Monitor, COCO, `calibrate`) | 200 / seed 0 / uniforme | **iguales**, `declared_by = None` y `propios = []` en los tres |

**El caso no cambió. Cambió el instrumento.** Es la condición que el texto 26 pedía antes de correr.

## 2. Los números

| | intento 4 | intento 5 | **intento 6** |
|---|---|---|---|
| duración real | 1204,04 s | 1204,67 s | **1203,54 s** |
| mensajes en el canal | 98 | 44 | **68** (4 son joins SYSTEM, que no entran al corpus) |
| corpus (textos) | 94 | 40 | **64** |
| nodos de la W final | — | — | **20** |
| evaluaciones de Monitor | 65 | 11 | **35** |
| evaluaciones recibidas por COCO | — | 11 | **35** |
| generaciones de COCO | 7 | 1 | **4** |
| decisiones de rebuild registradas | 31 | 26 | **28** |
| de ésas, que movieron W | 7 | 2 | **4** (`bootstrap` en 30 textos; `volumen` en 40, 50 y 60) |
| llamadas a LLM | 288 | 221 | **260** |
| errores `429` | 0 | 0 | **0** |
| errores fatales | 1 (device B) | 0 | **0** |
| calibraciones registradas | 7 | 1 | **4** (una por `w_sha`) |
| evaluaciones sin registro de calibración | 0 | 0 | **0** |
| `triggers` de COCO | 0 | 0 | **0** |
| `D_ckm` al cerrar | — | 0,0 | **−0,3888** (`temp_signal` `TOO_COLD`) |
| `Σ Δ_r` de toda la corrida | 3880,0 | 0,0 | **1348,0** |
| `Σ n_aceptados` / `Σ n_expulsados` | — | 745 / 0 | **0 / 120** |

`channel_ticks.jsonl`: 568 líneas; **tick final 1260**. Corpus al cerrar: `operational`, 4 ciclos sin
rebuild, 4 textos desde el último.

**El preflight corrió dos veces**, y las dos dan `todos_responden = True`: una la hace el script
(`correr_caso0.sh`, paso 4/5) y otra el propio caso dentro de `correr()`. Son **8 llamadas**, no 4,
aparte de las 260 de los devices.

| | A `gpt-oss-120b` | B `gemini-3.5-flash-lite` | C `gpt-oss-20b` | D `qwen3.8-27b` |
|---|---|---|---|---|
| el del script (stdout) | 0,380 s | 0,785 s | 0,366 s | 0,289 s |
| **el del caso (en el log)** | 0,334 s | 0,585 s | 0,444 s | **30,963 s** |

**La latencia de 30,963 s de device_d está en el log y es ~70 veces la del segundo más lento.** Es el
mismo device que después hizo 3 vueltas y salió con `LEAVE` a los 11,6 s (§2). Las dos cosas se
registran; **que una tenga que ver con la otra, este REG no lo dice.** No se puede: la latencia de
cada llamada durante la corrida **no se registra**. Buscado el 6 nov 2026 sobre los 11 archivos del
estado preservado por las claves que contienen `latenc`, `elapsed`, `duration`, `ms_` o `_ms`: la
única que aparece es `duration_s` (43 veces, los `run_start` y las calibraciones). `device_decisions`
tiene `tick_observation` y `tick_action`, que dan la vuelta en ticks (§11), no la llamada.

**El canal, por emisor:** 4 joins SYSTEM + device_c 29 + device_a 23 + device_b 11 + device_d 1 = 68.
**Ningún mensaje humano**: la UI estuvo abierta durante el vivo y no se publicó por ella (verificado
sobre `channel_messages.jsonl`: 0 registros con `human`). El ZERO_SHOT quedó limpio.

### Por device

| device | modelo | vueltas | llamadas | errores | 429 | ilegibles | `write_failures` | decisiones | s/vuelta | segundos |
|---|---|---|---|---|---|---|---|---|---|---|
| device_a | groq `openai/gpt-oss-120b` | 214 | 81 | 0 | 0 | 0 | 0 | INTERACT 23 · OP_SILENCE 35 · SKIP 156 | 5,623 | 1203,3 |
| device_b | gemini `gemini-3.5-flash-lite` | 223 | 81 | 0 | 0 | 0 | 0 | INTERACT 11 · OP_SILENCE 59 · SKIP 153 | 5,392 | 1202,4 |
| device_c | groq `openai/gpt-oss-20b` | 210 | 94 | 0 | 0 | **2** | 0 | INTERACT 29 · OP_SILENCE 34 · SKIP 145 · **UNKNOWN 2** | 5,728 | 1202,9 |
| device_d | groq `qwen/qwen3.8-27b` | **3** | 4 | 0 | 0 | 0 | 0 | INTERACT 1 · OP_SILENCE 1 · **LEAVE 1** | 3,880 | **11,6** |

**Ningún device se cayó.** `errores_llm = 0`, `errores = []` y `write_failures = 0` en los cuatro, y
`errores_fatales = []` en el driver. Los 2 `ilegibles` de device_c son de causa `respuesta_ilegible`
y dieron las 2 decisiones `UNKNOWN`.

**device_d salió por su propia decisión**, otra vez: `LEAVE` en la **vuelta 3**, tick 68, a los 11,6 s,
con `left_by_own_decision = True` y `cut_by_end_of_case = False` en su `run_end`. En el intento 5 había
salido en la vuelta 10, tick 90, a los 69 s. No es una caída: es la decisión que el caso le deja tomar.

## 3. Las calibraciones

**Cuatro, una por cada W** — es la primera corrida de la serie donde quedan registradas todas, porque
el segmento de `calibrate` las persiste por `w_sha` (texto 24, 3c). Las cuatro, **`no_calibrado`** con
causa **`no_se_para`** y `valores = {}`: ninguna entregó un número.

| orden | `w_sha` | W viva al calibrar | `n_eff` λ=0 | `n_eff` λ=1 | **margen muestreado** | `duration_s` |
|---|---|---|---|---|---|---|
| 0 | `2c99a38c` | `None` (el origen) | 2,018775 | 2,436944 | **−0,267981** | 0,0787 |
| 1 | `97841d3d` | `2c99a38c` | 2,018775 | 2,436944 | **−0,267981** | 0,0826 |
| 2 | `148ad839` | `97841d3d` | 2,081815 | 2,436944 | **−0,214806** | 0,0960 |
| 3 | `6d4dd044` | `148ad839` | 2,018775 | 2,436944 | **−0,267981** | 0,0959 |

Las cuatro: `n_runs` 200, `seed` 0, `declared_by` `None`, `propios` `[]`, grilla λ
`[0,0 · 0,25 · 0,5 · 0,75 · 1,0]`, `n_evaluaciones` 5, `blocking` **True**, `N = 20` (par),
`curva_monotona` **False**, `colapso_es_el_maximo` **False**, `d_max = 0,0` en λ=0.

La curva de la vigente (`6d4dd044`), como la registró `calibrate`:

| λ | `n_eff` | `d_ckm` | `frac_rec` |
|---|---|---|---|
| 0,00 | 2,018775 | 0,000000 | 1,000000 |
| 0,25 | 2,038528 | −0,013861 | 1,009785 |
| 0,50 | 2,124947 | −0,072963 | 1,052592 |
| 0,75 | 2,436944 | −0,267981 | 1,207140 |
| 1,00 | 2,436944 | −0,267981 | 1,207140 |

### Tres W distintas dan la misma curva muestreada, y por qué

Las calibraciones 0, 1 y 3 dan `n_eff`, `d_ckm`, `frac_rec` y margen **idénticos bit a bit** sobre
tres W **distintas** (sus `N_eff0` exactos difieren: 2,013267 · 2,021578 · 2,017680). **No es un
error del registro.** Medido sobre cada W con `landscape_engine.basin_counts(n_runs=200, seed=0)`:

| `w_sha` | cuencas tocadas por las 200 muestras | cuentas | Σm̂² | `n_eff` plug-in |
|---|---|---|---|---|
| `2c99a38c` | 3 | `[102, 97, 1]` | 0,495350 | 2,018774603815484 |
| `97841d3d` | 3 | `[102, 97, 1]` | 0,495350 | 2,018774603815484 |
| `148ad839` | **6** | `[99, 97, 1, 1, 1, 1]` | 0,480350 | 2,081815342979078 |
| `6d4dd044` | 3 | `[102, 97, 1]` | 0,495350 | 2,018774603815484 |

Las tres mandan las 200 muestras al **mismo vector de cuencas**, así que el plug-in
(1/Σm̂², con m̂ = k/200) da el mismo número hasta el último bit: (102²+97²+1²)/200² = 19814/40000 =
0,495350. Es la resolución del estimador a 200 muestras sobre este campo, medida. **Qué significa, no
lo dice este REG.**

### El margen exacto y ε, por enumeración de los 2^20 estados

Las cuatro W se reconstruyen desde los prefijos del corpus y **se verifican contra su sha**
(`simpson_en_las_curvas.w_por_sha`): **0 no recomputables**. La enumeración del paso del código está
verificada contra `relax_orbit` real, **500/500 en las cuatro**.

| `w_sha` | textos | `N_eff0` muestreado 200/0 | **`N_eff0` exacto** | `F(20)` | **m exacto** | ¿separa? | α | órbitas | autoconj. | período máx |
|---|---|---|---|---|---|---|---|---|---|---|
| `2c99a38c` | 30 | 2,018775 | **2,013267** | 2,612244 | **−0,372200** | **no** | 0,002323 | 433 | 363 | 2 |
| `97841d3d` | 40 | 2,018775 | **2,021578** | 2,612244 | **−0,364169** | **no** | 0,002231 | 199 | 97 | 2 |
| `148ad839` | 50 | 2,081815 | **2,133563** | 2,612244 | **−0,267113** | **no** | 0,001519 | 269 | 213 | 2 |
| `6d4dd044` | 60 | 2,018775 | **2,017680** | 2,612244 | **−0,367921** | **no** | 0,002040 | 186 | 128 | 2 |

**Las cuatro coinciden en el veredicto con lo muestreado:** no separa, con el margen exacto del mismo
signo que el muestreado en las cuatro. α ≤ 2/3 en las cuatro.

**El paso del código y la aritmética exacta dan el mismo `N_eff0`, bit a bit, en las cuatro.** Eso
**no** es una coincidencia y **no** es comparable con el intento 5, donde las dos columnas diferían
(2,056066 contra 2,045826): desde el texto 25 (5 nov) el modo `"codigo"` de `margen_exacto_14W`
**aplica ε**, y por eso ya no se separa del exacto. Está escrito en el docstring de `siguiente()`.
**La columna cambió de significado entre un intento y el otro.**

## 4. ε y el paso del código (texto 25, punto 1) — en vivo

| `w_sha` | ε = 2·N·u·maxᵢΣⱼ\|Wᵢⱼ\| | máx \|h_float − h_exacto\| | mín \|h\| exacto no nulo | ¿ε cabe en el hueco? | empates exactos (estado·nodo) | estados con algún empate |
|---|---|---|---|---|---|---|
| `2c99a38c` | 4,385e−14 | 0,000e+00 | 1,250e−01 | **sí** | 527.248 | 383.900 |
| `97841d3d` | 4,163e−14 | 0,000e+00 | 1,250e−01 | **sí** | 959.116 | 592.374 |
| `148ad839` | 4,145e−14 | 1,776e−15 | 1,111e−01 | **sí** | 658.636 | 476.582 |
| `6d4dd044` | 4,046e−14 | 9,992e−16 | 1,111e−01 | **sí** | 822.896 | 540.442 |

De los **1.048.576** estados de cada W, cuántos terminan en un sucesor distinto del exacto:

| `w_sha` | **sin** ε | **con** ε |
|---|---|---|
| `2c99a38c` | 0 | **0** |
| `97841d3d` | 0 | **0** |
| `148ad839` | **202.294** (19,3 %) | **0** |
| `6d4dd044` | **193.396** (18,4 %) | **0** |

**ε cabe en el hueco en 4 de 4, y con ε el paso del código coincide con el exacto en 4 de 4.** En las
dos W donde el error del float es cero, el paso sin ε ya coincidía; en las dos donde no lo es, sin ε
difería en casi un quinto del espacio de estados. Es el mismo efecto que el texto 25 midió sobre las
16 W de `calibrate`, ahora sobre W nacidas de un vivo.

## 5. Los dos estimadores, del mismo muestreo (texto 24, punto 2d)

| | Monitor | COCO |
|---|---|---|
| evaluaciones | **35** | **35** |
| con los dos estimadores | **35** | **35** |
| Simpson ausente | **0** | **0** |
| causas de ausencia | ninguna (`None` en las 35) | ninguna |
| `estimador_n_eff` declarado | `plugin` en las 35 | `plugin` en las 35 |
| Simpson − plug-in, mínimo | **+0,0103** | **+0,0103** |
| Simpson − plug-in, máximo | **+0,0269** | **+0,0269** |
| ¿Simpson ≥ plug-in siempre? | **sí** | **sí** |

Al cerrar: `N_eff` 2,6529 (plug-in) y 2,6751 (Simpson); `N_eff0` 2,0188 y 2,0292. Los dos salen del
**mismo muestreo** (`n_runs` 200, `uniform`, `config_id 9f37e86e…`). **El operativo sigue siendo el
plug-in**: Simpson viaja al lado y no regula nada.

## 6. El segmento de `calibrate`, leído por Monitor como contexto (texto 24, punto 3c)

| | valor |
|---|---|
| archivo | `calibrate_segment.json`, en el `state_dir` |
| entradas | **4**, una por `w_sha`, en orden de registro (0 a 3) |
| ¿una sola por `w_sha`? | **sí** — ninguna pisó a la anterior |
| evaluaciones de Monitor con `contexto_calibrate` | **35 de 35** |
| **`usado_para_regular`** | **`False` en las 35** |
| `cuantas_en_el_segmento` visto por Monitor | 1, 2, 3 y 4, según el momento |
| `calibrate_segment_error` al cerrar | `None` |

**Esto es lo que el intento 5 no podía tener.** Allá, lo que quedaba persistido de una calibración era
lo que alguien hubiera copiado a un archivo, y una tercera calibración habría borrado a la segunda sin
dejar traza (§10 del REG del intento 5). Acá las cuatro están, por `w_sha`, en un archivo del estado.

**Lo que se observó y queda declarado, fechado el 6 nov 2026:** `calibrate_segment.json` **no está en
`ARCHIVOS_DE_ESTADO`** (`tests/../test_caso_serie2_caso0.py:452`), que es la lista que el `--reset`
preserva. El `--reset` del próximo vivo **no lo va a mover a `process/`**, y el archivo va a quedar en
el `state_dir` para la corrida siguiente. La copia de este intento sí lo tiene, porque se copió el
directorio entero. **No se arregló**: se declara donde se observa.

## 7. El presente vertical (texto 24, punto 5)

Presente en **35 de 35** evaluaciones, con **`usado_para_regular = False` en las 35**.

| | valor |
|---|---|
| `D_vertical`, rango en la corrida | de **−1,2372** a **+1,0000** |
| `D_vertical` al cerrar | **−0,9792** |
| `N_eff_vertical` sobre W, al cerrar | **1,0650** (Simpson 1,0661) |
| `N_eff_vertical` sobre W_coco, al cerrar | **1,1327** (Simpson 1,1351) |
| cuencas al cerrar, sobre W | 3 órbitas, cuentas `[62, 1, 1]`, masa máxima 0,96875 |
| cuencas al cerrar, sobre W_coco | 2 órbitas, cuentas `[60, 4]`, masa máxima 0,9375 |
| σ distintos | 59 de 64 textos |
| órbitas calculadas en el acto / reusadas | sobre W: 1 / 63 · sobre W_coco: 59 / 5 |

Los sesgos que el propio panel declara se registran tal como vienen: *el diseño tiene un objetivo*;
*cada texto pesa uno*; *σ sale de la presencia de nodos, no del significado*; *con corpus chico la
medida es gruesa*; *es lo que cada texto haría hoy, no lo que pasó*.

## 8. El rebuild (texto 24, punto 4)

**Cuatro rebuilds, los cuatro movieron W.** 28 decisiones registradas; las que no ocurrieron tienen
`motivo_no_rebuild: "corpus_en_acumulacion"`.

| t | tick | causa | corpus | W antes → después |
|---|---|---|---|---|
| 24 | 199 | **`bootstrap`** | 30 | — → `2c99a38c` |
| 25 | 265 | `volumen` | 40 | `2c99a38c` → `97841d3d` |
| 26 | 727 | `volumen` | 50 | `97841d3d` → `148ad839` |
| 27 | 987 | `volumen` | 60 | `148ad839` → `6d4dd044` |

La línea del `bootstrap`:

```json
{"series": "S2", "case": "S2-C0", "t": 24, "ts": 1793939799.054985, "tick": 199,
 "reloj": "channel", "causa": "bootstrap", "ocurrio": true, "motivo_no_rebuild": null,
 "w_sha_antes": null, "w_sha_despues": "2c99a38c30d9…", "w_cambio": true,
 "corpus_size": 30, "message_count": 33, "ciclos_sin_rebuild": 33, "n_puntos_d_ckm": 0}
```

**Cuántas extracciones hizo cada rebuild: NO SE MIDIÓ, y es lo único del texto 26 que quedó sin
medir.** Los contadores `_compute_calculos` y `_compute_reusos` son atributos de la instancia de
`CorpusService` y **nadie los persiste**: no están en el panel, ni en el log del driver, ni en ninguno
de los 11 archivos del `state_dir` (verificado el 6 nov 2026 por búsqueda sobre los 11). Vivían en el
proceso del server, que se apagó al cerrar el caso. Hoy eso se mide sólo en
`tests/test_no_repetir_la_extraccion.py`. **Es justamente lo que la simulación del texto 24 sí podía
ver, porque corría dentro del mismo proceso.** No se arregló: se declara.

## 9. La vara de COCO, en cada evaluación

Las **35** evaluaciones, idénticas entre sí:

| | valor |
|---|---|
| `D_CKM_THRESHOLD` / `FRAC_REC_MIN` | **0,4 / 0,6** (las 35) |
| `source` | **`default`** (las 35) |
| `calibrated` | **False** (las 35) |
| `provenance` de los dos | **`DECLARED`** (las 35) |
| `source` del origen | `"default de coco.py — no_calibrado:no_se_para"` |
| `causa` | `no_calibrado:no_se_para` (las 35) |
| ¿`w_sha_del_registro` es el de la W que COCO juzgó? | **sí, en las 35** |
| `w_matches` (COCO contra Monitor) | **True** en las 35 |
| `w_sha_match` del registro | **`false`** en las 35 |
| `triggers` | **0** |
| generaciones | 1 (11 evaluaciones) · 2 (10) · 3 (10) · 4 (4) |

**La colisión de `w_sha_match` ya está decidida y se registra como está**: el campo dice `false`
mientras el `w_sha_del_registro` **es** el de la W juzgada. Está escrito en `ckm_monitor.py:787` —
delamor marcó como sesgo de control el arreglo que se proponía. Acá queda la medición: en este vivo
el valor `false` corresponde, en las 35, a la situación en que **sí** coincide. Es el mismo
resultado que el intento 5, con 35 evaluaciones en lugar de 11.

## 10. La torsión

De `monitor_trajectory.jsonl`, por evaluación. **Las siete claves están las siete en las 35**
(`claves_ausentes`: ninguna).

| | intento 5 | **intento 6** |
|---|---|---|
| evaluaciones | 11 | **35** |
| de período 2 | 0 | **0** (`periodo_orbita = 1` en las 35) |
| con `n_torsion > 0` | 0 | **0** |
| Σ `n_aceptados` | 745 | **0** |
| Σ `n_expulsados` | 0 | **120** |
| Σ `n_torsion` | 0 | **0** |
| Σ `Delta_r_sum` | 0,0 | **1348,0** |
| Σ `Delta_r_torsion_sum` | 0,0 | **0,0** |

**La contrafáctica no va**, por el punto 4b del texto 20: no hay torsión > 0 en ninguna evaluación.
La relación entre aceptados y expulsados se **invirtió** respecto del intento 5 (745/0 contra 0/120),
y `Σ Δ_r` pasó de 0,0 a 1348,0. **Por qué, no lo dice este REG.**

## 11. Los tiempos, de la máquina declarada

AMD EPYC 7763 64-Core, `nproc` **2**. Tick del canal **1,0 s**; `POLL_INTERVAL` declarado por el caso
**5,0 s** (no 2,0: el 2,0 es el default de `autonomous_device.py`, y este caso declara 5,0).

| | valor |
|---|---|
| duración de cada calibración | **0,0787 · 0,0826 · 0,0960 · 0,0959 s** — las cuatro **debajo del tick**, con `blocking = True` |
| intervalo entre evaluaciones de Monitor | n = 34; mín **0,218 s**, máx **227,34 s**, media **27,91 s** |
| paso entre vueltas, en ticks (a/b/c/d) | media 5,86 · 5,63 · 5,98 · 23,0 — mín 5 en los cuatro, contra `poll_interval` 5,0 s |
| vuelta de observación a acción, en ticks | a: 1–15 (media 4,74) · b: 1–3 (1,64) · c: 0–15 (4,17) · d: 0–1 (0,5) |
| segundos por vuelta (del `ritmo_observado`) | 5,623 · 5,392 · 5,728 · 3,880 |

**Lo que el instrumento NO registra, verificado el 6 nov 2026:** la **duración** de cada evaluación de
Monitor, la de cada evaluación de COCO, y la de cada vuelta de device. El `duration_s` de
`device_log.jsonl` está en el `run_start` y es el **presupuesto declarado** (1200), no lo transcurrido.
Lo que sí hay: el `duration_s` de cada calibración, el `ritmo_observado` de cada device en su
`run_end`, y los ticks del canal. **El intervalo entre evaluaciones no es la duración**: incluye la
espera, y por eso va con su nombre.

## 12. Cuántas veces se cayó en un default, y dónde

| dónde | cuántas | qué valor |
|---|---|---|
| la vara de COCO (`coco.py`) | **35 de 35** evaluaciones | `0,4 / 0,6`, `provenance DECLARED`, `source "default de coco.py — no_calibrado:no_se_para"` |
| las calibraciones | **4 de 4** quedaron `no_calibrado` | `valores = {}`: ninguna entregó un número |
| el criterio local de los devices | `umbrales_calibrados = false` | `dt_minimo_s 5,0`, `piso_vueltas 6`, `tasa_auditoria 0,1` |

Se cuenta el **lugar** que usó un valor no medido, no la coincidencia de un número con otro. **Los
defaults de muestreo no se cuentan acá**: `n_runs = 200` y `seed = 0` son el default único de la
Config, con `declared_by = None` y `propios = []` en los tres casos — nadie declaró un valor propio.

## 13. La plomería, como plomería

| | valor |
|---|---|
| errores fatales del driver | **0** (`errores_fatales: []`) |
| `429` por device | **0 · 0 · 0 · 0** (leído de `errores_rate_limit`) |
| `errores_llm` por device | **0 · 0 · 0 · 0** |
| `write_failures` por device | **0 · 0 · 0 · 0** |
| ilegibles | **2**, todos de device_c, causa `respuesta_ilegible` → las 2 decisiones `UNKNOWN` |
| timeouts | **0** |
| `LEAVE` | **1**, device_d, vuelta 3, tick 68 |
| `rebuild_state_error` / `calibrate_segment_error` al cerrar | `None` / `None` |

**Una divergencia del propio instrumento de registro, declarada.** La primera versión de
`registro_intento6.py` contaba los `429` buscando el texto `"429"` en el JSON entero de
`device_decisions.jsonl`, y daba **2**. Los dos eran pedazos de timestamps (`…51.442944…` y
`…08.909429…`). El valor correcto es **0**, y sale del campo `errores_rate_limit`, que es el que los
cuenta. Se corrigió antes de que entrara acá; el comentario con el caso quedó en el script. Un
contador que mira el texto en vez del campo fabrica el hallazgo.

## 14. Lo que este REG no dice

- **No dice por qué** este intento dio 64 textos y 35 evaluaciones contra 40 y 11 del intento 5, ni
  por qué `Σ Δ_r` pasó de 0,0 a 1348,0 con los aceptados y los expulsados invertidos, ni por qué
  `D_ckm` cerró en −0,3888 con `TOO_COLD`. Se midió; no se interpreta.
- **No dice si el margen exacto o el muestreado es "el" margen**: es la pregunta **P19**, resuelta en
  su parte A (la tolerancia ε) y no en el resto.
- **No dice nada sobre el campo.** El texto 26 declaró el objetivo como sesgo: esto es una prueba del
  instrumento. Que las cuatro W no separen es lo que se midió, no una conclusión.
- **No mide cuántas extracciones hizo cada rebuild** (§8), que es lo único que el texto 26 pidió y no
  pudo medirse, con el por qué.
- **No mide la dependencia de la seed**: las cuatro calibraciones corrieron con la seed 0, que es el
  default. Con otra seed, no se midió.
- **No compara la curva muestreada de las tres W idénticas contra la exacta punto por punto**: se
  midió λ=0 (el vector de cuencas de §3) y el margen; los λ intermedios exactos, no.
