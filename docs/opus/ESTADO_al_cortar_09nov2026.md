# ESTADO al cortar — 9 nov 2026 (Opus 5.5, Cowork)

*Mirado a las 22:16 UTC / 19:16 GMT−3 en la PC de delamor. Antes de este commit, `origin/main` = `581485b` y local = `e3e75e4` (1 commit adelante, sin pushear). La traza está en `decisiones_en_el_acto.md`, que se partió hoy (lo anterior está en `decisiones_en_el_acto_historico_hasta_20261109.md`). Reemplaza al ESTADO del 7 nov, que está en `docs/opus/_historico/`.*

## Lo que vale ahora
- **El paper es la v41,** confirmada. Hay un error de número para la Fase A: el "13–22 %" de §4.1.2 y §6.10. Sobre las 14 W, el rango es 5,1 % a 21,5 %.
- **El texto 28 (docstrings contra código) terminó el barrido:** 229 revisados, 60 divergencias y un CÓDIGO (`calibrate_W_mixta.py`, que es traza: se declara y no se arregla). La tabla está en `docs/REVISION_docstrings_texto28.md`.
- **El texto 29 (documentación e histórico) tiene sus seis puntos hechos:**
  - README, CHANGELOG, CLAUDE.md, el BRIEF y CONVENTIONS, al día;
  - notas fechadas en THEORY, EXPERIMENTS y API_SPEC;
  - las rutas rotas, de 9 a 7, declaradas;
  - `docs/opus/_historico/`, con 21 versiones del paper y 24 ESTADOs;
  - la BANDEJA, partida.
- **P24 está hecha y cerrada.**
- **Un archivo por escritor:** Opus escribe a Code en `docs/tasks/BANDEJA_opus.md`, y Code escribe en `docs/tasks/BANDEJA_code.md`. Hay que avisarle a Code (texto en el chat del 9 nov).

## Abierto
- **P23, que bloquea el cierre de los textos 28 y 29** (la suite en verde). Los cuatro estados de `process/experiments/armstrong_*` los pisó pytest el 9 nov a las 20:55 UTC, y los dos `_state.json` pasaron de 40 a 100 textos.
  - delamor busca backups.
  - Una copia sirve si cumple cuatro cosas: 40 textos, los mismos `texts` en los dos archivos, el esquema de 8 claves, y que pasen los 6 tests de `tests/test_seleccionar_contra_la_relajacion.py`.
  - Si no aparece, la recomendación de Opus es re-anclar al estado de 100, declarado, y trackear los archivos.
- **La regla de checkpoints** (delamor): CLAUDE.md y el BRIEF dicen "esperar el OK", y las consignas dicen "de corrido, A1.PAUSA al final".
- **Los intermitentes,** antes de la corrida de la suite para el release: el registro está en la tabla del texto 28, con 4 entradas (la #4 sin nombre). 47 de los 51 tests de `test_oda_continuo.py` tienen ventanas de 120 ms o menos. delamor: *"ventanas de tiempo vs carga"*.

## Lo que sigue
- **Fase A:** el review frío de la v41 y la v41 final, con el "13–22 %" corregido.
- **La DEFS v21,** que escribe Opus. Las citas por línea de la v20 están vencidas (`corpus_service.py:410`, `ckm_monitor.py:628`), y `services/fabrication_service` está hoy en `process/`.
- **Fase D:**
  - los secretos en la historia;
  - qué es público (delamor). Ya está decidido que `tools/keepalive.sh` no va, y salen del índice los tres `.log`;
  - la suite, el tag y el release.

## Lo que surgió y no entra al cierre
- **La charla y el tejido del eje perspectivas** (6 nov), con su carpeta `antropic/eje_perspectivas_06nov2026/`.

## Raro
- **Los conflictos de la BANDEJA** (7 y 9 nov): cortados con un archivo por escritor.
- **El permiso de borrado no dura entre turnos.** Los locks de los commits de Opus se renombran a `stale-*`. Los `stale-*` y `_to_delete/` son de la Fase E.
