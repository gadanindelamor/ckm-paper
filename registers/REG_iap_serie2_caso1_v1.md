# REG_iap_serie2_caso1_v1 — el vivo del 16 nov 2026 (antes DRAFT_REG_serie2_caso1_v1)

*Pasado a `registers/` el 17 nov 2026 (22:36 UTC / 19:36 GMT−3), por orden explícita de delamor ("revisar y pasar los drafts de regs, confirmo… primero revisalos y modificalos, y luego lo pasás"), revisado y corregido antes por Opus 5.5 (sección de corrección fechada, `2d60425`). Antes era el borrador `docs/tasks/DRAFT_REG_serie2_caso1_v1.md`. Desde acá es Clase R: no se toca.*

*16 nov 2026, 03:46 UTC / 00:46 GMT−3. Lo escribe Code. **Borrador de REG, entregado fuera de
`registers/`** porque `registers/` es Clase R (`CLAUDE.md`): si delamor lo pasa, ese pase ocurre y queda
fechado. El nombre va en inglés por la regla del 15 nov, con el prefijo `REG_` como marcador de clase.*

**La orden:** delamor, 16 nov 2026 — *"delamor ordena el vivo ahora, en estas condiciones"*, con cinco
puntos. Este registro es el punto 5, **además de lo que el caso ya guarda**.

---

## 0. CORRECCIÓN — 17 nov 2026 (01:35 UTC / 22:35 GMT−3): el vivo **sí** comprimió, seis veces

*Sección nueva, agregada el 17 nov 2026 por Code (Opus 5), commit `ee0bec8`, con la respuesta de Opus
a `P39` (`DECISIONES_opus.md`, 17 nov). **El cuerpo de abajo no se reescribe:** queda como se midió el
16 nov, y esta sección dice qué de eso hay que leer distinto.*

**Lo que dice el cuerpo:** `coco.triggers : 0`, y la pregunta abierta *"si que COCO no haya disparado
ninguna vez es lo esperado"*.

**Lo medido el 17 nov, sobre las 42 líneas de `monitor_trajectory.jsonl` de la misma corrida**
(`process/serie2_caso0_20261116T034400Z/`), al armar la GUI de seguimiento:

- **`panel.thermostat.stop_applied` es `True` en 6 evaluaciones:** `t = 4, 7, 12, 17, 18, 19`.
  **COCO comprimió seis veces.**
- **`panel.coco.triggers` llega a 1, 2 y 3** dentro de una generación, y **vuelve a 0 cuando COCO
  renace.** Las generaciones cambian en `t = 11, 15, 25, 35`: el contador se reinicia cuatro veces.
- **El `0` del cuerpo es el valor final, no el total de la corrida.** La última evaluación cae en la
  generación 5, que no disparó, y es el panel que guarda el log del driver.
- **`Delta_r_compressions_norm` cierra en 4,24**, no en 0.
- **`landscape_delta`** —el `cS_antes`/`cS_despues` de cada compresión— existe en **18 de 42**.

**Qué cambia de forma, y qué no.** No cambia ningún número del cuerpo: los cinco valores que lista
son los del panel final y están bien leídos. Cambia **la pregunta**: no es *"¿por qué COCO no disparó
ninguna vez?"* sino **"COCO comprimió seis veces en los primeros 20 minutos y ninguna en los últimos
7"**. La lectura sigue siendo de delamor.

**Cómo se ve sin leer JSON:** `docs/tasks/TRACKING_serie2_caso1_16nov2026.html`, gráfico `coco` — la
línea de `triggers` sube y cae con cada generación, y las seis marcas verticales son las
compresiones.

---

## 0b. CORRECCIÓN — 17 nov 2026 (22:35 UTC / 19:35 GMT−3): COCO disparó cuando su regla lo pedía, y Qwen no era nuevo

*Agregada por Opus 5.5 al revisar el borrador para pasarlo a `registers/`, a pedido de delamor ("los revisás, los corregís, yo la confirmo"). El cuerpo no se reescribe.*

- **La regla de disparo, contra lo registrado.** Medido por Code el 17 nov, dicho en el chat de delamor y registrado por Opus en `docs/opus/decisiones_en_el_acto.md` (17 nov, 02:05 UTC). La regla, leída en `coco._classify_zone`, es `D_ckm ≥ umbral` **y** `frac_rec < frac_rec_min` → zona `deep` → dispara. Sobre las 42 evaluaciones: **0 desacuerdos**. Los 6 disparos de la sección 0 (t = 4, 7, 12, 17, 18, 19) son exactamente las 6 veces en que se cumplieron las dos condiciones. El umbral baja entre ciclos (0,310 → 0,248 → 0,186), porque se recalibra.
- **"Es el primer vivo con Qwen" (§7, "Lo que no sé") es falso.** `grep -c "qwen/qwen3.8-27b"` sobre los logs de los intentos 2, 3, 4, 5 y 6 de `serie2_caso0` (en `experiments/`) lo encuentra en todos. Qwen estuvo en los vivos anteriores.

---

## 1. La corrida

| | |
|---|---|
| **nombre del vivo, por decisión** | **`serie2_caso1`** (decisión del 13 nov 2026) |
| **nombre que escribieron los artefactos** | `serie2_caso0` / `S2-C0` — **ver §2: no se tocó código** |
| **driver** | `iap_chatroom/tests/test_caso_serie2_caso0.py`, disparado con `iap_chatroom/correr_caso0.sh`. **No hay otro driver de la serie 2** |
| **commit del vivo** | **`6d21c49`** — declarado por el propio driver en su log (`repo_commit`), no leído de `git` después |
| **modo** | `ZERO_SHOT`, corpus de partida **0**, sin seed, sin agentes, sin coordinador (declarado en el log) |
| **state_dir** | `experiments/_state_S2-C0_20261116T032324Z` (oneshot: nuevo, no se pisó nada) |
| **copia** | `process/serie2_caso0_20261116T034400Z/` — 13 archivos, 2,7 MB |
| **consola** | `logs/serie2_caso1_20261116T032324Z_console.log`, 733 líneas |
| **duración real** | **1205,12 s** |
| **errores fatales** | **ninguno** (`errores_fatales: []`) |
| **intervención durante el vivo** | **ninguna.** Tampoco se corrió git mientras corría: un `pull --rebase` podría reescribir archivos de `services/` o `iap_chatroom/` que el server tiene cargados |

### El `--check`, antes

Cuatro llamadas, una por modelo, como pide el punto 3. Corpus 0 y canal 0 verificados por MCP.
Dejó su propio `state_dir` con el log del server: `experiments/_state_S2-C0_20261116T032233Z` (12 KB).

```
A device_a  groq    openai/gpt-oss-120b      OK   0.362s
B device_b  gemini  gemini-3.5-flash-lite    OK   0.461s
C device_c  groq    openai/gpt-oss-20b       OK   0.167s
D device_d  groq    qwen/qwen3.8-27b         OK   0.146s
```

### El gate de los vivos — corrió de verdad por primera vez

En el log del server de **las dos** corridas (el `--check` y el vivo), línea 6:

```
[gate] 37 .py mirados · 0 escrituras con ruta fija · 9 que resuelven por la corrida. El vivo arranca.
```

**No frenó.** No hubo nada que atravesar, así que `--correr-igual` no se usó y no hay ninguna razón
declarada en el log por ese lado. Es el mismo número que se midió el 14 nov al construirlo.

---

## 2. El nombre: no se tocó código, y por qué — medido

El punto 2 de la orden dice: *"Si el caso es una constante, cambiala. Si hace falta más que una
constante o un prefijo, no toques código: corré como está y declaralo en el registro."*

**Hace falta más.** Medido antes de disparar:

| qué | dónde |
|---|---|
| `NOMBRE = "serie2_caso0"` | el driver, **una** constante, usada en **11 lugares derivados** (nombres de log, la carpeta de la copia, los textos del log) |
| **`CASE = "S2-C0"`** y `SERIES = "S2"` | **`iap_chatroom/ckm_monitor.py:197-198` — código del instrumento**, no del caso. Es el campo `case` del panel |
| `_state_S2-C0_$SELLO` y `STATE_DIR_FIJO` | `iap_chatroom/correr_caso0.sh` |
| el nombre del archivo del driver y sus docstrings | `test_caso_serie2_caso0.py` |

Y **al menos ocho aserciones, en tres archivos de tests**, lo afirman: `caso.NOMBRE == "serie2_caso0"`,
`CASE == "S2-C0"`, `caso.STATE_DIR == …/_state_S2-C0`, `"experiments/_state_S2-C0" in doc`,
`'_state_S2-C0_$SELLO' in script` (los cinco en `tests/test_caso_serie2_caso0_diseno.py`),
`estado["case"] == "S2-C0"` dos veces en `tests/test_serie2_caso0_cp1.py`, y
`linea["case"] == "S2-C0"` en `tests/test_bootstrap_calibra_y_registra.py`. **19 archivos de `tests/`
mencionan el nombre.**

**Consecuencia declarada:** este vivo **es `serie2_caso1` por decisión**, y **todo lo que escribió dice
`serie2_caso0` / `S2-C0`** — el `state_dir`, la carpeta de `process/`, el log del driver y el campo
`case` de los 42 paneles. **El par nombre–fecha es lo que los distingue** (DEFS §N): el vivo
`serie2_caso1` es el del **16 nov 2026, commit `6d21c49`**. Renombrar es una TASK aparte.

---

## 3. Lo que midió el vivo

### El objetivo del caso — **COCO se conectó**

```
coco.connected     : True
coco.generation    : 5
coco.n_evaluations : 42
coco.w_version_id  : 43cbe447ab409702
coco.triggers      : 0
```

### El campo

```
corpus_size (textos)     : 71
message_count            : 75
D_ckm                    : 0.0036
temp_signal              : TOO_COLD
rebuild_senal / causa    : False / None
n_decisiones_registradas : 29
```

### Por device

| device | modelo | vueltas | llamadas | 429 | decisiones |
|---|---|---|---|---|---|
| `device_a` | `openai/gpt-oss-120b` (groq) | 195 | 74 | 0 | INTERACT 20 · OP_SILENCE 34 · SKIP 141 |
| `device_b` | `gemini-3.5-flash-lite` (gemini) | 228 | 84 | **0** | INTERACT 14 · OP_SILENCE 56 · SKIP 158 |
| `device_c` | `openai/gpt-oss-20b` (groq) | 198 | 84 | 0 | INTERACT 24 · OP_SILENCE 34 · SKIP 138 · **UNKNOWN 2** |
| `device_d` | `qwen/qwen3.8-27b` (groq) | **31** | 34 | 0 | INTERACT 13 · **LEAVE 1** · OP_SILENCE 7 · SKIP 10 |

**Tres cosas que se nombran y no se interpretan:**

1. **`device_d` (Qwen) emitió un `LEAVE` y quedó en 31 vueltas** contra 195–228 de los otros tres. Las
   dos cosas están en la tabla y **la relación entre ellas no se mide acá**.
2. **`device_c` dio 2 `UNKNOWN`.** Es el marcador de ausencia del filtro, no una decisión del modelo.
3. **`device_b` (Gemini) hizo 84 llamadas sin un solo `429`.** La cuota diaria medida el 22 oct era de
   20 requests por día y por modelo; este modelo (`gemini-3.5-flash-lite`) ya había aguantado 68.

---

## 4. La línea del campo que leen los devices (`P38`), en este vivo

El punto 5 pide declarar *"que la línea del campo del gate es la misma que en los vivos anteriores
(`P38`: tres claves llegan como `None`, leído en git desde el 20 jul)"*.

**Lo declarado, y de dónde sale cada mitad:**

- **leído en el código** (`tools/measure/measure_gate_field_line.py`, 16 nov): la línea es
  `Field state: D_ckm=… | temp_signal=… | c_S=None | fi=None | Delta_r=None`. `c_S` **existe en el panel
  de Monitor con ese nombre y no viaja a `get_state()`** (transporte); `fi` y `Delta_r` **no existen con
  ese nombre en ninguna parte** (nombre: el panel tiene `fabrication_index` y varios `Delta_r_*`);
- **leído en git** (Opus, 16 nov): el gate pide esas claves desde `376fc00` (20 jul) y `ckm_monitor.py`
  nunca las tuvo, **así que los vivos anteriores también vieron `None`**;
- **medido dentro de este vivo, y esto es nuevo:** `monitor_trajectory.jsonl` tiene **42 líneas y las
  42 traen la clave `c_S`**. Últimos valores del panel: `c_S = 0.17`, `fabrication_index = 0.0`,
  `D_ckm = 0.0036`, `Delta_r_sum = 6.0`. **El instrumento calculó `c_S` cuarenta y dos veces y ninguna
  llegó al device.** La mitad de transporte de `P38` deja de ser una lectura del código y pasa a ser
  una medición de la corrida.
- **lo que no se pudo medir:** el prompt del gate **no se registra**. `grep -o "Field state:"` sobre
  `device_log.jsonl` da **0**. Así que la línea exacta **de esta corrida** no está guardada; lo que está
  guardado es lo que el panel calculó y lo que cada device decidió.

**El system prompt** no explica los cinco valores, por diseño (el comentario del caso lo dice: es lo que
el caso 0.4a aisló). No se tocó.

---

## 5. El stack de esta corrida — y por qué se declara aparte

El punto 5 lo pide así: *"las versiones del stack… **lo que el código del repo cumpla no vale como
verdad de la corrida, porque el stack no es nuestro**"*.

**El log del driver declara `python` y `platform` y nada más.** Lo que sigue se midió aparte, en la
misma máquina y la misma sesión:

| | |
|---|---|
| python | **3.12.1**, CPython |
| numpy | **2.4.6** |
| scipy | 1.17.1 |
| scikit-learn | **1.9.0** (la línea que `pyproject.toml` declara con `~=1.9.0`) |
| fastmcp | 3.4.4 |
| httpx | 0.28.1 |
| gradio | 6.20.0 · fastapi 0.139.0 · uvicorn 0.51.0 |
| sistema | **Linux-6.8.0-1070-azure-x86_64-with-glibc2.39** |
| máquina | x86_64, **2 CPUs** |

**Modelos y proveedores de esta corrida:** `device_a` → **groq** `openai/gpt-oss-120b`; `device_b` →
**gemini** `gemini-3.5-flash-lite`; `device_c` → **groq** `openai/gpt-oss-20b`; `device_d` → **groq**
`qwen/qwen3.8-27b`. Los cuatro **como están en `DEVICES`, sin cambios**, Qwen incluido por decisión de
delamor.

**Lo que esto no dice:** ninguna de estas versiones fue elegida ni fijada por el proyecto, salvo
`scikit-learn`, que `pyproject.toml` acota con `~=1.9.0` y que acá corre en **1.9.0**. El resto es lo
que la máquina tenía. **Un test en verde del repo no afirma nada sobre el stack**, y los modelos son
servicios de terceros cuyo comportamiento no se versiona acá: `gpt-oss-120b` del 16 de noviembre puede
no ser el de ayer, y eso **no es observable desde este repo**.

---

## 6. El diff desde el intento 6 (`c64b7a7`)

El punto 5 lo pide así: *"qué era distinto, **sin decir que se aisló nada**"*. Medido con
`git diff --stat c64b7a7..HEAD -- services/ iap_chatroom/ ':(exclude)iap_chatroom/tests/' ':(exclude)*_state*'`:

**20 archivos, +1380 / −120.**

| archivo | líneas | qué entró, leído de la traza de cada cambio |
|---|---|---|
| `iap_chatroom/run_dir.py` | **+231, nuevo** | el oneshot (11 nov): directorio nuevo por corrida, y si existe no arranca |
| `iap_chatroom/gate_vivos.py` | **+205, nuevo** | el gate (14 nov), el que corrió hoy por primera vez |
| `services/monitor_service.py` | +251 | entre otras cosas, el `por_autor` del panel (14 nov) |
| `services/landscape_engine.py` | +202 | `epsilon_empate` (6 nov) y `presente_vertical_por_autor` (14 nov) |
| `services/corpus_service.py` | +153 | el autor en el corpus (14 nov, `TASK_w_author_v1`) |
| `iap_chatroom/ckm_monitor.py` | +75 | el canal pasa el `device_id` a la ingesta (14 nov) |
| `iap_chatroom/correr_caso0.sh` | +69 | el oneshot en el disparador |
| `services/ckm_landscape_config.py` | +53 | — |
| `iap_chatroom/server.py` | +43 | la llamada al gate y `--correr-igual` |
| `services/coco.py` | +39 | — |
| `services/node_extractor.py`, `iap_chatroom/autonomous_device.py` | +26 cada uno | — |
| `services/behavior_graph.py` | +25 | — |
| `iap_chatroom/api_routes.py` | +21 | — |
| `iap_chatroom/providers/gemini_provider.py` | +16 | el provider de `device_b` |
| `services/analytics.py`, `iap_chatroom/agent_device_skin.py` | +15 cada uno | — |
| `services/calibrate.py` | +14 | — |
| `iap_chatroom/startup.py` | +11 | — |
| `services/ckm_trust_rule.py` | +10 | — |

**Lo que este §6 afirma y lo que no.** Afirma **qué archivos cambiaron y en cuántas líneas**, medido con
un comando, y nombra lo que entró donde la traza del proyecto lo dice. **No afirma que nada se haya
aislado:** entre el intento 6 y hoy cambiaron veinte archivos del instrumento a la vez, el stack no es
el mismo y los modelos son servicios de terceros. **Cualquier diferencia entre este vivo y el intento 6
tiene al menos veinte causas candidatas dentro del repo, y un número desconocido afuera.**

---

## 7. La forma del PROTOCOLO §10.8

### Lo que sí

Corrí `git pull --rebase --autostash origin main` antes (already up to date, `6d21c49`). Medí el diff
desde `c64b7a7`, el stack y las dos constantes del nombre con sus ocho aserciones. Corrí `--check`
—cuatro llamadas, los cuatro OK—. **Disparé el vivo** y lo dejé correr 1205 s **sin ninguna
intervención y sin correr git**. Leí **el resumen** del log, no el log entero. Medí la línea del campo
por el código y la clave `c_S` en las 42 líneas de la trayectoria del panel. Escribí este registro.

### Lo que no

**No toqué código:** ni `NOMBRE`, ni `CASE`, ni el `.sh`, ni los tests, ni `services/`, ni
`iap_chatroom/`. **No atravesé el gate** —no frenó, así que no hubo nada que atravesar— y `--correr-igual`
no se usó. No intervine en el canal, no publiqué en la UI, no toqué el `state_dir` durante la corrida.
No regeneré ni borré nada: las dos corridas (`--check` y vivo) dejan su `state_dir`, y el caso hizo su
propia copia a `process/`. No corrí la suite: no cambié código.

### Lo que no sé

- **La línea exacta del campo de esta corrida.** No se registra (`grep -o "Field state:"` sobre
  `device_log.jsonl` → **0**). Lo que sé es qué arma el código y qué calculó el panel.
- **Por qué `device_d` quedó en 31 vueltas y emitió un `LEAVE`.** Están las dos cosas medidas y **la
  relación no**. Es el primer vivo con Qwen.
- **Si `D_ckm = 0.0036` con `TOO_COLD` y `triggers = 0` es lo esperado** con COCO conectado y 42
  evaluaciones. El objetivo del caso era que COCO se conectara, y se conectó; **qué significa que no
  haya disparado ninguna vez es lectura de delamor.**
- **Nada sobre el stack ni sobre los modelos más allá de sus versiones.** No es observable desde acá.
- **Si este vivo es comparable con el intento 6.** El §6 dice por qué no lo afirmo.
