# REPORT — unidad 2: la forma de cada dependencia — v1 — 18 nov 2026 (Code, Opus 5)

*Unidad 2 de `docs/tasks/TASK_defaults_dependencies_v1.md`, abierta con el OK de delamor del 18 nov
2026 (20:40 UTC / 17:40 GMT−3: «sigue Unidad 2?» · «Unidad 2»). Escrito a las 20:49 UTC / 17:49
GMT−3 sobre `9016792`.*

*Lo que pide la unidad: para cada default con una dependencia declarada, **cómo se calcula a partir
de ella** — forma cerrada si es un teorema (demostrarla, no correrla), o una medida con su REG. Lo
que no tenga forma medida queda **declarado fijo, con su razón**. **No se implementa nada**, y
delamor lo confirmó en el acto: «por eso esta task es de sondeo sin tocar el código».*

**Cero cambios en `services/`, `iap_chatroom/` y `tests/`** en toda la sesión, verificado con
`git diff`.

> **Marco de lectura** (delamor, 18 nov, 20:51 UTC): *«leer cada cosa en su MARCO fechado»* ·
> *«los vivos no son comparables»* · *«no son determinísticos ni reproducibles, son vivos»* · *«hay
> LLMs de verdad»*. En este reporte **ningún número cruza vivos**: cada observación va con su fecha
> y con el instrumento que ese vivo tenía. Lo que sí se agrega entre corridas son las mediciones que
> varían **la semilla sobre una W fija** (§2.3), que son del estimador y son reproducibles. Y si un
> vivo es anterior a una funcionalidad, el campo **no está** — no es un hueco (§0 y §3.1).
>
> Y además: **entre los vivos el código cambia** — 6 commits a `services/` y `iap_chatroom/` entre
> los tres vivos del 16, 17 y 18 nov, medidos con `git log`. La serie IAP es **testing del
> instrumento** (PAPER §7), y el paper declara en **§4.2.4** que *«none of its observations is
> promoted to a premise»*. En esta unidad ninguna forma se apoya en un vivo: las formas son teoremas
> (§1, §2) o mediciones sobre W fijas (§2.3, §3.1).

---

## §0 — Corrección de la unidad 1: son dos defaults distintos, no uno

**delamor, 20:46 UTC: «dos defaults distintos».** Mi inventario puso los dos umbrales de COCO como
**una** fila cada uno, con dependencia «N_eff₀ y F(N)». Está mal contado: cada umbral tiene **dos
defaults**, y el código los distingue por nombre (`monitor_service.py:135-150`,
`_origen_del_umbral`, cuyo docstring cita el texto 41: *«las constantes de `coco.py` quedan como
valor de arranque siempre que la traza diga, en cada evaluación, de dónde salió el umbral. Sin eso,
tres orígenes distintos se leerían como el mismo número»*):

| origen | qué es | dependencia |
|---|---|---|
| `calibrate` | los dos medidos sobre su propia W | de la W, por medición |
| `default_por_W` | `0,543 · D_max` y `piso + 0,473 · (1 − piso)` | **N_eff₀ y F(N)** |
| `valor_de_arranque` | las constantes `0,2483` y `0,7076` de `coco.py:171,173` | **ninguna — es fijo** |

**Está declarado**, y en cuatro lugares: el código (arriba), el PAPER v41.8 **§4.2.1** (los dos
defaults y los tres orígenes), el PAPER **§7.4** y `tests/test_coco_defaults_por_W.py` (10 tests,
entre ellos `test_bajo_el_piso_no_se_inventa_umbral_se_declara_la_condicion` y
`test_se_escala_una_sola_vez_por_ciclo`).

**Medido en los tres vivos** (y replica al paper, que dice *«No live run has applied a per-W
default… the origin of the threshold reads `valor_de_arranque` in all 61»*):

| vivo | `threshold_origin` | `below_collapse_floor` | `default_por_W` aplicado |
|---|---|---|---|
| 16 nov | **ausente en las 42** (el campo es posterior al vivo) | 0/42 | 0/42 |
| 17 nov | **ausente en las 106** | 0/106 | 0/106 |
| 18 nov | `valor_de_arranque` en **61/61** | **61/61** | **0/61** |

**Entonces el conteo de la unidad 1 cambia:** donde yo puse 2 filas dependientes van **4** — 2 fijas
(`valor_de_arranque`) y 2 dependientes (`default_por_W`). Los conteos corregidos están en §6.

---

## §1 — Los que ya tienen forma cerrada

### 1.1 `default_por_W` de los dos umbrales — forma cerrada, con rango de validez declarado

Ya implementada (texto 39, `coco.py:860-889`), así que acá no hay nada que proponer. Lo que la
unidad 2 sí agrega es **su condición de uso**, leída del paper y medida:

    D_max = 1 − ln F(N) / ln N_eff₀        piso = F(N) / N_eff₀
    umbral de D  = D_THRESHOLD_FRACTION · D_max      (0,543)
    umbral de FR = piso + FRAC_REC_POSITION · (1 − piso)   (0,473)

- **`F(N)` es teorema**, no medición: `landscape_engine.collapse_floor`, con la forma cerrada del
  lema del extremo de colapso, y `tests/test_coco_defaults_por_W.py::test_el_piso_coincide_con_la_enumeracion`
  lo verifica contra la enumeración de los 2^N.
- **Las dos fracciones son medidas, y su rango está declarado.** PAPER §4.2.1: *«The two fractions
  come from one calibrated pair of that case and were measured only for **N_eff₀ between 4.1 and
  10.5**»*. **Medido: en el vivo del 18 el N_eff₀ del escalado fue 2,0115 a 2,0779** — fuera de ese
  rango y por debajo de `F(20) = 2,612244`, así que la condición del piso se declaró y **no se
  derivó ningún umbral**. La forma existe y en ese vivo no se usó.
- **Qué falta para extender la forma:** una medición de las dos fracciones con N_eff₀ **por debajo
  de 4,1**, que hoy no existe porque ahí `calibrate` no separa (PAPER §6.5). Es la medición que la
  unidad 2 nombra y no corre.

### 1.2 `epsilon_empate` — teorema, ya en forma cerrada

    ε = 2 · N · u · maxᵢ Σⱼ |Wᵢⱼ|,   u = 2⁻⁵³

Es la cota clásica del error de un producto escalar de N términos en float64 (`γ_N = N·u/(1 − N·u)`,
redondeada hacia arriba). Depende de **N y de la escala de W**, y nada hay que proponer: ya es la
forma. Lo verifica el test que **sigue el paso por el código**,
`tests/test_epsilon_del_empate.py::test_la_regla_declarada_es_la_que_el_paso_aplica`, y la
enumeración completa de los 2^20 vive en `experiments/epsilon_del_empate_16W.py`
(`control_del_paso`), que es driver y no suite.

### 1.3 `BETA_RHO_STAR = 0,5` — teorema

Garantizado por la identidad algebraica `relax(−σ) = −relax(σ)`. No es un parámetro libre: es el
valor que la identidad fija. Nada que proponer.

---

## §2 — La forma que faltaba: `n_runs`

Es el único default dependiente que **no tenía forma**. La unidad 1 midió su dependencia
(N_eff y la masa más chica que se quiere ver); acá va la forma cerrada. **Es un teorema: se
demuestra, no se corre.**

### 2.1 Demostración

Sean `m` las masas verdaderas de cuenca y `m̂` las muestreadas con `n = n_runs` arranques, que es un
sorteo multinomial. Con `S = Σ mᵢ²`, el estimador plug-in es `N_eff = 1/S`.

1. **Covarianza multinomial:** `Cov(m̂ᵢ, m̂ⱼ) = (δᵢⱼ mᵢ − mᵢ mⱼ) / n`.
2. **Delta method sobre S**, con `∂S/∂m̂ᵢ = 2mᵢ`:

       Var(S) ≈ Σᵢ Σⱼ (2mᵢ)(2mⱼ) · (δᵢⱼ mᵢ − mᵢ mⱼ)/n = (4/n) · [ Σ mᵢ³ − (Σ mᵢ²)² ]

3. **Propagación a `N_eff = 1/S`**, con `|d(1/S)/dS| = 1/S²`:

       **sd(N_eff) ≈ (2/√n) · N_eff² · √( Σ mᵢ³ − S² )**

4. **Consecuencia inmediata:** `sd(N_eff) · √n` **no depende de `n`**: es una constante de W,
   `c(W) = 2 · N_eff² · √(Σmᵢ³ − S²)`. Y **en ningún paso aparece `2^N`**: el tamaño del espacio de
   estados no entra. Entra sólo a través de las masas.

**La otra mitad, la visibilidad.** Una cuenca de masa `m` se pierde con probabilidad `(1 − m)ⁿ ≈
e^{−nm}`. Para verla con probabilidad ≥ `1 − δ` hace falta `n ≥ ln(1/δ) / m`. Con `δ = 1/e`, `n ≥
1/m`: **la masa más chica visible es `1/n`**, exacto, que es lo que la unidad 1 ya había medido en
las 24 filas del barrido.

### 2.2 La forma, despejada

Para una precisión relativa objetivo `r = sd(N_eff)/N_eff` y una masa mínima visible `m_min`:

    n ≥ max(  4 · N_eff² · (Σmᵢ³ − S²) / r²  ,  ln(1/δ) / m_min  )

**Las dos mitades son distintas y la que manda es la segunda** cuando se quiere ver cuencas chicas.
Lo que `n_runs` gobierna no es «cuánto del espacio se cubre»: es **la precisión del estimador y el
umbral de masa visible**.

### 2.3 Verificación contra lo ya medido (no es una corrida nueva del teorema)

`c(W) = 2 N_eff² √(Σm³ − S²)`, con las masas tomadas a `n = 20.000`, contra el `sd × √n` que la
unidad 1 ya había medido a n = 200, 400, 800 y 1600:

| W | N | **c(W) predicho** | `sd × √n` medido |
|---|---|---|---|
| aleatoria | 20 | **3,41** | 3,64 / 3,38 / 2,83 / 3,75 |
| colapso | 20 | **1,95** | 1,32 / 2,17 / 2,30 / 1,74 |
| aleatoria | 32 | **0,69** | 0,78 / 0,53 / 0,56 / 0,70 |
| colapso | 32 | **1,35** | 1,83 / 1,53 / 1,13 / 1,28 |

Los cuatro caen dentro de la dispersión de las propias mediciones (una `sd` sobre 20 semillas tiene
~16 % de error relativo). La forma cierra.

### 2.4 Qué dice la forma sobre el `200` que está hoy

**No lo cambio** —es decisión de delamor del 27 oct— y la forma no lo contradice: dice **de qué
depende lo que el 200 compra**. Con `c(W)` entre 0,69 y 3,41 en las cuatro W medidas y `N_eff` entre
2 y 5, el 200 da una precisión relativa de **1,2 % a 12 %** según la W, y una masa mínima visible de
**0,005**. Lo que la forma deja dicho: la precisión del 200 **no es una propiedad del 200**, es una
propiedad del par (200, W).

---

## §3 — Los que tienen forma medida, con su medición

### 3.1 `BASIN_DISTANCE_CADA = 5` — forma medida, y la medición ya existe

**La dependencia es el costo**, y la constante **nació de una medición**, declarada en su propio
comentario (`monitor_service.py:1735-1746`): *«Su costo lo pidió, medido en el vivo del 17 nov 2026:
mediana 66,9 ms y pico 235 ms, el 95 % del bloque entero y la mitad de la evaluación»*.

**Lo medí en la traza y reproduce esos números**: vivo del 17, `basin_distance` con mediana
**67 ms** y pico **235 ms**, contra una evaluación entera de mediana 131 ms — **51 % de la
evaluación**. Vivo del 18 (ya con la compuerta): mediana 65 ms, y **12 de 61** evaluaciones, que es
1 de cada 5.

**La forma:**

    cada = ⌈ costo(basin_distance) / ( fracción_objetivo · costo(evaluación sin basin_distance) ) ⌉

Con lo medido, `cada = 5` deja el costo amortizado en **10 % a 18 %** de la evaluación. Es una forma
**medida**, no un teorema: el costo depende de `k_max`, de N y de dónde cae σ respecto de la
frontera de su cuenca.

**Una nota de fecha, que al principio leí como anomalía:** en el vivo del 17 `basin_distance` corrió
en **106 de 106** evaluaciones y en el del 18 en 12 de 61. No es una divergencia: **la compuerta no
existía el 17** — nació de la medición de ese mismo vivo. Era la fecha, no el código.

### 3.2 `MIN_TEXTS_FIRST_W = 30` — dependencia declarada, forma medida que falta

La dependencia está declarada en el comentario (`ckm_monitor.py:209-212`) y medida en el CP-E: con
7–24 textos, `N_eff` se mueve **3 a 34 veces más por la extracción que por el muestreo** (PAPER
§4.3.2, con la tabla por corpus).

**La forma que daría el número, y que no está medida:** el tamaño de corpus más chico en el que la
dispersión de `N_eff` por los parámetros de extracción cae por debajo de la dispersión por semilla
(la de §2). Hoy se sabe que a 7–24 textos **no** se cumple y no se sabe dónde se cumple: el CP-E no
barrió el tamaño del corpus. Es la medición que esta unidad nombra. **Mientras no exista, el 30
queda declarado como lo que es: un valor declarado con razón medida, no una forma.**

---

## §4 — Los que quedan declarados fijos, con su razón

| default | por qué es fijo |
|---|---|
| `D_THRESHOLD_FRACTION = 0,543`, `FRAC_REC_POSITION = 0,473` | son **adimensionales**: la fracción *es* la regla. Lo que depende de la W es `D_max` y el `piso`, no la fracción |
| `valor_de_arranque`: `0,2483` / `0,7076` | medidos — el par central de las cinco calibraciones de `serie2_caso1` sobre el D_ckm actual. Es un valor medido sin dependencia: no se deriva de ninguna cantidad |
| `SEED_DEFAULT = 0` | es la **identidad de la corrida**, no una cantidad del campo. Cambiarla no mejora nada: mueve a otra realización |
| `ESTIMADOR_N_EFF_DEFAULT = "plugin"` | elección declarada; Simpson viaja al lado, no en su lugar |
| la banda `0,3–0,7` de `sample_s0` | es **qué se mide** (la medida de referencia), no un parámetro a ajustar. Cambiarla cambia `F(N)` y `N_eff`, así que no tiene óptimo: tiene declaración |
| `FRACCION_EXPANSION_DEFAULT = 0,5` | declarada; es el extremo del patrón, no una cantidad medida |
| `MIN_DF = 2` | teorema chico: un nodo que aparece en un solo texto no co-ocurre con nada fuera de él |
| `MIN_DEVICES_FIRST_W = 2` | una W de un solo device no es interacción |
| `CRITERIOS_POR_DEFAULT` (los tres) | es **qué criterios votan**, no un umbral |
| `BETA_TOO_COLD = 2,0`, `BETA_TOO_HOT = 0,5` | el ratio `β_collective/β_c` **ya es adimensional** (β_c normaliza por N y por μ_W), así que una octava arriba y abajo no depende de N. Y son **analytics**: `temp_signal` no regula nada. Su docstring los declara *provisionales*, y así quedan |
| `BETA_RHO_STAR = 0,5` | teorema (§1.3) |

---

## §5 — Los cinco «no sé» de la unidad 1: qué medición daría la forma

Ninguno tiene forma hoy. **Quedan declarados fijos, con su razón**, y con la medición nombrada.

| default | por qué no sé la dependencia | la medición que daría la forma |
|---|---|---|
| `ALPHA_STAR = 0,10` | sólo rige con `dynamic_alpha=False`, que no es el camino vivo. Su comentario cita un «sweep AMP=40» y **AMP no es un parámetro del instrumento de hoy** | un sweep de α sobre `A_post` con la W y el Δ de un vivo, no con AMP |
| `ALPHA_MIN = 0,05`, `ALPHA_MAX = 0,30` | el interpolador usa el umbral y 1,0 como extremos **de D_ckm**; los extremos de α no salen de ninguna cantidad medida | medir `A_post/A_pre` contra α en el rango, sobre W de un vivo, y tomar el α que no sobre-comprime. Ningún vivo con compresión tiene esto medido: el del 16 nov tuvo 6 disparos y es el único candidato |
| `gamma = 0,01` | «conservador por default», sin medición. Pesa el componente histórico de α | medir cuánto mueve a α el término histórico a lo largo de un ciclo, contra `landscape_history` real |
| `GRILLA_LAMBDA_DEFAULT` (5 puntos) | su propio comentario la declara «declarada, no calibrada»: es **el grano** con el que se busca el umbral | el CP4 que el comentario ya nombra: concentrar la grilla donde las deformaciones ocurren, y medir si el umbral se mueve |
| `MAX_CICLOS = 10` | su comentario la declara «provisional, no especificada por la task». Es el criterio de tiempo del rebuild | medir cada cuántas evaluaciones dispararía cada criterio por separado en los vivos, para ver si el tiempo alguna vez decide algo que el volumen no |

**Una observación, no una decisión:** los cinco son de **COCO y del rebuild**, no del estimador. Lo
que tiene forma (§1, §2) es lo que toca a `N_eff` y a la medida; lo que no la tiene es lo que toca a
**la regulación**. No lo leo: lo anoto.

---

## §6 — Conteos

Con la corrección de §0 (los dos umbrales son **4** defaults, no 2), el inventario de la unidad 1
pasa de 35 filas a **37**:

| | unidad 1 (como lo informé) | **corregido** |
|---|---|---|
| dependientes | 12 | **12** (los 2 `default_por_W` reemplazan a los 2 umbrales) |
| fijos | 11 | **13** (entran los 2 `valor_de_arranque`) |
| «no sé» | 5 | 5 |
| sin fuente | 6 | 6 |
| **total de filas** | 35 | **37** |

**Y los resultados de la unidad 2, sobre los defaults con dependencia declarada:**

- **forma cerrada, teorema: 4** — `F(N)` dentro del `default_por_W`, `epsilon_empate`,
  `BETA_RHO_STAR`, y **`n_runs`, que es la que esta unidad agrega**.
- **forma cerrada ya implementada, con rango de validez declarado: 2** — los dos `default_por_W`
  (y medido: ningún vivo la aplicó).
- **forma medida, con la medición hecha: 1** — `BASIN_DISTANCE_CADA`.
- **forma medida que falta, con la medición nombrada: 1** — `MIN_TEXTS_FIRST_W`.
- **declarados fijos con su razón: 13** (§4).
- **«no sé», fijos con su razón y la medición nombrada: 5** (§5).
- **implementado: nada.** Es sondeo.

---

## §7 — Fuera del árbol

1. **Sin impacto — el rango de validez de las dos fracciones no se chequea en el código.** La forma
   del `default_por_W` se aplica cuando `D_max > 0`, sin mirar si `N_eff₀` cae en el 4,1–10,5 con el
   que las fracciones se midieron. Hoy no se nota porque **ningún vivo la aplicó** (§0), y por
   debajo del piso no se deriva nada. Lo anoto y sigo; que se chequee o no es decisión, no medición.
2. **Sin impacto — `basin_distance` se midió en un vivo y la constante se puso para todos.** El
   costo depende de dónde cae σ respecto de la frontera: la misma constante puede sobrar o faltar en
   otra W. El comentario ya lo dice («con una σ adentro de su cuenca busca hasta `k_max`»).

## §8 — Lo que no sé

- **Si `c(W) = 2 N_eff² √(Σm³ − S²)` tiene una forma más simple en función de N**. La verifiqué
  sobre cuatro W; no busqué si se reduce a algo de N y μ_W.
- **Si el α del rango 0,05–0,30 alguna vez se acercó a un extremo en un vivo.** El único con
  compresiones es el del 16 nov (6 disparos) y no leí su `alpha_trajectory`.
- **Dónde cae el umbral de `MIN_TEXTS_FIRST_W`**: el CP-E no barrió el tamaño del corpus (§3.2).

---

**A1.PAUSA.** Unidad 2 cerrada. No implementé nada, no toqué código ni tests, y las dos únicas cosas
que decido acá son de clasificación: qué tiene forma y qué queda fijo con su razón. La lectura es de
delamor.
