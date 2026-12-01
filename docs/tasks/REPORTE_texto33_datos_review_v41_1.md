# Reporte — texto 33: los seis ítems de datos del review de la v41.1

*13 nov 2026, 04:41 UTC / 01:41 GMT−3, en `7a481db`. Lo escribe Code. Texto 33 (Opus 5.5, 12 nov), confirmado por delamor el 13 nov.*

**Qué es.** Los seis ítems que el texto 33 pide resolver **mirando las salidas, las fechas de los
commits y el código**. Es lectura: no corrí ninguna medición, no regeneré nada, no toqué el paper ni
el código. Cada respuesta lleva su fuente (archivo:línea, commit con fecha, o salida). **Lo que es
inferencia va marcado como inferencia.**

**Los seis se resolvieron leyendo.** Ninguno quedó en "no se puede verificar sin correr".

---

## (0) El texto contra el repo — cinco tensiones

1. **El texto 33 se escribió contra la v41.1; la vigente es la v41.5.** Entre medio pasaron la
   v41.2 (grupo A del review), la v41.3 (AUTO-15 levantada), la v41.4 ("expelled" en lugar de
   "rejected", el intento 6 adentro, §3.3) y la v41.5 (§3.5 nombra los dos Δ_r). **Leí la v41.5
   print.** Los seis ítems preguntan por **datos**, no por redacción, así que siguen valiendo;
   donde el texto de la v41.5 difiere de lo que el ítem cita, lo digo en el ítem. **No cambia lo
   que se pide.**
2. **El ítem (31) ofrece una disyuntiva que el código no tiene.** Pregunta si el paso de empate era
   *"el anterior al 6 nov (flip-on-tie)"* o *"el actual (|h| ≤ ε, se queda)"*. La regla **escrita**
   antes del 6 nov era `h == 0` conserva σ, no flip-on-tie; lo que pasaba es que en float64 esa
   condición **no se alcanzaba**, y entonces el nodo giraba. Lo dice el propio paper (§4.1.2). La
   respuesta usa esa distinción.
3. **El ítem (54) pide "el código que produce el 235", y ese código no está en el repo.** El driver
   commiteado del nulo no cuenta pares: el conteo fue una medición aparte de la misma sesión, que
   quedó **sólo** en el reporte de la BANDEJA. Lo digo en el ítem y respondo qué cuenta, desde el
   código que sí está.
4. **El ítem (44) pregunta por un run que no vive en este repo.** Las W de fourforums y su corrida
   son del Codespace `ckmdatasets`; acá están **las copias de los pipelines**, en
   `docs/opus/ckmdatasets/`. La salida JSON de esa corrida no está en este repo (lo confirma la
   entrada de hoy de Opus sobre `process/datasets_private/`). Así que el `p = 0.027` lo verifiqué
   **contra la fórmula del código, por aritmética**, no leyendo la salida. Queda dicho en el ítem.
5. **La nota de fuente del ítem (53) apunta al intento equivocado.** El paper cita *"attempt 5:
   `experiments/registro_intento5.py`"* para la frase de la órbita de período 2, y **la evaluación
   de período 2 es del intento 4**. Es parte de la respuesta, no una tensión que cambie el pedido.

---

## (32) §5.2 — con qué extracción se corrió el nulo del signo, y cuándo

**Con la extracción v1.** No es inferencia por parecido: son fechas.

| qué | dato | fuente |
|---|---|---|
| el driver del nulo | `experiments/driver_cpm_nulo_marcadores.py` | commiteado en `a1c6a18`, **14 oct 2026 22:51:58 UTC** |
| **cuándo corrió** | **15 oct 2026, 04:31 UTC** | el reporte del resultado, `docs/tasks/BANDEJA_code_historico_hasta_20261109.md:11400` ("CP-M — el resultado… 2026-10-15 04:31 UTC") |
| el extractor en esa fecha | `168fd59`, **14 oct** (el último commit de `services/node_extractor.py` antes de la corrida) | `git log -1 --before=2026-10-15T04:31:00Z -- services/node_extractor.py` |
| **cuándo empezó la v2** | `9414157`, **18 oct 2026** — *"declaracion v2 - min_df=2, signo por palabra completa y con NFC"* | `git log -- services/node_extractor.py` |

**El nulo corrió tres días antes de que existiera la v2.** Y la hipótesis del review —que los N_eff
del nulo se parecen a los de estabilidad con la v1 (15,52 / 5,27 / 10,10, de `0e042ac`, **14 oct**)—
queda confirmada por la fecha, no por el parecido.

**Los números del nulo, como los reportó la corrida** (`BANDEJA…historico:11400`, tabla "Los
números"):

| | A24 | D12 | E7 |
|---|---|---|---|
| N_eff(W_pos) | 2,112 | 3,240 | 10,074 |
| N_eff(W_mixta real) | 15,654 | 5,262 | 10,074 |
| percentil de la real en el nulo | 2,0 | 68,5 | 100,0 |

Son exactamente los del paper (2.11 / 15.65 · 3.24 / 5.26 · 10.07 / 10.07, percentiles 2.0 / 68.5 /
100.0), redondeados.

**Los porcentajes de marcadores (33 / 17 / 14 %) salen de la misma corrida**, misma extracción v1:
son `k` de `n` textos con marcador real — 8 de 24, 2 de 12, 1 de 7 — calculados con
`CorpusService._has_opposition` (`driver_cpm_nulo_marcadores.py:122-124`). En la v41.5 están en la
tabla de §5.2, columna "k (share)", no en §5.1.

**Lo que esto implica y el paper no dice:** los tres corpus de §5.2 y sus porcentajes son de la
extracción **v1**, que con el extractor de hoy no se reproduce (es lo que la DEFS v21 §OP ya declara
para los números de estabilidad, `docs/defs/DEFS_CKM_estado_actual_v21.md:278`). **Al nulo le falta
esa misma declaración.**

---

## (31) §4.1.2 — con qué paso de empate se obtuvieron 141/200 y 136/200

**Con el paso anterior al 6 nov**, es decir: la regla escrita era `h == 0` conserva σ, y en float64
el empate exacto volvía como residuo de orden 10⁻¹⁶, así que **el nodo giraba**.

| qué | dato | fuente |
|---|---|---|
| de dónde salen los números | WARMUP (N=20): 200 runs, 59 punto fijo, **141 en órbita (70,5 %)**; caso09 natural (N=20): 64 / **136 (68 %)**; `W_ckm_corpus_v2` (N=32): 197 / 3 | `registers/REG_orbitas_conjuntos_invariantes_v1.md:70-74` |
| **commit y fecha del REG** | `90f24ca`, **8 sep 2026** | `git log -- registers/REG_orbitas_conjuntos_invariantes_v1.md` |
| el instrumento de la medición | `_relax_orbit` en `services/coco.py` y `services/monitor_service.py`, **commit `1e14274`** (8 sep 2026) | el propio REG, l. 19-20 |
| el paso de empate en ese commit | `s = np.where(h > 0, 1., np.where(h < 0, -1., s))` — `monitor_service.py:259` y `coco.py:587` **en `1e14274`** | `git show 1e14274:services/…` |
| cuándo cambió | `a7bec84`, **6 nov 2026**: `REGLA_DE_EMPATE = "\|h_i\| <= epsilon_empate(W) conserva sigma_i"` | `git log -S epsilon_empate -- services/landscape_engine.py` |
| cuánto importaba | entre el **5,1 % y el 21,5 %** de los 2^20 estados de las 14 W tomaba otro camino que el exacto (53.138 a 225.510 de 1.048.576) | `experiments/epsilon_del_empate_16W.py`, docstring; salida `experiments/epsilon_del_empate_16W_resultado.json`, `control_del_paso.estados_con_sucesor_distinto_del_exacto_sin_epsilon` |

**`np.sign` nunca estuvo en `services/`** (`git log -S 'np.sign' -- services` no devuelve nada), así
que "flip-on-tie" no fue nunca la regla escrita: fue el efecto del float sobre la regla escrita.

**Lo que encontré, y es para la v siguiente:** los dos conteos son del **8 sep**, y el paper los
reporta en §4.1.2 **inmediatamente después** del párrafo que explica el cambio de regla del 6 nov,
sin decir que los preceden. Con el 5,1–21,5 % de estados que cambian de sucesor, **no se puede
asumir que 141/200 y 136/200 se mantengan con la regla de hoy**: medirlo de nuevo es correr, y no lo
corrí. La frase que faltaría es de fecha, no de número.

---

## (54) §5.2 — qué cuenta "pairs" en "119 of 235 pairs"

**Cuenta incidencias par–texto, no pares de nodos.** Por eso 235 > 190 = C(20,2), que es lo que el
review nota con razón.

**El código que lo hace posible** (el que construye la estructura que se cuenta):
`services/node_extractor.py:545-549` —

```
del_texto: Dict[Tuple[str, str], int] = {}
for a, b in combinations(sorted(active), 2):
    pairs[(a, b)] += 1
    del_texto[(a, b)] = 1
pairs_by_text[idx_orig[row_idx]] = del_texto
```

`pairs_by_text[t]` es el conjunto de pares **distintos** del texto `t`, cada uno con valor 1. Así:

- **235** = Σ_t |pairs_by_text[t]| sobre los 12 textos de D12 — un par se cuenta **una vez por
  texto** que lo contiene, así que un par presente en tres textos aporta 3;
- **119** = la misma suma, restringida a los **2 textos marcados**;
- lo mismo en A24: **131 de 349**.

**Fuente del número:** `docs/tasks/BANDEJA_code_historico_hasta_20261109.md:11446-11449` (tabla
"pares marcados por la marca real / por 120 barajadas", con media 37 y rango [6, **101**] para D12).
Las barajadas de esa tabla son **120**, no 200 — el paper dice "120 random markings", y está bien.

**El código que produjo el 235 no está en el repo**, y es lo que el ítem pide: el driver commiteado
(`experiments/driver_cpm_nulo_marcadores.py`) **no cuenta pares** — su `main()` mide N_eff,
percentiles y el ruido de muestreo, y nada más. El conteo de pares fue una medición aparte de la
sesión del 15 oct, cuyo resultado quedó en la BANDEJA. **Para reproducirlo habría que escribir el
conteo y correrlo** (sumar `len(pairs_by_text[t])` sobre los textos, total y sobre los marcados):
no lo hice, porque es correr.

---

## (40) "14 vs 16 W" — de dónde sale cada número, contadas en las salidas

**14 = las W de las curvas de `calibrate` de los intentos 2, 3 y 4. 16 = esas 14 más las 2 del
intento 5.** Medido, no supuesto:

| intento | W en la medición | fuente |
|---|---|---|
| intento 2 | **4** | `experiments/epsilon_del_empate_16W_resultado.json`, campo `intento` de cada W |
| intento 3 | **3** | ídem |
| intento 4 | **7** | ídem |
| **subtotal** | **14** | y el nombre del driver: `margen_exacto_14W.py`, *"las 14 W de las curvas de `calibrate` de los intentos 2, 3 y 4"* |
| intento 5 | **2** | ídem, `fuente = simpson_en_las_curvas.w_por_sha sobre el state_dir del intento 5` |
| **total** | **16** | `epsilon_del_empate_16W.py`, docstring: *"las 16 W de la serie 2 (las 14 de las curvas de los intentos 2, 3 y 4, más las 2 del intento 5)"* |

**Las W que cada intento produjo de verdad**, contadas en los logs de decisiones de rebuild
(`process/rebuild_decisions.jsonl.bak_<ts>_serie2_caso0`, las líneas con `ocurrio: true`):

| intento | archivo | rebuilds que ocurrieron | W |
|---|---|---|---|
| 1 | `…bak_1792559911…` | ninguno (8 líneas) | — |
| 2 | `…bak_1792649008…` | volumen a 40, 50, 60, 70, 80 | `fa1d1864`, `18138650`, `3d2e8f1d`, `c049d2e8`, **`2f76f964`** |
| 3 | `…bak_1793085284…` | estructural a 33; volumen a 43, 53 | `5d657507`, `698d0f3f`, `bdb98f5b` |
| 4 | `…bak_1793150043…` | bootstrap a 30; volumen a 40…90 | `62d909d4` + 6 = **7** |
| 5 | `…bak_1793939586…` | bootstrap a 30; **volumen a 40** | `66ea8d05`, `6c16bb08` |

**Las dos cosas que el review marca, resueltas:**

1. **"Al intento 2 le falta una W": faltan dos.** El intento 2 tuvo **6 versiones de W** (su REG:
   `registers/REG_iap_serie2_caso0_intento2_v1.md:55` — *"el primer W a los 30, y rebuilds por
   volumen a los 40, 50, 60, 70, 80"*), y en las 14 entran **4**. Las que no entran son **la primera
   (30 textos)** y **la del rebuild a 80 textos, `2f76f964`**. Las 14 son las W **con curva de
   `calibrate`**, no las versiones de W: por eso el número es menor. *(Por qué esas dos no tienen
   curva no lo puedo decir desde el log del intento 2: su panel no lleva `w_sha` — las 51
   evaluaciones traen `landscape_config` sin `w_version_id`, verificado hoy. Es un dato aparte: para
   el intento 2, la W de cada evaluación no es recuperable de su trayectoria.)*
2. **"El intento 5 llama *second rebuild* a su W de 40 textos": el review tiene razón.** El intento 5
   tiene exactamente **2 W**: `66ea8d05` (30 textos, `causa: bootstrap` — **el nacimiento, no un
   rebuild**) y `6c16bb08` (40 textos, `causa: volumen`, `ocurrio: true`). La W de 40 es el **primer
   rebuild**, y es la **segunda W**. El paper (§7.4, v41.5, l. 623) dice *"The W of the second
   rebuild (`6c16bb08`, 40 texts)"*: lo correcto sería *"the second W"* o *"the first rebuild"*.
   **Y una corrección mía, por si se lee el JSON del registro:** `registro_intento5_resultado.json`
   trae `rebuild_decisions.con_rebuild_true: 0`, que parece decir que no hubo rebuild. **No es así:**
   el log crudo tiene la línea de volumen a 40 con `ocurrio: true`. El 0 es de cómo cuenta ese
   driver, no del vivo.

---

## (44) fourforums — 146 de 304, cuántas permutaciones, y si p es empírico

**Las tres respuestas, con su línea.** Lo que está en este repo son **las copias de los pipelines**
(`docs/opus/ckmdatasets/`); la corrida fue en el Codespace `ckmdatasets` y su salida no está acá.

**(a) Por qué 146 de 304 autores: es la regla O3 — la componente conexa más grande.**

- la regla: `docs/opus/ckmdatasets/build_W_v8n.py:21-22` — *"O3 nodes: the largest connected
  component of the undirected graph; the other components are named in the declaration, not used"*;
- el código: `build_W_v8n.py:146-149` —
  `comps = components(sorted(stance, key=int), list(und))  # O3`, y el log imprime
  `components: [...] -> nodes = largest (N)`;
- los 304 son los autores **con etiqueta de stance de la multitud** (paper §5.1); los 146 son los
  que quedan en la componente más grande del grafo no dirigido de pares cita–respuesta **resueltos**
  entre ellos. Los otros componentes **se nombran en la declaración y no se usan**.

**(b) Cuántas permutaciones: 1000.**

- `docs/opus/ckmdatasets/fourforums_pipeline_v8l.py:206` —
  `p.add_argument('--null_runs', type=int, default=1000)`;
- la invocación declarada, en el encabezado del mismo archivo, l. 55:
  `python fourforums_pipeline_v8l.py --null_runs 1000 --seed 20261023`;
- el nulo **L3** (el del paper: permuta los signos de las aristas del grafo, dejando fijos el grafo y
  los conteos de −, 0 y +) está en `fourforums_pipeline_v8l.py:388-399`.

**(c) `p = 0.027` es empírico, sí — y con corrección de +1.**

`fourforums_pipeline_v8l.py:399-400`:

```
'p_null_le_observed': round((1 + int((null3 <= obs_f).sum())) / (1 + args.null_runs), 4),
```

Con `null_runs = 1000`, `p = 0.027` sale de **(1 + 26) / 1001 = 0,026973**, y 26 es el **único**
entero que redondea a 0,027 en esa fórmula. Es decir: **26 de las 1000 permutaciones llegaron a 168
triángulos frustrados o menos.** Verificado por aritmética sobre la fórmula del código, **no leyendo
la salida de la corrida** (no está en este repo).

**Y esto explica algo que no cerraba:** el `p` **no** es el de la z. Con 168 contra 194 ± 12,6 la z
es −2,063, y la p normal de una cola sería **0,0195**, no 0,027. El paper dice *"z = −2.06,
p = 0.027, one-tailed"* poniendo los dos juntos: la z es paramétrica y la p es empírica. **No es un
error de número, pero leído de corrido parece que la p sale de la z.** El REG que el paper cita
(`registers/REG_ckm_W_fourforums_v8n_2026-10-23.md:33`) da *"168 vs 194 ± 12.6"* y **no trae la p**.

---

## (53) §4.2.2 — en qué intento fue la evaluación con órbita de período 2

**En el intento 4, no en el 5.** Y con eso, la convivencia con `Σ Δ_r = 0` del intento 5 **no es un
problema: son intentos distintos.**

**La evaluación, exacta** (`experiments/torsion_lo_que_queda_afuera_resultado.json`,
`a_los_intentos.intento4.filas`):

```
{"i": 62, "t": 62, "device_id": "device_a", "N": 20, "paridad_N": "par",
 "n_runs": 1000, "w_sha": "6ca344c3", "periodo_orbita": 2, "cola_orbita": 1,
 "n_aceptados": 0, "n_expulsados": 3, "n_torsion": 0,
 "Delta_r_sum": 8.0, "Delta_r_torsion_sum": 0.0, "pares_torsion": []}
```

**Tres pares, los tres expulsados, torsión 0** — que es lo que el paper describe ("its three pairs
had one node on each side"): en una órbita de período 2 autoconjugada, los pares con un nodo de cada
lado son los expulsados en todas las fases, y los que tienen los dos nodos del mismo lado son
torsión. Acá no hubo torsión.

**Período 2 por intento** (mismo archivo, `a_los_intentos`):

| intento | evaluaciones | con período 2 | períodos vistos | Σ Δ_r | Σ Δ_r_torsion |
|---|---|---|---|---|---|
| 2 | 51 | **0** | [1] | 3136,0 | 0 |
| 3 | 27 | **0** | [1] | 768,0 | 0 |
| 4 | 65 | **1** | **[1, 2]** | 3880,0 | 0 |
| 5 | 11 | **0** | [1] | **0** | 0 |
| 6 | 35 | **0** | [1] | 1348,0 | 0 |

*(los intentos 5 y 6, de `experiments/registro_intento5_resultado.json` y
`registro_intento6_resultado.json`, campo `torsion`)*

51 + 27 + 65 + 11 + 35 = **189**, que es el total que el paper declara.

**Cómo convive con "Σ Δ_r = 0" del intento 5:** el intento 5 **no tuvo ninguna órbita de período 2**
(`con_periodo_2: 0`, 11 de 11 evaluaciones con `periodo_orbita: 1`) y **ningún par expulsado**
(`suma_n_expulsados: 0`), así que `Σ Δ_r_pares = 0` y `W_eff = W`. La evaluación de período 2 es del
intento 4, cuyo `Σ Δ_r` es 3880. **No hay tensión entre las dos afirmaciones: hay una nota de fuente
equivocada.** El paper cierra ese párrafo con *"[Source: `experiments/torsion_lo_que_queda_afuera.py`;
attempt 5: `experiments/registro_intento5.py`]"*, y para esa frase la fuente es el **intento 4**,
dentro del primero de los dos archivos.

---

## Lo que no verifiqué (M.M.)

- **No volví a medir nada.** Todo sale de salidas ya escritas, de logs de corridas guardadas y del
  código de hoy. Donde un número sólo se podía reproducir corriendo, lo dije (el 235 del ítem 54).
- **No leí el REVIEW completo de la v41.1** (62 ítems): sólo los seis del texto 33 y el contexto de
  cada uno en el paper v41.5.
- **No verifiqué los corpus de §5.2 en sí** (A24, D12, E7): el ítem 32 pregunta con qué extracción se
  corrió el nulo, y eso se resuelve con fechas.
- **Del ítem 44 no leí la salida de la corrida**, porque no está en este repo: verifiqué la fórmula y
  la aritmética.
- **De por qué dos W del intento 2 no tienen curva de `calibrate`** no tengo respuesta: su panel no
  lleva `w_sha`.
