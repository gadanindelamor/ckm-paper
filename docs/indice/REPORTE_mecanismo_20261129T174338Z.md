# Reporte del mecanismo — 20261129T174338Z

*2026-11-29, 17:43:40 UTC / 14:43:40 GMT−3, en `42db0d0`. Momento: `solo=12`. Lo escribe `tools/mecanismo/correr.py` (paso 1, TASK_mecanismo_v1).*

**Sin veredicto global** (PROTOCOLO §2): tres listas. Y la forma de reportar del §10.8: lo que sí, lo que no y lo que no sé.

## Revisé

| # | compara | código | segundos |
|---|---|---|---|
| 12 | el repo público nuevo en frío, contra el mapa afirmación → comando | `0` | 1.94 |

**1 salieron con 0** (no encontraron nada), **0 con 1** (encontraron algo), **0 con otro código** (no se pudo revisar).

## Encontré

Ninguna de las que corrieron encontró algo. **Eso no dice que el repo esté bien:** dice que estas comparaciones no vieron nada. Lo que no miraron está abajo.
## No pude revisar

**Existen y no corren en `solo=12`** (§7 dice cuándo corre cada una):

- **1** — las rutas que un .md cita, contra git ls-files y el filesystem. Corre en: pre_push, fase_c, pre_tag.
- **2** — cada cita archivo.py:N con su nombre al lado, contra el archivo de hoy. Corre en: pre_push, pre_tag.
- **3** — qué .py escribe, borra o corre al importarse (P23). Corre en: pre_vivo, pre_tag.
- **5** — lo que un docstring afirma del comportamiento, contra el código. Corre en: al_tocar_py, pre_tag.
- **7** — lo que el paper cita como verificable, contra el código o el JSON. Corre en: pre_paper, pre_tag.
- **8** — la versión citada de un documento, contra el archivo de número más alto. Corre en: pre_push, pre_tag.
- **9** — qué test lee un archivo que no está trackeado, contra git ls-files. Corre en: pre_push, pre_tag.
- **10** — los .py que escriben con ruta fija, contra los drivers habilitados. Corre en: pre_vivo, pre_tag.

**Todavía no existen como script** (§5), y por eso el mecanismo no las miró:

- **4** — dos árboles, ruta por ruta, por sha256. necesita dos árboles como argumento: no hay un default que valga para todos los momentos. Se corre a mano, o la Fase D le pasa el clon limpio (§8.3).
- **6** — una lista escrita en un .md, contra la lista que el código produce. falta; el caso que lo pide es ARCHIVOS_DE_ESTADO (§5).
- **11** — un Pn de la BANDEJA, contra su respuesta en DECISIONES_opus.md. falta como script; hoy se hace a mano en el ARRANQUE (PROTOCOLO §2 y §8).

## Lo que este reporte no sabe (M.M.)

Es lo que `MECANISMO_texto34.md` §7 declara, y no cambia por una corrida limpia:

- si una afirmación es **pertinente** o **verdadera**: sólo se compara lo declarado con lo hecho;
- la **ausencia declarada**: un `.md` que dice "hoy no existe `.devcontainer/`" es verdadero y sale como roto. Ese discernimiento es del lector;
- lo que vive **fuera del repo** (la PC de delamor, `antropic/`);
- lo que un docstring dice sobre **por qué** hace algo;
- las **decisiones**: si están tomadas, por quién, y si siguen valiendo;
- lo que **nadie declaró**: una comparación que no está en las dos listas de arriba no existe para este reporte. **Esa es la grieta del diseño, y queda escrita.**

