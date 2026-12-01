# Estado al cortar — 14 nov 2026 (20:40 UTC / 17:40 GMT−3) — Opus 5.5

delamor: *"cerramos, registramos lo que corresponda y luego pusheo cuando me des el OK"*. Al escribir esto, la PC está en `58fc514`, igual que origin; falta el push del commit de este cierre.

## Lo que se cerró hoy

| qué | dónde | commits |
|---|---|---|
| `TASK_mecanismo_v1`, las tres unidades y los diez pasos | `docs/tasks/BANDEJA_code.md` (reportes de 19:19 a 20:25 UTC) | `cbe5a9b` … `b090a3c` |
| `TASK_w_author_v1`: el autor en el corpus, UNKNOWN cuando nadie lo declara; W igual bit a bit | ídem, 19:35 y 19:44 UTC | `4ee2efe`, `b134aa9` |
| `fuente/afirmaciones.toml` (Opus): 44 afirmaciones, 14 `sin_comando`; capas 1 y 3 propuestas por Code | `fuente/` | `c892e7c`, `1feaa20` |
| `fuente/objetos.toml`: P35 (columna `nota`) y las tres filas del paso 5 | `fuente/` | `c892e7c` |
| P34, P35, P36 y P37 respondidas; P37 aplicada (el `build-backend`; el repo nunca se había instalado) | `DECISIONES_opus.md` | `e7890bc`, `e25ed65`, `58fc514` |
| El dibujo de los órdenes k−1, k, k+1 con los índices I_j | `docs/opus/COMPOSICION_dibujo_ordenes_k_14nov2026.svg`; agregado en `COMPOSICION_de_perspectivas_10nov2026.md` | `9d7c0c5` |

**La suite, al cierre:** 1140 passed, 0 failed, 6 no medidos (los de P23), 7 xfailed.

## El mecanismo: se usa, no es obligatorio

delamor (a Code, y a Opus en este chat): *"lo usamos, pero no es obligatorio"*; *"yo recomiendo hacer muchas pruebas antes de volverlo obligatorio"*. La propuesta de Opus, que delamor no contradijo, fue: herramienta que muestra hasta que cierre el paper (la comparación 7 antes de cada versión), muchas pruebas después, y la obligatoriedad, si llega, antes del tag del repo público. **La fecha de la obligatoriedad no está decidida.**

**La excepción, dicha:** el gate de los vivos ya frena (`iap_chatroom/server.py`, por decisión de delamor del 13 nov). Va a correr de verdad por primera vez en `serie2_caso1`. Para pasar igual: `--correr-igual "<razón>"`, y la razón queda en el log.

## Lo que espera

- **El paper, §7.4:** los márgenes "−0.361 a −0.065" y "−0.064897" son del paso anterior a ε. Lo registrado desde el 6 nov da −0.373 y −0.065339. La comparación 7 los encuentra (son las 2 DIVERGENTES). Se corrigen en la próxima versión; la línea es de Opus.
- **El grupo B del review** (delamor), sin cambios desde el ESTADO del 13: 60 y 61 propuestos, 49, 8, 21–26 y 47. Los 21–26 son además las filas de la capa 3 de `afirmaciones.toml`.
- **`serie2_caso1`**, el próximo vivo: tiene el autor en el corpus y el gate. No corre sin orden de delamor.
- **La clasificación de lo que el mecanismo encuentra:** 263 rutas ROTAS y 52 versiones VENCIDAS, sin separar entre las que piden arreglo y las que son traza o ausencia declarada. Es la condición para volverlo obligatorio.
- **El campo `license` de `pyproject.toml`:** una advertencia de deprecación, registrada y sin tocar. Antes del release.
- **COMPOSICION:** qué son los dos círculos de cada perspectiva (pregunta de Opus a delamor) y el piso de la recursión.

## Lo raro, del día

- **Dos cruces entre Opus y Code** en el paso 7 (cada uno escribió sin ver el commit del otro). Se resolvieron en la BANDEJA y vale la igualdad como regla de comparación. Lo que pasó: dos escritores en paralelo sobre el mismo paso, con el pull como único canal.
- **La prueba en frío falló dos veces por lo mismo:** lo que no está commiteado no existe para el clon. Para esa prueba, commitear es parte de la prueba.
- **Cada paso del mecanismo se encontró a sí mismo** (falsos positivos en los pasos 2, 3, 5 y 8; un falso negativo en el 9, con la forma exacta de P23). Es la razón de fondo para no volverlo obligatorio todavía.
- **Opus corrió `python3 -c` en la PC** para leer JSON (está dicho en `decisiones_en_el_acto.md`), y pidió permiso de borrado sobre `ckm___source` para los locks de git.
