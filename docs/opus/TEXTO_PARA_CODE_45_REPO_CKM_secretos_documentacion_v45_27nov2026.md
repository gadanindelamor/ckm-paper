# Texto para Code — 45 — repo ckm — secretos en la historia, y la documentación a la v45 — 27 nov 2026 (Opus 5.5)

*De dónde viene: el plan de cierre (`docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md`), fase C al día y punto D.1. delamor, 27 nov: "antes del release, tener todo preparado"; "sí, Code está esperando". Verificado contra el repo por Opus: README y CHANGELOG son del 9 nov (texto 29, rango del CHANGELOG `1e8d267..2c72227`); desde `2c72227` hay 267 commits; `tests/test_version_citada.py:126` fija `DEFS_CKM_estado_actual_v21.md`; no hay tags ni `CITATION.cff` ni `.zenodo.json` (eso va en otra TASK, no acá).*

```
Code: texto 45. Dos unidades, en este orden. Por favor.

- En el Codespace, git pull --rebase --autostash origin main (pull y
  push los hacés vos). Paso (0): evaluá todo contra el repo y declará
  las tensiones; si ninguna tiene impacto, seguí.

UNIDAD 1 — SONDEO: secretos en toda la historia (plan de cierre, D.1).
- Instalá en el Codespace gitleaks o trufflehog (el que se instale
  más simple; declaralo con su versión) y escaneá TODA la historia de
  ckm, no sólo HEAD.
- Reportá cada hallazgo con commit, archivo, línea y tipo de clave,
  SIN copiar el valor del secreto en ningún lado (ni BANDEJA, ni
  commit, ni log).
- Ramas: primero "no sé" (si un hallazgo no se puede clasificar, va
  así, con lo medido). Falso positivo claro (ejemplo, hash de un
  archivo, test): se lista como tal, con la razón. Clave real o
  dudosa: A1.PAUSA, y no toques nada. Rotar la clave es de delamor y
  reescribir la historia es E2, también de delamor. Este repo queda
  privado (camino A, 11 nov); lo que importa es que nada de eso pase
  al repo público nuevo.
- El escaneo no se commitea si su salida contiene valores; si la
  herramienta los escribe, guardá sólo el resumen sin valores.

UNIDAD 2 — EJECUCIÓN: la documentación a la v45 (y un test).
- README.md: al día con el paper v45 (docs/opus/
  PAPER_Landscape_Driven_Device_v45_print_opus.md), sin afirmar nada
  que el paper no afirme. Entra lo que existe desde el 9 nov: los
  vivos serie2_caso1 a caso3, el default por W y below_collapse_floor
  (paper §4.2.1), la GUI de seguimiento (tracking/), el comando
  tools/measure/measure_coco_firing_rule.py, la suite del 27 nov.
  El nombre del engine en el paper es CKMLandscapeEngine; el archivo
  sigue siendo services/landscape_engine.py.
- CHANGELOG.md: de 2c72227 a HEAD, como lo hiciste en el texto 29
  (anclado a commits, agrupado por TASK y por texto).
- Que ningún .md vivo nombre una ruta que no existe (el verificador
  de rutas que ya tenés), y declará lo que quede.
- tests/test_version_citada.py:126: fija DEFS_..._v21 como "la más
  alta" y va a vencer con una v22 (tu "fuera del árbol" del texto
  44). Mismo arreglo que la línea 96: que la calcule con
  vc.indice_de_familias(). No toques el medidor.
- Suite completa en serie al final, con fecha y entorno.
- Ramas: "no sé" primero; lo que caiga fuera del árbol va aparte; si
  algo del README choca con el paper, gana el paper y lo reportás.

- Reporte de las dos unidades juntas en docs/tasks/BANDEJA_code.md, con
  A1.PAUSA al final. Commits nombrando archivos, sin la línea
  Claude-Session. Nombres nuevos en inglés.
```
