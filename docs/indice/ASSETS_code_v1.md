# Los assets de Code (Codespace) — v1

*13 nov 2026, 03:49 UTC / 00:49 GMT−3, en `17fa6c9`. Lo releva Code sobre sí mismo: es el punto (1) del
texto 34 (y del texto 30 v2) del lado del Codespace. Del lado de Cowork está `docs/opus/ASSETS_opus_v1.md`.*

**Declaración (M.M.).** Esto sale de tres lugares, y de ningún otro: lo que el repo tiene hoy
(medido con `git ls-files` y `git log` en el commit de arriba), lo que mis reportes dejaron
escrito en `docs/tasks/BANDEJA_code.md` y su histórico, y lo que esta sesión tiene disponible.
**Lo que una instancia anterior usó y no escribió, no está acá** — y de eso hay: los scripts de los
textos 27 a 29 fueron `python3 -c` y heredocs que no quedaron en ningún archivo. Lo que reconstruí
va marcado como reconstrucción, con la fecha de hoy, no con la del texto del que salió.

**Esta ficha no copia sus fuentes** (condición de delamor, 12 nov): cada fila dice dónde mirar.

---

## 1. Dónde vive Code

- Un Codespace de `gadanindelamor/ckm`, en `/workspaces/ckm`, rama única `main`. El código del
  instrumento corre **sólo acá** (`docs/opus/WORKFLOW_TRUST_v1.md` §3).
- Git lo hace Code: `git pull --rebase --autostash origin main` antes de trabajar y antes de cada
  push (`CLAUDE.md`, P31).
- Permisos: borrado sí, dentro del workspace. El clasificador de permisos del harness bloquea a
  veces `git add` sobre `process/replay/_private/` (`Sensitive-Source Provenance`) y el bloqueo es
  **intermitente**: se reintenta antes de escalarlo (`CLAUDE.md`).
- `.env` y las claves viven en los secrets del Codespace, no en el repo (`CLAUDE.md`, 11 nov).

## 2. Los mecanismos que ya existen en el repo

Son los assets que **no** hay que inventar. Cada uno con su alta medida hoy con
`git log --diff-filter=A`.

| mecanismo | dónde | qué hace (una frase) | alta | reusado | generalizable |
|---|---|---|---|---|---|
| El directorio de una corrida, *oneshot* | `iap_chatroom/run_dir.py` (231 líneas) | carpeta nueva siempre, se escribe sólo ahí, y al terminar se copia a `process/`; las cuatro reglas, en su docstring | 11 nov 2026 | sí, la suite y el caso 0 | **sí**: es la forma de "nada se borra" |
| La guarda de la suite | `tests/conftest.py` (159 líneas) | antes de cada test `run_store` vuelve a "nadie lo pidió", para que ningún test escriba en el `state_dir` del repo; el por qué, en su docstring | 20 oct 2026 | sí, cada corrida | sí |
| El alcance de pytest | `pyproject.toml:71`, `testpaths = ["tests"]` | la suite es `python -m pytest tests` y nada más; lo de afuera son drivers | 11 may 2026 (el archivo) | sí | sí |
| `preservar_estado()` | `iap_chatroom/tests/test_caso_serie2_caso0.py:499` | mueve el estado anterior a `process/` con fecha antes de una corrida | — | sí, el caso vivo | **sí, y hoy no está donde se la busca**: vive dentro de un driver que la suite no ve (tensión 3 del (0)) |
| El lanzador del caso 0 | `iap_chatroom/correr_caso0.sh` (273 líneas) | levanta el server y corre el caso; declara la máquina | 25 oct 2026 | sí | parcialmente: es del caso 0 |
| El keep-alive | `tools/keepalive.sh` (123 líneas) | actividad liviana para que el Codespace no se apague; escribe `logs/keepalive.log`, trackeado (P31) | 9 sep 2026 | sí, cada sesión | sí |
| El keep-alive chico | `scripts/keepalive.sh` (21 líneas) | la versión de una terminal, de 9 oct; **no se sabe si es precursor o segundo intento**, y está dicho en la BANDEJA (11 nov) | 11 nov 2026 (al índice) | no | no |
| El atajo de la suite | `tests/run_tests.sh` (6 líneas) | corre `python -m pytest tests` | 11 nov 2026 | poco | sí |

## 3. Los scripts de verificación — lo que no estaba guardado, y ahora sí

**Estado antes de hoy: ninguno estaba guardado.** Los de los textos 27 a 29 fueron `python3 -c` y
heredocs dentro de la sesión; lo único que quedó de ellos es lo que dicen mis reportes. Hoy entran a
`tools/verify/`, reconstruidos desde esos reportes y **corriendo contra el repo de hoy**, cada uno
con su docstring (qué compara, qué no compara, de qué texto salió, su control). El índice de la
carpeta está en `tools/verify/README.md`.

| script | qué compara | de dónde sale | control | reutilizable |
|---|---|---|---|---|
| `verificar_rutas_en_md.py` | las rutas que un `.md` cita, contra `git ls-files` y el filesystem; separa ruta, cita por línea, referencia a función, nombre suelto y lo que tiene barra y no es ruta | el (5) del texto 29, donde 11 de 20 "rotas" eran falsos positivos del instrumento | una ruta plantada en un `.md` de prueba: la encuentra, y sale con 1 | sí |
| `verificar_citas_por_linea.py` | cada `archivo.py:N` con un nombre al lado, contra el archivo de hoy | la lección 1 del (5) del texto 29 (las dos citas de la DEFS v20 vencidas en doce días) | una cita plantada con un nombre que no está en el archivo | sí |
| `comparar_arbol_sha256.py` | dos árboles, ruta por ruta, por sha256 | la comparación del histórico de los textos 27–29; sirve para la prueba en frío de la Fase D | `process/iap_series_freeze_20261008` contra `iap_chatroom`: 27 iguales, 29 diferencias | sí |
| `detectar_escritura_al_importar.py` | el AST a nivel de módulo de cada `.py`: qué escribe, qué borra y qué corre con un `import` | P23: importar un driver lo ejecuta, y dos drivers armstrong pisaron el corpus de 40 el 9 nov | un `.py` plantado que escribe al importarse (lo marca) y otro que escribe dentro de un `def` (no lo marca) | sí |

**Lo que midieron hoy, al guardarlos** (los números están acá y no en los docstrings, porque son de
hoy y los docstrings son de siempre):

- las rutas, sobre los 17 `.md` que el texto 29 llamó vivos: **152 rutas, 18 citas por línea, 3
  referencias a función, 136 nombres sueltos; 13 ROTAS y 25 ambiguas**. El 9 nov el mismo conjunto
  dio *"229 rutas, 9 rotas"*. **No reproduce el número, y la causa es la reconstrucción:** cuenta y
  clasifica distinto (los nombres sueltos salieron de "rutas" a su propia clase; `P1P4/…` cuenta
  como ruta). Lo digo como divergencia, no como mejora;
- las citas por línea, sobre la DEFS v20 y la v21, CONVENTIONS, README, CHANGELOG, CLAUDE.md y el
  BRIEF: **45 citas, 4 vencidas**, que son **dos** citas, cada una en las dos DEFS:
  `services/corpus_service.py:410` (`build_first_W`, hoy en 483) y
  `iap_chatroom/ckm_monitor.py:628` (`_calibrar_antes_de_instalar`, hoy en 531 y 672). Son las dos
  que encontré a mano el 9 nov, **y la DEFS v21 las heredó**: dato para Opus, no lo toco;
- la escritura al importar, sobre `experiments/`, `iap_chatroom/tests/`, `process/experiments/`,
  `tests/` y `services/`: **175 `.py` mirados, 3 escriben o borran al importarse** —
  `iap_chatroom/tests/test_armstrong_replica_seed123.py` y `…_via_corpus_v3.py` (los dos de P23, con
  sus rutas fijas a `process/experiments/`) y `experiments/exp_monitor_trajectory.py` (un
  `rmtree()`). **En `tests/` y `services/`: ninguno.**

## 4. Las líneas de bash y de git que uso siempre

Las que ya están escritas, con su fuente. **Ninguna se copia acá entera**: se nombra dónde vive.

| qué | dónde está escrita |
|---|---|
| el pull con `--autostash` | `CLAUDE.md` (P31, 11 nov) y `PROTOCOLO…v1.md` §10 |
| commit nombrando los archivos, sin `add -A` ni `commit -a`, sin la línea Claude-Session | `PROTOCOLO…v1.md` §6; `docs/opus/ARRANQUE_code.md` punto 1 |
| la suite, y nada más que `tests` | `CLAUDE.md`; `pyproject.toml:71` |
| la hora en UTC y GMT−3 | la misma línea que usa Opus (`docs/opus/ASSETS_opus_v1.md`) |
| un inventario va como comando, no como lista | `readme/CONVENTIONS.md` |

Las que **no** estaban escritas en ninguna parte, y uso en cada sesión:

| qué | la línea | desde |
|---|---|---|
| los locks del arranque | `find .git -name '*.lock'` | el chequeo §2, desde que existe |
| el estado del arranque | `git status -sb` y `git log -3 --format='%h %ad %s' --date=short` | — |
| contar `.py` por carpeta sin contar los no trackeados | `git ls-files <dir> \| grep -c '\.py$'` | hoy, para la tensión 4 del (0) |
| el alta de un archivo | `git log --diff-filter=A --format='%ad' --date=short -1 -- <archivo>` | el texto 29 |
| nombres con espacios | `git ls-files -z` y partir por `\0` | hoy: `git ls-files` partido por espacios rompía 25 `.md` |
| la suite sin pasar por `tail` | `python -m pytest tests -q -rs > <archivo>` y después leer el archivo | la lección del intermitente #4 (BANDEJA_opus, 9 nov) |
| editar un archivo largo sin reescribirlo | un `python3` que lee, hace `assert s.count(viejo) == 1` por reemplazo y escribe | igual que Opus; hoy me frenó dos ediciones mal ancladas |

**Lo que el mecanismo debería absorber, de los assets de Opus** (lo pregunta el texto 34): las dos
primeras de su tabla. La de **los locks renombrados antes y después del commit** es la misma
necesidad que el `find .git -name '*.lock'` de mi arranque, y hoy son dos líneas distintas para una
sola cosa, cada una viviendo en la memoria de una sesión. Y la **edición con `assert count == 1`**
es un control positivo escondido en una línea de bash: si el ancla no está exactamente una vez, no
escribe. Esa es una comparación que muestra y se detiene, y le corresponde al mecanismo, no a la
memoria de cada instancia. La tercera (la hora) ya es común a los dos.

## 5. Lo que vive sólo en la sesión

No está en el repo, no sobrevive al corte, y por eso se nombra:

| qué | detalle |
|---|---|
| el permisado | `.claude/settings.json` (3 líneas de `allow`) y `.claude/settings.local.json` (11), **trackeados** desde el 11 nov (`d7be82f`): son permisos de trabajo, no conf de la máquina (decisión del 12 nov) |
| las herramientas del harness | lectura y escritura de archivos, bash, búsqueda, y la ejecución en background con su aviso al terminar. No se declaran en el repo: cambian con el entorno, no con el proyecto |
| las skills disponibles | ninguna es del proyecto. Las que hay son del harness (documentos, revisión de código, artefactos…) y **ninguna se usó en el trabajo de TRUST**. La única skill del proyecto es `cold-referee`, y vive del lado de Opus (`docs/opus/ASSETS_opus_v1.md`) |
| artifacts y plugins | ninguno en uso |
| el scratchpad | un directorio temporal por sesión, fuera del repo, para salidas intermedias. Nada que importe queda ahí: lo que importa va a un archivo del repo |

## 6. Lo que no pude relevar

- **Los scripts de los textos anteriores al 27**, y los de los textos 30 a 32: no quedó archivo, y
  sus reportes no siempre dicen la forma exacta. Lo que reconstruí es lo que los reportes describen
  con suficiente detalle para medir de nuevo; el resto no está.
- **Si una skill del harness hizo algo en una sesión anterior:** no hay traza de eso en el repo.
