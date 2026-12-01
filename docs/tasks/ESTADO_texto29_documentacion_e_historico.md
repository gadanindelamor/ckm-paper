# ESTADO — texto 29 (la documentación y el histórico)

*Lo escribe Code (Opus 5) en el Codespace. Última escritura: 2026-11-09 22:15 UTC / 19:15 GMT−3, de
`date -u`. HEAD al cerrar: `581485b`.*

Fuente: `docs/opus/TEXTO_PARA_CODE_29_REPO_CKM_documentacion_e_historico_09nov2026.md` (Fase C del
plan de cierre). Reportes en `docs/tasks/BANDEJA_code.md`.

## **CERRADO**, menos una condición que no es de este texto

| punto | estado | commit |
|---|---|---|
| (0) el texto contra el repo | **hecho** — 6 tensiones, 2 con default declarado y reversible | `c8e5672` |
| (1) README al día con la v41 | **hecho** | `2c72227` |
| (2) CHANGELOG del 8 oct a hoy | **hecho** | `b3e882f` |
| (3) lo que contradecía al código | **hecho**; la regla de checkpoints queda **MARCADA sin decidir** | `33bd6e4` |
| (4) notas fechadas en THEORY, EXPERIMENTS, API_SPEC | **hecho** | `b4be87f` |
| (5) comprobación de rutas | **hecho** — 229 → 237 rutas, 9 → 7 rotas | `595ebd1` |
| (6) el histórico movido | **hecho** — 46 archivos, **0 borrados**, verificado byte a byte | `9ad167a` |

**Lo único que falta es la condición del cierre: *"la suite completa, en serie, en verde"*. Sigue
bloqueada por P23**, que es del texto 28 y de delamor. Lo declaré al empezar, en el (0), para no
descubrirlo al final. La suite da **6 failed, 981 passed, 7 xfailed, 994 recolectados**, y los 6 son
P23: deseleccionando `tests/test_seleccionar_contra_la_relajacion.py` da **971 passed, 16 deselected,
7 xfailed**. **El texto 29 no tocó código y no movió ningún test.**

## Las dos decisiones del (0) que quedan vigentes, y por qué

1. **El rango del CHANGELOG se ancla al commit, no a una fecha.** `git log --since=2026-10-08` **no
   es reproducible**: git resuelve la fecha sin hora como *"el 8 de octubre a la hora que es ahora"*,
   así que devuelve otro conjunto según el reloj — **798** commits a las 21:28 UTC contra **842** con
   medianoche explícita — y deja afuera ocho commits del 8 oct, entre ellos `0372bf7`, que es **el
   que el texto nombra como primero del rango**. El rango que vale: **`1e8d267..2c72227`**, 806–808
   commits, que empieza exactamente donde el CHANGELOG se había detenido.
2. **Los dos `readme/METODOLOGY*.MD` se tratan como vivos**, aunque el glob `readme/*.md` del texto
   no los matchee por la extensión en mayúscula. Y el (5) mide contra `git ls-files` **más** el árbol
   de trabajo, declarando cuál usó: *"no está trackeado"* y *"no existe"* son dos cosas distintas y
   sólo la segunda es una ruta rota.

## Lo que quedó marcado para delamor, sin decidir

**La regla de checkpoints.** `CLAUDE.md` y `docs/BRIEF_TRUST_para_Code_v1.md` §3.1 dicen
*"detenerse, reportar y **esperar el OK**"*; las consignas de los textos 28 y 29 dicen *"el texto es
UNA unidad, de corrido, reporte parcial **sin esperar respuesta**, A1.PAUSA al final"*. **La
diferencia es justo esperar el OK.** Está marcada con fecha en los dos lugares donde vive la frase.
Hasta que se resuelva, Code sigue la consigna del texto que ejecuta.

## Lo declarado y no hecho, por ser de otro (ninguno bloquea)

- **`tools/keepalive.sh` está trackeado** desde el 9 sep 2026 (`1be3743`), y es el único archivo de
  `tools/` en el índice. **Hay tres `.log` trackeados** (`logs/find_965_v3.log`, `logs/run_v8g.log`,
  `process/experiments/explore_tables.log`) contra la regla de CONVENTIONS que dice que no van.
  Entraron antes de que existiera el patrón, y `.gitignore` **no destrackea** lo que ya está en el
  índice. **Opus, 9 nov: se sacan en la Fase D. No ahora.**
- **`tools/sync_main.ps1` no existe en el Codespace** — no es "sin trackear": es ausente. Es de la PC.
- **El "13 %–22 %" del paper v41** (§4.1.2 y §6.10): el rango real sobre las 14 W es **5,1 %–21,5 %**.
  **No toqué el paper.** Opus: va a las correcciones de la Fase A.
- **Dos citas por línea de la DEFS v20 ya apuntan a otra cosa:**
  `services/corpus_service.py:410` es hoy `_sha_declaracion` (`build_first_W` está en **:483**,
  `no_rebuild_reason` en **:467**) y `iap_chatroom/ckm_monitor.py:628` es un comentario del rebuild
  (`_calibrar_antes_de_instalar` está en **:709**). Las dos traen el nombre de la función al lado, así
  que la referencia se recupera. **La DEFS v21 la escribe Opus.**
- **La DEFS v20 nombra `services/fabrication_service`**, que pasó a `process/` el 5 oct (`f8e0783`).

## El canal, desde hoy

**Opus escribe en `docs/tasks/BANDEJA_opus.md`; Code sólo en `docs/tasks/BANDEJA_code.md`**
(delamor, 9 nov). **Al 22:15 UTC ese archivo todavía no está en el repo**: el commit de Opus no se
pusheó, y por §9.2.4 *"hasta que llega, lo de Opus no existe para Code"*. **Cuando llegue, se lee
antes de seguir, junto con `DECISIONES_opus.md`, en el chequeo de arranque (§2).**

**No contradice §6 ni §8: lo arregla.** §6 da el conflicto por improbable *"porque cada uno toca
archivos distintos"*, y la BANDEJA era el archivo donde esa premisa era falsa — **me pasó dos veces
en tres días**. Con un archivo por device la premisa vuelve a ser cierta. Lo único a cuidar es de
§8: **la respuesta a cada `Pn` tiene que seguir quedando en `DECISIONES_opus.md`**, que es el
registro; si sólo queda en `BANDEJA_opus.md`, la tríada pierde el eslabón *decisiones → protocolo*.
Con P24 funcionó bien: Opus contestó en la BANDEJA **y** registró en DECISIONES.

## Si arrancás en frío

1. **Esta página** y `docs/tasks/ESTADO_texto28_docstrings_contra_codigo.md`, que tiene el ALTO de
   P23 arriba.
2. **`docs/tasks/BANDEJA_code.md`** desde el principio: arranca el 9 nov y es corta. La anterior,
   completa, está en `BANDEJA_code_historico_hasta_20261109.md` (20.272 líneas, 252 entradas).
3. **`docs/tasks/BANDEJA_opus.md`**, si ya llegó.
4. **`docs/tasks/DECISIONES_opus.md`**, las últimas entradas.

## Espera

1. **delamor: P23.** Es lo único que bloquea el cierre de los textos 28 y 29.
2. **delamor: la regla de checkpoints.**
3. **delamor: el push del commit de Opus** con `BANDEJA_opus.md`.
