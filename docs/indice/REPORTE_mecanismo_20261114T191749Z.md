# Reporte del mecanismo — 20261114T191749Z

*14 Nov 2026, 19:17:49 UTC / 16:17:49 GMT−3, en `84802ee`. Momento: `pre_paper`. Lo escribe `tools/mecanismo/correr.py` (paso 1, TASK_mecanismo_v1).*

**Sin veredicto global** (PROTOCOLO §2): tres listas. Y la forma de reportar del §10.8: lo que sí, lo que no y lo que no sé.

## Revisé

Ninguna comparación corrió en este momento.

**0 salieron con 0** (no encontraron nada), **0 con 1** (encontraron algo), **0 con otro código** (no se pudo revisar).

## Encontré

Ninguna de las que corrieron encontró algo. **Eso no dice que el repo esté bien:** dice que estas comparaciones no vieron nada. Lo que no miraron está abajo.
## No pude revisar

**Existen y no corren en `pre_paper`** (§7 dice cuándo corre cada una):

- **1** — las rutas que un .md cita, contra git ls-files y el filesystem. Corre en: pre_push, fase_c, pre_tag.
- **2** — cada cita archivo.py:N con su nombre al lado, contra el archivo de hoy. Corre en: pre_push, pre_tag.
- **3** — qué .py escribe, borra o corre al importarse (P23). Corre en: pre_vivo, pre_tag.

**Todavía no existen como script** (§5), y por eso el mecanismo no las miró:

- **4** — dos árboles, ruta por ruta, por sha256. necesita dos árboles como argumento: no hay un default que valga para todos los momentos. Se corre a mano, o la Fase D le pasa el clon limpio (§8.3).
- **5** — lo que un docstring afirma del comportamiento, contra el código. falta; es el paso 8 de la TASK. El instrumento del texto 28, el que más falsos positivos dio (el None de un parámetro contado como retorno).
- **6** — una lista escrita en un .md, contra la lista que el código produce. falta; el caso que lo pide es ARCHIVOS_DE_ESTADO (§5).
- **7** — lo que el paper cita como verificable, contra el código o el JSON. falta; es el paso 7 de la TASK, y necesita fuente/afirmaciones.toml, que hoy no existe y lo escribe Opus (MECANISMO §4).
- **8** — la versión citada de un documento, contra el archivo de número más alto. falta; es el paso 2 de la TASK.
- **9** — qué test lee un archivo que no está trackeado, contra git ls-files. falta; es el paso 3 de la TASK.
- **10** — los .py que escriben con ruta fija, contra los drivers habilitados. falta; es el gate del paso 9. La columna ya la genera el glosario.
- **11** — un Pn de la BANDEJA, contra su respuesta en DECISIONES_opus.md. falta como script; hoy se hace a mano en el ARRANQUE (PROTOCOLO §2 y §8).
- **12** — el repo público nuevo en frío, contra el mapa afirmación → comando. falta; es el paso 10 de la TASK (Fase D), y necesita la 7.

## Lo que este reporte no sabe (M.M.)

Es lo que `MECANISMO_texto34.md` §7 declara, y no cambia por una corrida limpia:

- si una afirmación es **pertinente** o **verdadera**: sólo se compara lo declarado con lo hecho;
- la **ausencia declarada**: un `.md` que dice "hoy no existe `.devcontainer/`" es verdadero y sale como roto. Ese discernimiento es del lector;
- lo que vive **fuera del repo** (la PC de delamor, `antropic/`);
- lo que un docstring dice sobre **por qué** hace algo;
- las **decisiones**: si están tomadas, por quién, y si siguen valiendo;
- lo que **nadie declaró**: una comparación que no está en las dos listas de arriba no existe para este reporte. **Esa es la grieta del diseño, y queda escrita.**

