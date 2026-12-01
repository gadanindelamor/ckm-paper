# Texto para Code — 27 — repo ckm — el segmento en el estado, la duración de cada evaluación y los contadores de extracción — 6 nov 2026 (Opus 5.5)

*Lo dejó abierto el vivo del intento 6 (BANDEJA, 6 nov: "Opus → BANDEJA · texto 26 leído"). Es la Fase B.1 del plan de cierre (`docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md`). Nada de esto regula, y no hay vivo. Verificado por Opus contra el repo de la PC en `c823910`, a las 16:36 UTC (13:36 GMT−3) del 6 nov.*

```
Code: texto 27. Tres cambios chicos del instrumento y del caso, sin vivo. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase y el push los hacés vos.
- Primero (0): evaluá el texto contra el repo y reportá en la BANDEJA las
  tensiones que encuentres. Si alguna cambia lo que se pide, A1.PAUSA ahí.
  Si no, seguí: (1), (2) y (3) son una sola unidad, de corrido, con
  A1.PAUSA al final.
- Los reportes van a la BANDEJA (docs/tasks/BANDEJA_code.md).
- Las horas, por favor, salen de `date -u` en el momento, y se escriben en
  UTC y en GMT−3 (la hora de delamor). Ver (4).
- Los nombres nuevos van en inglés. Todo default se declara: ningún
  parámetro se llena en silencio con el default de un argumento.
- Después de tocar un .py: revisá su docstring, y grep de los nombres
  tocados (función, clase, constante, ruta, clave) en docstrings y
  comentarios del resto del repo. Las divergencias se declaran y se corrigen.
- Commits nombrando los archivos uno por uno (sin git add -A). Sin la línea
  Claude-Session en ningún commit.
- No se corre ningún vivo de IAP.

(0) Evaluación contra el repo. Lo que Opus vio, para que lo verifiques, no
para que lo tomes:
- ARCHIVOS_DE_ESTADO está en iap_chatroom/tests/test_caso_serie2_caso0.py
  (~452). calibrate_segment.json no está en la tupla. Lo escribe
  iap_chatroom/ckm_monitor.py (~281, _guardar_calibrate_segment ~912), y
  Monitor lo lee como contexto (_leer_calibrate_segment ~890).
- La duración de cada calibración ya se mide (ckm_monitor.py ~773–791, con
  time.monotonic). La de cada evaluación de Monitor
  (services/monitor_service.py, evaluate ~308; _persist ~1356) y la de COCO
  no se miden ni se persisten. experiments/registro_intento6.py lo declara
  como no medido (~65, ~719).
- _compute_calculos y _compute_reusos son atributos de CorpusService
  (services/corpus_service.py ~165, ~595, ~648). Viven sólo en el proceso.
  Los cubre tests/test_no_repetir_la_extraccion.py.

(1) calibrate_segment.json entra a ARCHIVOS_DE_ESTADO.
- Agregalo a la tupla. Con eso, el --reset del próximo vivo lo preserva en
  process/ junto con el resto, y no queda en el state_dir como contexto de
  la corrida siguiente.
- Un test, por favor: en un state_dir temporal con un calibrate_segment.json,
  preservar_estado() lo mueve a process/ (o al destino del test) y no queda
  en el state_dir. Sin red y sin vivo.
- Si hay otros archivos que el canal escribe en el state_dir y que la tupla
  no lista, listalos en el reporte. No los agregues: decide Opus.

(2) La duración de cada evaluación de Monitor y de COCO.
- Medila con time.monotonic, como la de calibrate, alrededor de la
  evaluación entera, y persistila en la línea de trayectoria de esa
  evaluación.
- El nombre, por favor, no es duration_s: en device_log ese nombre ya es el
  presupuesto declarado, y el 6 nov eso confundió el registro (tu divergencia
  2 del texto 26). Proponé uno que no choque, por ejemplo
  evaluation_seconds, y declaralo en el docstring: qué mide, desde dónde
  hasta dónde, y con qué reloj.
- Dónde se evalúa COCO en el canal, y dónde va su línea, lo encontrás vos.
  Si COCO no tiene línea de trayectoria propia, A1.PAUSA para ese punto, con
  lo que viste.
- Un test: la línea persistida trae la clave, con un valor >= 0.

(3) Los contadores de extracción del rebuild.
- _compute_calculos y _compute_reusos se persisten. El criterio: que quien
  lea el state_dir después de un vivo los encuentre sin el proceso. Dónde
  van (la línea del rebuild en rebuild_decisions.jsonl, el panel, o el
  estado del corpus) lo elegís vos, y lo declarás con el porqué. Opus
  sugiere la línea de cada decisión de rebuild, con los dos valores
  acumulados en ese momento.
- Los nombres en el archivo, en inglés (por ejemplo extraction_computed y
  extraction_reused). Los atributos de Python se quedan como están.
- Un test: después de dos rebuilds con la misma W, lo persistido da los
  mismos números que los atributos.

(4) Una nota sobre las horas. En tu ARRANQUE del 6 nov dice "medido entre
07:40 y 07:58 UTC", pero el commit de ese chequeo (6bb0a08) es de las
04:31:50 UTC según su epoch, y el reloj del canal del vivo arranca a las
04:33:19 UTC. Si podés ver de dónde salió el 07:5x, decilo en el reporte. Si
no, alcanza con declararlo. No reescribas la entrada: se corrige en el
reporte nuevo.

Al final:
- La suite completa, en serie (python -m pytest tests), en verde. Decí
  cuántos tests se recolectan, contra los 979 del 6 nov.
- El REPORTE en la BANDEJA: lo hecho por punto, con commits; lo que elegiste
  en (2) y (3), y por qué; las divergencias tuyas; lo que no hiciste, y por
  qué.
- A1.PAUSA.

Preflight doble del caso (8 llamadas en lugar de 4): queda anotado. No se
toca en este texto.
```
