# ESTADO al cortar — 7 nov 2026 (Opus 5.5, Cowork)

*Mirado a las 05:42 UTC / 02:42 GMT−3 en la PC de delamor, después de su pull. HEAD = origin/main = `7110183` antes de este commit. La traza está en `decisiones_en_el_acto.md`, 6 nov (tarde) y 7 nov. Reemplaza al ESTADO del 6 nov, tarde.*

## Lo que vale ahora
- **El paper es la v41,** confirmada por delamor. La Fase A del plan de cierre sólo corrige errores.
- **El texto 27 está cerrado** (suite 987 passed, 994 recolectados), con commits `0d1583f`, `5284701` y `44e6da7`:
  - el segmento de calibrate entra a `ARCHIVOS_DE_ESTADO`;
  - se persisten `evaluation_seconds` y `coco_seconds` (tres tramos, sin sumar);
  - se persisten `extraction_computed` y `extraction_reused` en cada línea del rebuild.

  El próximo vivo es el primero que va a escribir las claves nuevas.
- **P22 está relevada y cerrada** en `DECISIONES_opus.md`.
- **El "07:5x" del 6 nov no fue medido** (lo dijo Code). Las horas salen de `date -u` y van en UTC y en GMT−3; Code ahora las interpola al escribir.

## En curso
- **El texto 28** (docstrings contra código, Fase B.2). Va en 2 de 14 módulos de (A):
  - `monitor_service`: 15 revisados, 5 corregidos, 13 no revisados;
  - `coco`: 9 revisados, 2 corregidos, 25 no revisados.

  Hasta ahora no hay ningún CÓDIGO. La tabla está en `docs/REVISION_docstrings_texto28.md`.
- **Cómo se retoma:** `ckm_landscape_config` y el resto de (A); después la segunda pasada de (A), sobre los no revisados que calculan algo que el paper cita; después (B), (C) y (D).

## Lo que sigue
- **El texto 29** (documentación, Fase C). Está preparado pero no escrito. Lo chequeado el 7 nov a las 05:27 UTC:
  - README y `CLAUDE.md` son del 26 oct, el CHANGELOG del 8 oct y el BRIEF del 12 oct;
  - el CHANGELOG va desde el 8 oct por `git log`, no por los textos 13 a 28 (hay textos 03–28 y textos sin número antes);
  - el histórico: 23 versiones del paper y 24 ESTADOs en `docs/opus/`, la BANDEJA con unas 19.300 líneas, y también `decisiones_en_el_acto`. `docs/paper/` queda como está.

  Pregunta abierta a delamor: ¿se escribe antes de que cierre el 28, o después?
- **La DEFS v21 la escribe Opus, no Code** (como todas desde la v16). Sale de la grilla del §10 de la revisión del 30 oct, más lo decidido desde el 28 oct. Las tres preguntas del §7 de esa revisión van marcadas como abiertas.
- **El review frío de la v41** sigue pendiente.

## Lo que surgió y no entra al cierre
- **`docs/opus/CHARLA_ancla_coalineamiento_ordenes_06nov2026.md`.**
- **`docs/opus/TEJIDO_perspectivas_06nov2026.md`.** Su base es la carpeta `antropic/eje_perspectivas_06nov2026/`, con 16 archivos e índice. delamor: *"sobre el cual vamos a trabajar"*.

## Raro
- **El conflicto de rebase en la BANDEJA (7 nov).** Se resolvió de los dos lados sin pérdida. La regla nueva: Opus escribe en la BANDEJA sólo después de que delamor pulleó lo último de Code.
- **El permiso de borrado se pidió dos veces** en esta sesión (el 6 nov por los locks, el 7 por el rebase), y se usó sólo para eso. Los `stale-*` de `.git` y `_to_delete/` no se tocaron: son de la Fase E.
- **El ritmo del texto 28:** en dos módulos quedaron sin revisar 38 de 62 docstrings, por tamaño. La segunda pasada puede ser más grande que la primera.
