# Texto para Code — 31 — repo ckm — P23: volver a ejecutar el corpus armstrong de 40 — 11 nov 2026 (Opus 5.5)

*Decisión de delamor sobre P23 (11 nov): "revisás la carpeta antropic/ARCHIVOS PERDIDOS; si allí no están los archivos, entonces hay que volver a ejecutar". Opus revisó la carpeta en la PC a las 07:19 UTC / 04:19 GMT−3: todos los estados armstrong que hay ahí tienen 20 textos y el esquema de 4 claves (son de agosto, como los de `process/iap/`). El de 40 no está en ningún lado. Verificado contra el repo de la PC en `691c543`.*

```
Code: texto 31. P23 se resuelve volviendo a ejecutar, con el mecanismo
oneshot, lo que generó el corpus armstrong de 40 textos. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase (con --autostash, por el log de
  keepalive) y el push los hacés vos.
- Leé docs/tasks/BANDEJA_opus.md antes de arrancar.
- Primero (0): evaluá el texto contra el repo y reportá las tensiones. Si
  alguna cambia lo que se pide, A1.PAUSA ahí.
- (1) a (4) son una unidad, con reporte parcial al cerrar cada uno y
  A1.PAUSA al final. Si en (3) algo no coincide, A1.PAUSA ahí.
- Nada se borra ni se pisa. Los cuatro archivos de 100 textos de
  process/experiments/ (trackeados, declarados como pisados el 9 nov)
  quedan como están: son traza.
- Los drivers armstrong de iap_chatroom/tests/ no se modifican (son traza)
  y NO se le pasan a pytest.
- Las horas, de date -u, en UTC y GMT−3. Commits nombrando archivos. Sin
  la línea Claude-Session.

Lo que Opus vio, para que lo verifiques, no para que lo tomes:
- iap_chatroom/tests/test_armstrong_replica_seed123.py y
  test_armstrong_via_corpus_v3.py son deterministas: los textos salen de
  dos listas fijas, WARMUP_TEXTS y TEXTS, de test_armstrong_stop_coco.py,
  sin LLM ni azar en los textos. Abren un CorpusService sobre un CORPUS_PATH
  fijo en process/experiments/, ingieren WARMUP_TEXTS y evalúan TEXTS, y el
  corpus acumula sobre lo que ya había.
- Si eso es así: el de 20 (agosto) es una corrida, el de 40 son dos, y el
  de 100 es el de 40 con más corridas encima (las del pytest del 9 nov).

(1) MEDIR SIN CORRER.
- Cuántos textos agrega cada corrida de cada uno de los dos drivers, y en
  qué orden (leyendo el código; si hace falta, contando las listas).
- Si los primeros 40 textos de cada uno de los dos _state.json de 100 son
  exactamente la secuencia de dos corridas (comparación textual y sha256 de
  la lista). Y si los dos archivos tienen los mismos texts entre sí (lo
  afirma test_los_dos_corpus_registrados_son_EL_MISMO).
- Si los 20 textos de process/iap/armstrong_*_state.json (agosto) son el
  prefijo de esos 40.
- Qué otros campos del _state.json, además de texts, leen los tests que
  usan estos archivos (los nueve que listaste el 11 nov: entre ellos
  test_seleccionar_contra_la_relajacion, test_node_extractor_cp0,
  test_node_extractor_como_instancia, test_analizador_S0).

(2) VOLVER A EJECUTAR, con el oneshot.
- Un driver nuevo en experiments/ (nombre en inglés, docstring con de
  dónde sale, P23 y este texto) que hace exactamente los pasos de los dos
  drivers armstrong, importando WARMUP_TEXTS y TEXTS de
  test_armstrong_stop_coco.py sin modificarlo, pero escribiendo dentro de
  un run_dir nuevo (create_run_dir, run_path) y no en process/experiments/.
  Dos corridas desde vacío, como las que dieron el de 40. Al terminar,
  copy_run_to_process().
- Todos los parámetros declarados (min_texts, n_runs, seed, los de COCO),
  los mismos que los drivers originales.
- El estado regenerado y su salida se trackean.

(3) COMPARAR, y es el control.
- texts del regenerado contra los primeros 40 del de 100: tienen que ser
  idénticos (sha256). Si no lo son, A1.PAUSA, con dónde difieren.
- Los otros campos (W, nodos, historia) salen con el código de hoy, no con
  el de octubre. Lo esperado es que difieran del original perdido; eso se
  declara, no se corrige.

(4) LOS TESTS.
- Los tests que leían los estados de 40 pasan a leer el regenerado, desde
  su ruta nueva, declarado en su docstring y fechado: "desde el 11 nov
  2026, el corpus de 40 se regeneró (texto 31): el original se perdió el 9
  nov (P23); el de 100 queda en process/experiments/ como traza".
- No se cambia ninguna aserción para que pase. Si los números que fijaron
  en octubre (38 rebuilds, 29 de 38 en el caso c, la meseta en 1 de 38)
  no salen iguales, A1.PAUSA, con los números nuevos al lado. Eso es
  información sobre el código entre el 13 oct y hoy, y se decide.
- Después, si todo coincide: el test de sha256 de P30 se puede escribir
  sobre el regenerado.

Al final:
- La suite completa, en serie (python -m pytest tests), con cuántos tests
  se recolectan (1017 el 11 nov). Si P23 quedó resuelta, la suite está en
  verde. Si algo falla, nombralo, sin pasar la salida por tail.
- El REPORTE en la BANDEJA: lo medido en (1), la comparación de (3), los
  números de (4), los commits, y lo que no hiciste, y por qué.
- A1.PAUSA. Si todo coincide, P23 se cierra en DECISIONES_opus.md (lo hace
  Opus).
```
