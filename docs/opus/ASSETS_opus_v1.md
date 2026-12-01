# Los assets de Opus (Cowork) — v1

*13 nov 2026, 01:25 UTC / 22:25 GMT−3, en `9ad4317`. Lo releva Opus 5.5 sobre sí mismo: es el punto (1) del texto 30 v2 (y del texto 34) del lado de Cowork. Code releva los suyos en el Codespace. **Declaración:** esto sale de lo que Opus hizo en esta conversación y de lo que dejó escrito en el repo; lo que una instancia anterior usó y no escribió, no está.*

## Dónde vive Opus

- Corre en una nube de Anthropic, enlazado a la PC de delamor por la app de escritorio. Desde ahí tiene una shell sobre las carpetas conectadas: `antropic` y `ckm___source`.
- **No tiene borrado** en esas carpetas, salvo permiso pedido en el momento. Por eso git deja locks y temporales.
- **No hace `fetch` ni `push`:** el repo es privado y no hay credenciales. El push lo hace delamor.
- **No ejecuta código del instrumento.** En la PC lee y edita textos (ARRANQUE_opus).

## Líneas de comando que usa siempre (no estaban escritas)

| qué | la línea | desde |
|---|---|---|
| la hora | `H="$(date -u +%H:%M) UTC / $(TZ=America/Argentina/Buenos_Aires date +%H:%M) GMT−3"` | 6 nov (delamor: *"UTC GT-3"*) |
| commit con locks renombrados | antes y después del commit: `ts=$(date -u +%s); for l in $(find .git -maxdepth 2 -name '*.lock'); do mv $l .git/stale-$(basename $l)-$ts; done` | 7 nov; queda en el PROTOCOLO §9.1.3 desde el 13 nov |
| commit | `git add <archivos uno por uno>`, y en el mensaje "Archivos: …" y la coautoría, sin `Claude-Session` | 30 oct (delamor) |
| editar un texto largo | un `python3` que lee el archivo, hace `assert s.count(viejo) == 1` por cada reemplazo, y escribe a un archivo **nuevo** (la versión siguiente). Si un reemplazo no está exactamente una vez, no escribe nada | 12 nov (las v41.2–v41.5 del paper, la DEFS v21) |
| encontrar la sección de una línea | `awk -v n=N 'NR<=n && /^#/{h=$0} NR==n{print h}' archivo` | 12 nov |

**El `python3` en la PC:** el 3 y 4 nov Opus corrió cuentas en la terminal de la PC, y fue A3 (decisiones, 4 nov). El que usa desde el 12 nov sólo edita texto: no importa nada del repo ni corre nada del instrumento. **Queda declarado** como el límite de "en la PC sólo se leen y editan textos". Si delamor lo ve de otra manera, se cambia.

## Skills

| skill | dónde | qué hace | usado |
|---|---|---|---|
| `cold-referee` | la cuenta de delamor; copia en el proyecto claude.ai, `___src_tools/cold-referee.skill` | el lector en frío: una instancia nueva lee sólo el documento con el prompt fijo | review de la v34 (30 oct) y de la v41.1 (12 nov) |

## Lo que Opus escribe, y dónde

`docs/opus/WORKFLOW_TRUST_v1.md` §4, la tabla de lugares.

## Lo que no está

- Ningún script de Opus está guardado como archivo. Las líneas de arriba son todo.
- Lo de las sesiones anteriores, salvo lo que quedó en `decisiones_en_el_acto`.
