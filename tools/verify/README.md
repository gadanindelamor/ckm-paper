# `tools/verify/` — las comparaciones que muestran y se detienen

*Creado el 13 nov 2026, punto (1) del texto 34. Aditivo: guardar un script no necesita OK.*

**Qué es.** Los scripts de verificación que hasta hoy vivían como `python3 -c` dentro de una sesión
y se perdían al cortar. Cada uno compara una cosa, **muestra la divergencia y se detiene**: ninguno
corrige nada, ninguno escribe en el repo. Es la invariante I5 de la regla TRUST — *el paso 3 no se
automatiza; su equivalente mecánico es detenerse*.

**La forma de cada uno** (está en su docstring, no acá):
qué compara · qué **no** compara (M.M.) · de qué texto salió · su control plantado · si es
reutilizable o de una sola vez · cómo se usa. Salen con **1** si encontraron algo y con **0** si no,
para que se puedan encadenar.

| script | compara |
|---|---|
| `verificar_rutas_en_md.py` | las rutas que un `.md` cita, contra `git ls-files` y el filesystem |
| `verificar_citas_por_linea.py` | cada `archivo.py:N` con su nombre al lado, contra el archivo de hoy |
| `comparar_arbol_sha256.py` | dos árboles, ruta por ruta, por sha256 |
| `detectar_escritura_al_importar.py` | qué `.py` escribe, borra o corre algo con un `import` (P23) |
| `verificar_version_citada.py` | la versión citada de un documento, contra la más alta de su familia (comparación 8; paso 2 de `TASK_mecanismo_v1`, 14 nov 2026) |
| `verificar_tests_sin_trackear.py` | qué test **lee** un archivo que no está trackeado (comparación 9; paso 3 de `TASK_mecanismo_v1`, 14 nov 2026) |
| `verificar_docstring_comportamiento.py` | lo que un docstring **afirma del comportamiento**, contra el AST de su función (comparación 5; paso 8 de `TASK_mecanismo_v1`, 14 nov 2026). Cuatro clases medibles; el resto del docstring no se mide |
| `verificar_gate_vivos.py` | los `.py` que **escriben** Y **a ruta fija** (comparación 10; paso 9 de `TASK_mecanismo_v1`, 14 nov 2026). Es la medición que usa el gate, `iap_chatroom/gate_vivos.py` |
| `verificar_afirmaciones.py` | lo que el paper declara verificable, contra la salida de su comando, hoy (comparación 7; paso 7 de `TASK_mecanismo_v1`, 14 nov 2026). **Lee `fuente/afirmaciones.toml`, que escribe Opus**: sin esa fuente no inventa ninguna fila |

**Quién los corre, desde el 14 nov 2026.** `tools/mecanismo/correr.py` (paso 1 de
`TASK_mecanismo_v1`) los corre por *momento* —antes de un push, antes de un vivo, antes de un tag— y
deja el reporte fechado en `docs/indice/REPORTE_mecanismo_<ts>.md`. Cada uno sigue corriéndose solo,
igual que antes.

**Lo que estos scripts no son.** No son la suite: a pytest no se le pasa nada que no sea `tests/`
(`CLAUDE.md`). No son el mecanismo del texto 34 tampoco: son los assets con los que ese mecanismo
se va a armar, y el diseño va aparte.

**El relevamiento de donde salen:** `docs/indice/ASSETS_code_v1.md`.
