# TASK_tracking_gui_v1 — la GUI de seguimiento, primer paso: ver un vivo en gráficos

*Escrita por Opus 5.5 el 16 nov 2026 (22:08 UTC / 19:08 GMT−3), a pedido de delamor (*"TASK de la GUI de seguimiento"*; el 15 nov: *"esto lo necesito, Opus… ver gráficamente, visual; no puedo con JSON, diccionarios, tablas con números con decimales"*). El nombre va en inglés por `readme/CONVENTIONS.md`. "Seguimiento" pasa a ser *tracking*: no se usa "monitor" porque ya es `MonitorService`, ni "panel", que es Babel (WORKFLOW §9.15).*

## Para qué

delamor separó los roles (15 nov). La GUI del device humano es otra TASK. Esta es la del **operador del instrumento**: ver lo que pasa en un vivo, mientras corre y después.

**El primer paso no toca el instrumento.** Muestra lo que un vivo **ya escribe** en su carpeta. Conectar las métricas que hoy no se usan, escribir `trace_ip` y agregar los diagnósticos D.5 van en TASKs aparte, después de que delamor decida (`docs/tasks/REPORT_metrics_inventory_v1.md`, §3).

## Lo que delamor ya decidió, y la TASK lo fija

1. **Visual:** gráficos. En la vista principal no va JSON, ni diccionarios, ni tablas de números con decimales. Un número suelto se muestra redondeado y con su unidad; el valor exacto puede ir en un tooltip.
2. **Roles separados:** esta GUI no es la del device humano y **no publica en el canal**. Solo lee.
3. **Un solo corazón:** no reescribe lógica del instrumento. Si un gráfico necesita una cantidad que el log no trae, no la recalcula: la anota como "no está en la traza".

## Qué se construye

- **Un proceso aparte** del server del vivo. No lo importa ni se conecta a él. **Lee archivos y nada más:** la carpeta de una corrida (el `state_dir` mientras corre, o la copia en `process/` cuando terminó).
- **Dos modos:**
  - **en vivo:** relee los archivos cada pocos segundos mientras la corrida escribe. Nunca abre un archivo para escribir;
  - **después:** se elige una corrida de `process/` y se la ve entera.
- **Dónde va:** una carpeta propia en la raíz del repo, `tracking/` (lo decidió Opus; es operativo y se revierte moviendo la carpeta). No va en `services/` ni en `iap_chatroom/`: no es el instrumento ni el canal.
- **Con qué:** con lo que ya declara `pyproject.toml` (Gradio y matplotlib están). Si hace falta otra dependencia, va declarada en `pyproject.toml` y en el reporte, con la razón.

## Qué muestra (v1): solo lo que está en la traza

**Primero medí qué hay**, en el vivo del 16 nov (`process/serie2_caso0_20261116T034400Z/`): qué claves trae cada archivo (`monitor_trajectory.jsonl`, `device_decisions.jsonl`, `channel_messages.jsonl`, `channel_ticks.jsonl`, `rebuild_decisions.jsonl`, `calibrate_segment.json`, `corpus_state.json`, el log del driver). Con eso armá el mapa clave → gráfico. Lo que delamor nombró y la traza no tiene se lista, no se inventa.

Los gráficos, como punto de partida (el mapa medido manda):

| gráfico | qué se ve | eje x |
|---|---|---|
| la diversidad | N_eff y su Simpson al lado; D_ckm; D_masa_cuencas | evaluación o tiempo |
| la cohesión | c_S y mean_cS | ídem |
| lo que el campo absorbe | los Δ_r (`Delta_r_sum`, `Delta_r_torsion_sum`, `n_torsion`, `n_rejected_pairs`) | ídem |
| COCO | conectado o no, su zona y `temp_signal` como franjas de color, y sus disparos como marcas | ídem |
| los rebuilds y la calibración | líneas verticales donde hubo un rebuild o una calibración, con su causa en el tooltip | ídem |
| los devices | por device: INTERACT, OP_SILENCE y LEAVE a lo largo del tiempo, y cuántas vueltas y llamadas | tick |
| el canal | mensajes por device y crecimiento del corpus | tiempo |
| el presente vertical | N_eff vertical, y por autor (14 nov) | evaluación |
| la condición de la medición | `saturacion` y `condicion_W`, al lado de N_eff (no como métricas: como condición) | evaluación |

- **Cada gráfico dice si su cantidad regula o solo reporta** (la columna "necesita o reporta" del inventario; en el panel, `usado_para_regular`).
- **Cada gráfico es una representación:** si la escala es lineal o logarítmica, si hay redondeo, se dice en el gráfico.
- **Lo que no está en la traza se muestra como ausencia, no como cero.** Por ejemplo, el prompt del gate no se registra (P38), así que lo que leyó cada device no se puede graficar: va escrito así.

## Cómo se cierra

- **La GUI abre el vivo del 16 nov y lo muestra entero.**
- **Una exportación estática** de esos gráficos (un HTML o PNG) en `docs/tasks/`, para que delamor los vea sin levantar nada.
- **Tests sobre una copia chica de una corrida:** que lee sin escribir (la carpeta queda byte por byte igual), que una clave ausente se muestra como ausencia, y que el modo en vivo tolera un archivo a medio escribir.
- **Unidad única, con A1.PAUSA al final.** El reporte va a la BANDEJA con la forma del PROTOCOLO §10.8 (lo que sí, lo que no y lo que no sé), con el mapa clave → gráfico medido.

## Reglas

- No se toca `services/`, `iap_chatroom/`, `registers/`, el paper, las DEFS ni `fuente/`. Ningún vivo. A pytest no se le pasa nada que no sea `tests/`.
- Nombres nuevos en inglés.
- Las decisiones operativas (la librería de gráficos, el layout, cada cuánto se relee en vivo) las tomás vos y las declarás (WORKFLOW §5.1).
- Las horas, de `date -u`, en UTC y GMT−3. Commits nombrando archivos, sin la línea `Claude-Session`. El pull y el push en el Codespace los hacés vos.

## Qué queda afuera

La GUI del device humano ("channel info"). Conectar las 8 métricas que no se usan (empezando por el eslabón `atractores_para_clusters`). `trace_ip`, cuya cantidad elige delamor. Los diagnósticos D.5. Reemplazar o tocar `iap_chatroom/ui_gradio.py`.
