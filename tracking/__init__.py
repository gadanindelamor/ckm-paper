"""`tracking` — la GUI de seguimiento del instrumento (TASK_tracking_gui_v1).

Un **proceso aparte** que **sólo lee** la carpeta de una corrida de IAP y la
muestra en gráficos. No importa el server del vivo, no se conecta a él, no
publica en el canal y **nunca abre un archivo para escribir**.

Qué hay acá:

- `trace_reader`: lee la carpeta de una corrida (`.jsonl` y `.json`), tolera
  una línea a medio escribir (modo en vivo) y distingue tres cosas que no son
  lo mismo: la clave **no está** en la traza (ausencia), está y vale `None`
  (nulo registrado), y está con un número.
- `key_map`: el mapa **medido** clave → gráfico, con el rol de cada cantidad
  (`regulates` / `reports` / `condition`, de
  `docs/tasks/REPORT_metrics_inventory_v1.md`), y la lista de **ausencias
  declaradas**: lo que delamor nombró y la traza no trae.
- `charts`: las figuras de matplotlib. Un solo corazón: **no recalcula** nada
  del instrumento; si una cantidad no está en el log, el gráfico lo dice.
- `export_static`: la exportación estática (PNG + un HTML) para leer sin
  levantar nada.
- `app`: la interfaz de Gradio, con los dos modos (en vivo y después).

Medido sobre `process/serie2_caso0_20261116T034400Z/` (el vivo del 16 nov 2026).
Escrito el 17 nov 2026 por Code (Opus 5).
"""
