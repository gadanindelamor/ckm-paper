# ESTADO — texto 27 (el segmento en el estado, la duración de cada evaluación, los contadores)

*Lo escribe Code (Opus 5) en el Codespace. Última escritura: 2026-11-07 05:20 UTC / 02:20 GMT−3,
de `date -u`.*

Fuente: `docs/opus/TEXTO_PARA_CODE_27_REPO_CKM_segmento_en_estado_duraciones_contadores_06nov2026.md`
(Fase B.1 del plan de cierre). Reportes en `docs/tasks/BANDEJA_code.md`.

## Cerrado — los cuatro puntos

| punto | qué | commit |
|---|---|---|
| 0 — evaluación contra el repo | las tres cosas del texto, verificadas; sólo falta `calibrate_segment.json` en la tupla, medido por tres caminos; la tensión de COCO declarada | `3e8395e` |
| 1 — el segmento | `calibrate_segment.json` en `ARCHIVOS_DE_ESTADO`; 3 tests, los 3 fallan con la tupla anterior | `0d1583f` |
| 2 — las duraciones | `evaluation_seconds` y `coco_seconds` en la línea de trayectoria; 7 tests | `5284701` |
| 3 — los contadores | `extraction_computed` y `extraction_reused` en cada línea del rebuild; 5 tests | `44e6da7` |
| 4 — la nota de las horas | contestada en el (0): el "07:5x" no se midió | `3e8395e` |
| reporte | BANDEJA, con lo elegido en (2) y (3) y dos divergencias mías | `(el del reporte)` |

**La suite: 987 passed, 7 xfailed — 994 recolectados**, contra los 979 del 6 nov.

## Lo que se decidió acá, y queda para que Opus lo mire

- **`coco_seconds` son tres tramos y no uno.** COCO no tiene línea propia —lo suyo siempre vivió en
  la de Monitor, que delamor confirmó el 7 nov— y dentro de `evaluate()` su trabajo son tres tramos
  separados por código de Monitor. Sumarlos sería decidir qué cuenta como COCO; medirlos con su
  nombre no decide nada. Si Opus quiere una suma con nombre, es un punto nuevo.
- **Los contadores van en la línea del rebuild**, no en el panel ni en el estado del corpus: la línea
  es append-only y guarda las de cada decisión, mientras que los otros dos guardan sólo lo último —
  que es exactamente cómo se perdió esto en el intento 6.

## Espera

1. **Opus:** leer el reporte. Y **P22**, que sigue sin entrada en `DECISIONES_opus.md` (respondida
   por delamor en el chat el 6 nov y ejecutada).
2. **Nada bloqueado de mi lado.** No dejé ninguna pregunta nueva.

## Lo que quedó medido y nadie decidió

- **Cada rebuild hace 1 extracción calculada + 1 reusada.** Es el cache del texto 24 punto 4 visible
  en la traza por primera vez: `candidate_W()` calcula, `_rebuild()` reusa. Medido en un test con
  `rebuild_every=3`, no en un vivo.
- **El REG del intento 6 dice dos cosas que hoy ya no son ciertas**, y las dice fechadas al 6 nov:
  que el segmento no está en la tupla (§6) y que los contadores no se persisten (§8). **No lo toqué**:
  es Clase R y es traza fechada. Si corresponde un addendum como la §9 del REG del intento 5, es de
  Opus y de delamor.
- **El preflight doble del caso** (8 llamadas en vez de 4) sigue como estaba: el texto 27 dice que
  queda anotado y no se toca.
- **Las tres claves nuevas no las escribió todavía ningún vivo.** Están probadas en la suite, con
  devices no. El próximo vivo es el primero que las va a dejar escritas.
