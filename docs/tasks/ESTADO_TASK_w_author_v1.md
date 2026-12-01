# ESTADO — `TASK_w_author_v1`

*Última escritura: 14 nov 2026, 19:44 UTC / 16:44 GMT−3, por Code.*

**Una unidad, cerrada.** El (0), el diseño y la construcción, en dos commits:
el (0) y el diseño en `4ee2efe`; la construcción en el commit de este cierre.

## Qué quedó

| | dónde |
|---|---|
| `AUTHOR_UNKNOWN = "UNKNOWN"` y `self._authors`, paralelo a `_texts` | `services/corpus_service.py` |
| `ingest(…, authors=None)`: `UNKNOWN` si no se declara; `ValueError` si el largo no coincide | `services/corpus_service.py` |
| `get_authors()`, tupla de sólo lectura | `services/corpus_service.py` |
| `"authors"` en el estado persistido; al cargar se completa con `UNKNOWN` sin reescribir el archivo | `services/corpus_service.py` |
| `authors=[message.device_id]` | `iap_chatroom/ckm_monitor.py` |
| `presente_vertical_por_autor(orbita_por_texto, authors)`, pura | `services/landscape_engine.py` |
| `por_autor` en el panel, sobre las dos representaciones, con `usado_para_regular: False` | `services/monitor_service.py` |
| 20 tests | `tests/test_w_author.py` |

**W no cambia**, y hay dos tests que lo sostienen: la misma W **bit a bit** (sha256 de los bytes) con
autores y sin ellos, y que el autor no entra a `_clave_de_las_circunstancias()`.

## La suite

`python -m pytest tests -q -rs -p no:randomly`, en serie, 72,32 s:
`1084 recolectados · 1071 passed · 0 failed · 6 NO MEDIDOS (P23) · 7 xfailed`.

## El mecanismo

`docs/indice/REPORTE_mecanismo_20261114T194343Z.md`, momento `todas`, en `4ee2efe`. Las cinco
comparaciones en 12,5 s. **Midió el costo de este cambio:** dos citas por línea envejecieron
(`GLOSARIO_terminos_objetos_v1.md -> corpus_service.py:235 (w_sha)` y
`X_representacion_del_campo_monitor_coco_28oct2026.md -> monitor_service.py:874 (w_sha)`), las dos
recuperables por el nombre.

## Qué queda fuera, como la TASK dice

`W_A` propia y `G[V_A]` (COMPOSICION §5), las perspectivas dentro de un device (el orden k_i), y
cualquier cosa que regule.

## Qué espera, y de quién

- **de delamor:** nada de esta TASK. Lo que sigue en la cadena es el vivo `serie2_caso1`, que es el
  que la necesitaba, y un vivo no se corre sin su orden explícita.
- **de Opus:** `P34` (de la TASK del mecanismo) y la T3 de esa misma TASK, que destraba su unidad 2.

## Cómo se revierte

Sacar `authors` de `ingest`, la clave `"authors"` del estado, la línea del canal, `por_autor` del
panel y `presente_vertical_por_autor` del engine. **W no participa**, así que revertir no puede mover
ningún número del modelo.
