# REG_iap_serie2_caso2_v1 — el vivo del 17 nov 2026 (antes DRAFT_REG_serie2_caso2_v1)

*Pasado a `registers/` el 17 nov 2026 (23:32 UTC / 20:32 GMT−3), por orden explícita de delamor ("pasar a registers/ el borrador del vivo de hoy… confirmo"), revisado y corregido antes por Opus 5.5 (sección 0). Antes era `docs/tasks/DRAFT_REG_serie2_caso2_v1.md`. Desde acá es Clase R: no se toca.*

*17 nov 2026, 23:24 UTC / 20:24 GMT−3. Lo escribe Code (Opus 5). **Borrador de REG, entregado fuera
de `registers/`** porque `registers/` es Clase R (`CLAUDE.md`): si delamor lo pasa, ese pase ocurre y
queda fechado.*

**La orden:** `docs/opus/TEXTO_PARA_CODE_38_v2_REPO_CKM_live_run_serie2_caso2_17nov2026.md`.

**El nombre:** el vivo es **`serie2_caso2`** por decisión (el del 16 nov fue `serie2_caso1`). Todo lo
que escribió dice `caso0` / `S2-C0`: la constante vive en el instrumento y renombrarla es otra TASK.
El par nombre–fecha lo distingue: **17 nov 2026**, carpeta
`process/serie2_caso0_20261117T230350Z`.

---

## 0. CORRECCIÓN — 17 nov 2026 (23:32 UTC / 20:32 GMT−3): dos frases del §2.2

*Agregada por Opus 5.5 al revisar el borrador para pasarlo a `registers/`, a pedido de delamor. El cuerpo no se reescribe.*

- **"Comprimir no degradaba" (§2.2).** Lo que mide `calibrate` no es la compresión de COCO. Es `D_ckm` a lo largo del camino W_λ, que interpola entre la W y su extremo colapsado. Con `N_eff₀` por debajo del piso, acercarse al colapso lleva N_eff hacia F(20) = 2,612, por encima de `N_eff₀`, y `D_ckm` baja en vez de subir. Por eso `d_max = 0` y `d_colapso` negativo.
- **"Esto es exactamente lo que… las DEFS registran" (§2.2, DEFS v21 §968).** No es el mismo mecanismo. §968 describe el umbral que cae entre dos valores de una **grilla discreta**, con A0 entero (la forma vieja, por conteo). Hoy pasó otra cosa: `N_eff₀` quedó por debajo del piso y la cota continua D_max = 1 − ln F(N) / ln N_eff₀ dio negativa. Las dos terminan en un umbral inalcanzable, por caminos distintos. Lo que sí coincide es la frase de delamor del 12 nov: los defaults, *"en la escala matemática posible"*.

---

## 1. La corrida

| | |
|---|---|
| **state_dir** | `experiments/_state_S2-C0_20261117T224316Z` |
| **copia** | `process/serie2_caso0_20261117T230350Z` (12 archivos) |
| **commit declarado en el log** | `5287d24` |
| **modo** | `ZERO_SHOT`, corpus de partida 0, sin seed, sin agentes, sin coordinador |
| **duración** | **1201,77 s**, `errores_fatales: []` |
| **el `--check` previo** | dejó `experiments/_state_S2-C0_20261117T224244Z`, que queda como traza |
| **stack** | python 3.12.1 · Linux-6.8.0-1070-azure · numpy 2.4.6 · scipy 1.17.1 · fastmcp 3.4.4 · fastapi 0.139.0 · uvicorn 0.51.0 · gradio 6.20.0 · groq 1.5.0 · google-genai 2.11.0 · matplotlib 3.11.0 |

**El stack no es nuestro:** lo que el código del repo cumpla no vale como verdad de la corrida.

### Los devices

| | provider / modelo | perspectiva | vueltas | llamadas | errores | 429 | ilegibles |
|---|---|---|---|---|---|---|---|
| A | groq / `openai/gpt-oss-120b` | where the water comes from | 103 | 111 | 0 | **0** | 0 |
| B | gemini / `gemini-3.5-flash-lite` | how it is distributed | 212 | 116 | 0 | **0** | 0 |
| C | groq / `openai/gpt-oss-20b` | who pays and how much | 158 | 121 | 0 | **0** | 0 |
| D | groq / **`allam-2-7b`** | what could go wrong in the next 20 years | 35 | 69 | 0 | **0** | 1 |

**Qwen salió** (delamor, 16 nov). **`allam-2-7b` entra hoy**, elegido por Code y declarado en el
comentario de `DEVICES`: de los 11 modelos que la cuenta de Groq ve, sólo cinco son de chat, y es el
único que no es Qwen ni repite la familia de A y C. **Cero 429 en los cuatro**, que era el riesgo
declarado antes de correr (TPM 6000 contra 8000, contexto ~4k).

**Lo que no se sabe:** por qué D hizo 35 vueltas contra 103–212. Lo mismo le pasó a Qwen el 16 nov
(31 vueltas). **Dos modelos distintos en el mismo lugar del caso, con el mismo número bajo.** No
establezco relación.

---

## 2. El objetivo: COCO

| | 16 nov (`serie2_caso1`) | **17 nov (`serie2_caso2`)** |
|---|---|---|
| conectado | sí | **sí** |
| evaluaciones | 42 | **106** |
| generaciones | 5 | **11** |
| compresiones aplicadas | **6** | **0** |
| umbrales | `calibrate` (0,186–0,310) | **`default` (0,40)** |
| `D_ckm` | hasta +0,491 | **máximo +0,028** |
| señal | TOO_COLD al cerrar | **TOO_COLD en 100 de 106** |
| corpus / mensajes | 71 / 75 | **135 / 139** |

### 2.1 La regla contra la traza: **0 desacuerdos en 106**

Medido con el comando nuevo, `tools/measure/measure_coco_firing_rule.py`, que **importa** la regla de
`COCO._classify_zone` en vez de reescribirla y verifica que la línea que dispara en `observe()`
—`if zone in ("degrading", "deep")`— siga diciendo lo mismo.

Sobre las 106 evaluaciones: **0 disparos, 0 desacuerdos, 0 sin datos**. Lo más cerca que estuvo:
`t = 22`, `D_ckm = 0,0284` contra umbral `0,4000` — un margen de **−0,3716**.

El mismo comando sobre el vivo del 16 nov reproduce lo medido a mano ese día: **6 disparos**
(`t = 4, 7, 12, 17, 18, 19`), **0 desacuerdos en 42**.

### 2.2 Por qué no disparó — y la parte que **no** es "no se degradó"

La calibración **no cerró** en ninguna evaluación: `estado: no_calibrado`, `causa:
no_calibrado:no_se_para`, en las 106. Sus condiciones, contra las del 16 nov:

| | 16 nov | 17 nov |
|---|---|---|
| `d_max` | 0,667 | **0,0** |
| `lambda_de_d_max` | 0,25 | **0,0** |
| `d_colapso` / `margen_se_para` | +0,584 | **−0,287** |
| estado | `calibrado` | **`no_calibrado`** |

**Comprimir no degradaba:** no hubo ningún λ donde `D_ckm` subiera. Sin eso no hay con qué fijar
umbrales, y rigieron los del código.

**Y hay algo más fuerte, que es el hallazgo del día.** Con la cota de Opus
—`D_max = 1 − ln F(N) / ln N_eff₀`, con el piso del colapso `F(20) = 2,612244` medido en
`landscape_engine`— se puede preguntar si el umbral era **alcanzable**:

| generación | evaluaciones | `N_eff₀` | `D_max` alcanzable |
|---|---|---|---|
| 1 | 11 | 1,999 | **−0,386** |
| 2–10 | 85 | 2,018 – 2,061 | **−0,328 a −0,368** |
| 11 | 10 | 1,998 | **−0,387** |

**`D_max` fue negativo en las 106 evaluaciones.** Con `N_eff₀ ≈ 2` y un piso de colapso de 2,61,
**ningún `D_ckm` positivo era alcanzable**: COCO no podía disparar con 0,40, ni con 0,2483, ni con
ningún umbral. Lo mismo pasó en el **intento 6** (6 nov): 35 de 35. En el vivo del 16 nov, en cambio,
el umbral vigente fue alcanzable en **42 de 42**.

Esto es exactamente lo que delamor dejó dicho el 12 nov —*"los defaults se cambian a algo en la
escala matemática posible al menos"*— y lo que las DEFS registran desde antes
(`DEFS_CKM_estado_actual_v21` §968, origen `REG_wmixta_forzado_paso3_v1`): **el modo de muestreo fija
A0, A0 fija la grilla, y la grilla determina si COCO puede actuar.**

### 2.3 ¿Y si fuera el transporte? — medido, y no lo es

delamor preguntó si el `N_eff₀ ≈ 2` podía venir del transporte entre Monitor y COCO (la misma clase
de cosa que `P38`: una cantidad que se calcula y no viaja). **Medido sobre las 106 evaluaciones:**

- `w_matches: True` en las 106, `w_eff.same: True` en las 106, y COCO ve los **20** nodos;
- **Monitor tiene el mismo número:** su `N_eff₀` va de 1,997 a 2,209 (mediana 2,037), contra 1,998 a
  2,061 de COCO.

**Los dos lados coinciden: el 2 no viene del canal entre ellos, viene del campo.**

Lo que sí separa a las dos corridas:

| | 16 nov | 17 nov |
|---|---|---|
| `mu_W` (COCO) | 0,076 | **0,378 — 5×** |
| `frac_neg` (D.2) | 0,2159 | **0,0004** |
| frustración (D.1) | 0,2490 | **0,0152** |
| `beta_c` de COCO | 1,107 / inf | **0,368–0,394** |
| `N_eff₀` | 3,5 – 10,5 | **~2,0** |

**La W de hoy salió casi toda positiva y cinco veces más pesada.** `N_eff₀ ≈ 2` queda **por debajo
del piso de colapso** `F(20) = 2,612`: no hay nada que degradar, y `calibrate` lo dijo con
`d_max = 0`.

**Lo que es medición y lo que no:** los números de la tabla son medidos. Que el `mu_W` alto **cause**
las dos órbitas es un mecanismo plausible y **no lo verifiqué**. Y **por qué** la W salió casi sin
negativos hoy, con 135 textos contra 71, **no lo medí**: eso es del corpus, no del instrumento.

---

## 3. Lo que este vivo estrenó

**Las métricas del texto 37, adentro y en la traza.** Las 106 líneas llevan `field_metrics`,
`second_measure`, `trace_ip` y `field_metrics_seconds`. Sobre la W de esta corrida (N = 20):

| | 16 nov | 17 nov |
|---|---|---|
| D.1 frustración | 0,2490 | **0,0152** |
| D.2 `frac_neg` | 0,2159 | **0,0004** |
| D.4 CV de marginales | 0,4134 | **0,2691** |
| D.5 `dyadic` | False | **False** |
| D.5 frágil | 0,009 | **0,0** |

**La W de hoy casi no tiene peso negativo** (`frac_neg` 0,0004 contra 0,216) y está **casi sin
frustración**. No lo interpreto: es lo que midió.

**La GUI de seguimiento corrió en modo en vivo durante la corrida** —su primera prueba contra un vivo
de verdad— y no falló. La exportación estática de este vivo:
`docs/tasks/TRACKING_serie2_caso2_17nov2026.html`, 18 gráficos, uno de ellos nuevo: **la regla de
COCO contra lo registrado**.

### 3.1 El costo, medido en el vivo, contra lo que yo había declarado

| tramo | mediana | pico |
|---|---|---|
| **`basin_distance`** | **66,92 ms** | **235,13 ms** |
| `second_measure` | 7,37 ms | 39,77 ms |
| `trace_ip` | 1,16 ms | 5,42 ms |
| `w_only` (D.1–D.5) | 1,46 ms | 3,35 ms |
| el resto de la cadena | < 1 ms | 2,24 ms |
| **total del bloque** | **70,02 ms** | 240,37 ms |
| `evaluation_seconds` | 130,53 ms | 412,06 ms |

**El bloque fue el 54% de la evaluación**, contra el 20% que yo había declarado el 17 nov a la
mañana. La diferencia es toda `basin_distance`: lo había medido en **0,17 ms** sobre una W de prueba
donde σ caía pegado a la frontera y la búsqueda cortaba en el primer flip. Con σ adentro de su
cuenca busca hasta `k_max`, y eso es otro orden.

**Corregido en el mismo movimiento**, usando la salida que la propia TASK dejaba prevista
(*"declará cada cuántas evaluaciones se calcula, si su costo lo pide"*): se mide **una de cada 5**
(`MonitorService.BASIN_DISTANCE_CADA`), y las otras **declaran la causa** en vez de dejar un hueco.
La cantidad no cambió: cambió cada cuánto se mide. Reversible poniendo la constante en 1.

---

## 4. Lo que se tocó después del vivo, por orden de delamor

**Los umbrales por default de COCO** (`services/coco.py`), E3, decidido por delamor:
*"los umbrales, los podés fijar en valores sensatos, los default de la config"*.

    D_CKM_THRESHOLD   0.40  →  0.2483
    FRAC_REC_MIN      0.60  →  0.7076

**De dónde salen:** son el **par central de los cinco que produjo la calibración** en el vivo del 16
nov, leídos de su trayectoria. Los cinco, tal como co-ocurrieron:

| D | FR | evaluaciones que rigió |
|---|---|---|
| 0,1858 | 0,7953 | 10 |
| 0,2267 | 0,7388 | 10 |
| **0,2483** | **0,7076** | **4 ← el central por D** |
| 0,2922 | 0,6429 | 7 |
| 0,3103 | 0,6165 | 11 |

Es un par **que ocurrió**, no un promedio: los dos se mueven juntos y en sentido contrario, así que
mezclar la mediana de uno con la del otro podría armar una combinación que ninguna calibración
produjo.

**Por qué se cambiaron**, con lo medido:
1. los anteriores **se calibraron sobre la forma lineal por conteo** (`REG_destruccion_recuperacion_v1`,
   jun 2026), que es `deprecated_d_ckm` desde el 5 oct 2026. Lo que hoy entra al umbral es `d_ckm`,
   la logarítmica por masa de cuenca: **eran umbrales de otra cantidad**. Ya estaba escrito en el
   docstring de `services/calibrate.py`;
2. **caían los dos del lado menos sensible de todo lo calibrado que existe**: 0,40 contra 0,186–0,310
   y 0,60 contra 0,617–0,795;
3. `services/calibrate.py` apareció el **10 oct 2026**; las constantes se escribieron el **25 jun
   2026** (`ebdfae1`), tres meses y medio antes de que la calibración existiera.

**Lo que el cambio NO resuelve, y hay que decirlo junto:** en **esta** corrida no habría cambiado
nada. Con `N_eff₀ ≈ 2`, `D_max` es negativo y **ningún umbral fijo es alcanzable**. El umbral nuevo
deja de ser alcanzable cuando `N_eff₀ < 3,587`; el viejo, cuando `N_eff₀ < 4,955`. **Escalar el
default a cada W sigue pendiente**, y es de delamor.

**Y una consecuencia que no es sobre cuándo dispara:** mover el umbral cambia **cuánto comprime**,
porque `_alpha_for` normaliza `D_ckm` sobre `[threshold, 1.0]`. Con el mismo campo
(`D_ckm = 0,515`): alpha **0,2521** con 0,40 y **0,2113** con 0,2483 — compresión **más fuerte**. Lo
encontró `tests/test_coco.py`, cuyo docstring lo había anticipado: *"si se recalibran, los valores de
acá se mueven y este test lo va a decir"*.

---

## 5. Divergencias

1. **Le dije a delamor que hoy `N_eff₀` rondó 8,5 y que por eso 0,40 era alcanzable. Es falso, y el
   número era de otra corrida.** Lo leí del log del driver **del 16 nov** y lo atribuí al de hoy. Lo
   medido: `N_eff₀ ≈ 2,0` en las once generaciones de hoy, y `D_max < 0` en las 106 evaluaciones —
   **0,40 no era alcanzable**, ni ningún otro umbral. La conclusión se da vuelta: no es sólo que el
   campo no se degradó, es que **no podía cruzar nada**.
2. **El costo de las métricas nuevas: declaré 20% de la evaluación y el vivo midió 54%** (§3.1).
3. **El comentario de `coco.py` decía `D_ckm > 0.40` y el código dispara en `>=`** (`_classify_zone`
   devuelve `stable` sólo si `D_ckm < threshold`). Corregido al fijar los valores nuevos.

## 6. Lo que queda abierto, y es de delamor

- **Escalar el default a cada W** (lo del 12 nov): con `N_eff₀ ≈ 2` ningún umbral fijo sirve.
- **Por qué `N_eff₀` se quedó en ~2** las once generaciones, contra 4,1–8,5 el 16 nov.
- **Por qué el device D hace ~1/4 de las vueltas de los otros**, con dos modelos distintos.
- Si este borrador pasa a `registers/`.
