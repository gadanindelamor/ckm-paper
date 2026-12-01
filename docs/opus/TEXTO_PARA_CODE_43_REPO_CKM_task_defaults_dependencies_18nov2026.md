# Texto para Code — 43 — repo ckm — TASK de dependencias, unidades 1 y 1b (sondeo) — 18 nov 2026 (Opus 5.5)

*De dónde viene: delamor, 18 nov, 20:30 UTC / 17:30 GMT−3: "vamos con esa task". La TASK es `docs/tasks/TASK_defaults_dependencies_v1.md`, con su alcance acotado a las 05:23 UTC y la unidad 1b agregada a las 20:20 UTC (`a4f0fe5`). Verificada contra el repo por Opus: existen `services/monitor_service.py:1627` (`BASIN_DISTANCE_CADA = 5`) y `:1749`, `services/corpus_service.py:329` (`should_rebuild`) y `:595` (`rebuild_por_decision`), y `services/coco.py:422` (`fijar_baseline`).*

```
Code: texto 43. La TASK de dependencias, unidades 1 y 1b. Por favor.

- En el Codespace, git pull --rebase --autostash origin main (pull y
  push los hacés vos). Leé docs/tasks/TASK_defaults_dependencies_v1.md
  entera, incluido el recuadro "Corregido el 18 nov" (el alcance) y la
  unidad 1b.
- Paso (0): evaluá la TASK contra el repo y declará las tensiones. Si
  ninguna tiene impacto, seguí con tu lectura declarada sin esperar.
- Es una unidad de SONDEO: sólo leer y medir. No se cambia ningún valor,
  ni código, ni tests. Las unidades 1 y 1b vuelven juntas, en un solo
  docs/tasks/REPORT_defaults_dependencies_v1.md, con la 1b en una sección
  aparte.
- Las ramas están en la TASK. La primera es "no sé": si una fila no se
  decide leyendo o midiendo, va "no sé" con lo leído al lado, y seguís.
  El árbol no está completo: lo que no cae en ninguna rama va aparte,
  como "fuera del árbol". Si tiene impacto, A1.PAUSA; si no, lo anotás
  y seguís. Que algo caiga afuera es información, no una falla.
- Lo de n_runs que la TASK pide medir (qué parte del espacio cubre el
  muestreo y cuánto varía N_eff con la misma semilla y con semillas
  distintas cuando cambia N) se corre en el Codespace. Si cuesta más de
  unos minutos, declaralo y medí un subconjunto chico, nombrándolo.
- Advertencia, medida el 18 nov: D_max = 1 − ln F(N) / ln N_eff₀ NO es
  una cota de D_ckm. En serie2_caso2 y caso3, D_ckm fue positivo con
  D_max negativo (los dos REG). Es el D_ckm del extremo colapsado del
  camino de calibrate. No lo uses como techo en ninguna fila. Que el
  comentario de coco.py y la causa de below_collapse_floor digan lo
  contrario va al reporte como divergencia; no lo corrijas.
- Al cerrar: los conteos que pide la TASK (fijos, dependientes, "no sé",
  sin fuente; y en la 1b, cuántas reglas no alineadas), A1.PAUSA y el
  reporte también en docs/tasks/BANDEJA_code.md.
- Commits nombrando archivos, sin la línea Claude-Session. Nombres
  nuevos en inglés.
```
