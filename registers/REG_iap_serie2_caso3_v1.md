# REG_iap_serie2_caso3_v1 — el vivo del 18 nov 2026 (antes DRAFT_REG_serie2_caso3_v1)

*Pasado a `registers/` el 18 nov 2026 (06:33 UTC / 03:33 GMT−3), por orden explícita de delamor ("pasa el borrador a registers"), revisado y corregido antes por Opus 5.5 (sección 0). Antes era `docs/tasks/DRAFT_REG_serie2_caso3_v1.md`. Desde acá es Clase R: no se toca.*

*18 nov 2026, 06:18 UTC / 03:18 GMT−3. Lo escribe Code (Opus 5). **Borrador de REG, fuera de
`registers/`** porque `registers/` es Clase R (`CLAUDE.md`).*

**La orden:** `docs/opus/TEXTO_PARA_CODE_40_...md`, confirmada por delamor el 18 nov:
*"es lo que sigue, texto 40 vivo. Confirmo"*, con una condición suya sobre el alcance:
*"veremos qué pasa con los límites de los gates con los LLMs. **No los midas**, sólo vamos a testear
si funcionan las modificaciones al instrumento, si todo quedó bien"*.

**El nombre:** `serie2_caso3`. Los artefactos dicen `caso0` / `S2-C0`, como los dos anteriores. El
par nombre–fecha lo distingue: **18 nov 2026**, `process/serie2_caso0_20261118T061730Z`.

## 0. Correcciones de la revisión (Opus 5.5, 18 nov 2026, 06:30 UTC / 03:30 GMT−3)

*Revisado contra el repo antes de un eventual pase a `registers/`. El texto de abajo queda como lo escribió Code. Esto es lo que cambia:*

1. **"El tercer vivo seguido con `N_eff₀ ≈ 2`" (§2.1) no es exacto, según los propios datos del borrador.** El orden es: 6 nov (≈2), **16 nov (3,5–10,5)**, 17 nov (≈2), 18 nov (≈2). Seguidos son **dos**, el 17 y el 18. El del 6 nov es anterior al del 16. Lo mismo en el reporte de la BANDEJA ("los tres últimos vivos"). Lo que sí vale: de los cuatro vivos con N_eff₀ medido, tres dieron ≈2 y uno, el 16 nov, dio por encima del piso.
2. **§5, la cita partida del texto 40: resuelto, no es una divergencia del repo.** La versión commiteada siempre estuvo sana (verificado: la línea 4 de `docs/opus/TEXTO_PARA_CODE_40_…md` tiene la cita entera). El corte estaba sólo en la copia de trabajo del Codespace, por un cortar y pegar de delamor (*"fui yo"*), y se restauró con `git checkout --` (`cba1752`, NOTA en BANDEJA_code). El vivo leyó el texto correcto.
3. Sin cambios: lo verificado, lo no verificado (el default escalado a la W nunca se aplicó: `applied: False` en las 61) y lo que no se sabe. La relación entre `mu_W`, `frac_neg` y `N_eff₀` sigue declarada como hipótesis, no como medición.

---

## 1. La corrida

| | |
|---|---|
| **state_dir** | `experiments/_state_S2-C0_20261118T055650Z` (el `--check` dejó `..._055614Z`) |
| **copia** | `process/serie2_caso0_20261118T061730Z` (12 archivos) |
| **commit declarado** | `cebe655` |
| **modo** | `ZERO_SHOT`, corpus de partida 0 |
| **duración** | **1205,22 s**, `errores_fatales: []` |
| **stack** | python 3.12.1 · Linux-6.8.0-1070-azure · numpy 2.4.6 · scipy 1.17.1 · fastmcp 3.4.4 · gradio 6.20.0 · groq 1.5.0 · google-genai 2.11.0 · matplotlib 3.11.0 |
| **diff desde `serie2_caso2`** (`5287d24`) | 10 archivos, +877 −37: `coco.py`, `landscape_engine.py`, `monitor_service.py`, `calibrate.py`, `tracking/` (5) y `tools/measure/measure_coco_firing_rule.py` |

**El stack no es nuestro:** lo que el código del repo cumpla no vale como verdad de la corrida.

### Los devices

| | modelo | vueltas | llamadas | 429 | ilegibles |
|---|---|---|---|---|---|
| A | `openai/gpt-oss-120b` | 141 | 87 | **29** | 0 |
| B | `gemini-3.5-flash-lite` | 179 | 87 | 0 | 0 |
| C | `openai/gpt-oss-20b` | 154 | 91 | **20** | 1 |
| D | `allam-2-7b` | 82 | 72 | **2** | 10 |

**Los 429 aparecieron, y por orden de delamor no se miden acá.** Quedan registrados: 51 en total,
todos de Groq, ninguno en Gemini. Las decisiones `UNKNOWN` (A 27, C 18, D 1) son de las vueltas en
que la llamada no volvió. **No atribuyo**: el alcance de este vivo es el instrumento.

**Campo:** corpus 90, 94 mensajes (95 con los `SYSTEM` del join), 7 generaciones de COCO, 61
evaluaciones, `D_ckm` final −0,0009, `TOO_COLD`, **0 disparos**.

---

## 2. Lo que este vivo tenía que mostrar (punto 3 del texto 40)

### 2.1 De dónde salió cada umbral, y si era alcanzable

| | medido sobre las 61 evaluaciones |
|---|---|
| `threshold_origin` | **`valor_de_arranque` en las 61** |
| `source` | `default` en las 61 |
| umbral vigente | **0,2483** (la constante), uno solo en toda la corrida |
| `N_eff₀` | **2,011 – 2,078** (mediana 2,018) |
| `D_max` | **−0,374 a −0,313**, negativo en las 61 |
| evaluaciones con el umbral **alcanzable** | **0 de 61** |
| `D_ckm` | −0,146 a **+0,039** |

**La condición del piso apareció en las 61 evaluaciones** (`below_collapse_floor: True`). Con
`N_eff₀ ≈ 2` contra `F(20) = 2,612244`, el campo estaba **por debajo del piso del colapso**: no
había `D_ckm` positivo alcanzable, y por eso **no se escaló ningún umbral** y rigió el valor de
arranque, que ahí es inalcanzable por construcción.

**Es el tercer vivo seguido con `N_eff₀ ≈ 2`:** `serie2_caso2` (17 nov, 106 evaluaciones) y el
intento 6 (6 nov, 35) dieron lo mismo. El único con `N_eff₀` alto fue el del **16 nov** (3,5–10,5),
que es justamente el único que calibró y el único que disparó.

### 2.2 La regla de disparo contra la traza

`tools/measure/measure_coco_firing_rule.py` sobre esta corrida: **61 evaluaciones, 0 disparos, 0
desacuerdos, 0 sin datos**. Lo más cerca: `t = 7`, `D_ckm = 0,0389` contra 0,2483 (**−0,2094**).

### 2.3 El costo de las métricas

| tramo | mediana | pico | veces |
|---|---|---|---|
| **`basin_distance`** | 64,70 ms | 127,69 ms | **12 de 61** |
| `second_measure` | 7,51 ms | 28,08 ms | 61 |
| `w_only` (D.1–D.5) | 1,32 ms | 11,09 ms | 61 |
| `trace_ip` | 0,69 ms | 2,04 ms | 61 |
| el resto | < 1 ms | 7,38 ms | 61 |
| **total del bloque** | **3,03 ms** | 131,26 ms | 61 |
| `evaluation_seconds` | 59,29 ms | 214,55 ms | |

**El bloque pasó del 54% de la evaluación (serie2_caso2) al 5%.** `basin_distance` corrió **12 de
61**, que es una de cada cinco: la periodicidad hace lo que dice.

### 2.4 El campo, con las métricas del texto 37

| | 16 nov | 17 nov | **18 nov** |
|---|---|---|---|
| D.1 frustración | 0,2490 | 0,0152 | **0,0952** |
| D.2 `frac_neg` | 0,2159 | 0,0004 | **0,0078** |
| D.4 CV marginales | 0,4134 | 0,2691 | **0,4323** |
| D.5 frágil | 0,009 | 0,0 | **0,0** |
| `mu_W` | 0,076 | 0,378 | **0,301** |
| `N_eff₀` | 3,5–10,5 | ~2,0 | **~2,0** |

---

## 3. Qué quedó verificado, qué no, y qué no se pudo

**El texto 40 pide no afirmar "todo arreglado". Entonces, por partes:**

**Verificado en un vivo:**
- **la condición del piso se declara sola**, en las 61 evaluaciones, con `N_eff₀`, `F(N)` y `D_max`
  al lado. Antes esto era invisible: en `serie2_caso2` hubo que calcularlo a mano **después**;
- **`threshold_origin` viaja en cada evaluación** y dice cuál de los tres orígenes rigió;
- **la verificación de los disparos corre como comando** y da 0 desacuerdos;
- **el costo de las métricas bajó de 54% a 5%**, y `basin_distance` se mide una de cada cinco;
- **la GUI lee un vivo de verdad en modo en vivo** por segunda vez, ahora con el eje autoescalado y
  19 gráficos. Exportación: `docs/tasks/TRACKING_serie2_caso3_18nov2026.html`.

**NO verificado, y es lo que más importa decir:**
- **el default escalado a la W nunca se aplicó.** `applied: False` en las 61, porque el campo estuvo
  bajo el piso. **La rama que el texto 39 construyó sigue sin probarse en un vivo**: lo único que se
  probó es la rama que declara que no se puede. Hace falta un vivo con `N_eff₀` por encima de
  `F(20) = 2,612` — y los tres últimos no lo tuvieron.

**No se pudo:**
- **nada que dependiera de que COCO disparara**: con 0 disparos, el efecto del umbral sobre `alpha`
  no tiene un solo caso vivo. Lo medido sobre eso sigue siendo el cálculo del 18 nov sobre la traza
  del 16, que es **parcialmente circular** y está declarado así.

---

## 4. Lo que no sé

- **Por qué `N_eff₀` se queda en ~2 en tres vivos seguidos** y el del 16 nov no. Lo que separa a ese
  vivo, medido: `mu_W` 0,076 contra 0,30–0,38, y `frac_neg` 0,216 contra 0,0004–0,0078. **No
  establezco la relación**: es una hipótesis, no una medición.
- **Si los 51 `429` cambiaron algo del campo.** Por orden de delamor no se midió.
- **Por qué `allam-2-7b` tuvo 10 ilegibles** (ayer tuvo 1) y por qué D sigue haciendo la mitad de
  vueltas que los otros.

## 5. Una divergencia que no es del vivo

`docs/opus/TEXTO_PARA_CODE_40_...md`, línea 4: la cita de delamor quedó **partida por un texto
pegado adentro** — *"y vamos a hacer un vivo más, par**Va después del texto 39**a ver si está todo
fixeado"*. Lo encontró delamor. Es `docs/opus/`, así que no lo toco: queda dicho acá.
