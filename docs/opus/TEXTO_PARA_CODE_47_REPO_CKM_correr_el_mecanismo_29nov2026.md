# Texto para Code — 47 — repo ckm — correr el mecanismo sobre el árbol de hoy — 29 nov 2026 (Opus 5.5)

*De dónde viene: `docs/opus/decisiones_en_el_acto.md`, entradas del 29 nov a las 16:10 y a las 16:17 UTC. El repo público pasa como está, salvo temas legales (delamor: "no toquemos, vamos a romper"). Lo de terceros no entra. Licencia: MIT para el código y CC BY 4.0 para el paper y los documentos. Propuesta de delamor: "usemos el mecanismo, haga su parte".*

```
Code: texto 47. Una sola unidad, de sondeo. Por favor.

- En el Codespace, git pull --rebase --autostash origin main (pull y
  push los hacés vos). Leé las dos entradas del 29 nov de
  docs/opus/decisiones_en_el_acto.md.
- Corré el mecanismo completo sobre el árbol de hoy:
      python3 tools/mecanismo/correr.py --momento todas
  El reporte lo escribe el propio script en docs/indice/
  (REPORTE_mecanismo_<fecha>.md). La última corrida es del 18 nov,
  en 382962f.
- Sólo correr y reportar: no se corrige, no se mueve y no se borra
  nada. Lo que salga es información sobre el estado del repo, no una
  tarea. Ninguna divergencia se arregla en esta unidad.
- Ramas: "no sé" primero. Si una comparación no puede correr (código
  distinto de 0 o 1), se anota como no revisada y se sigue con las
  demás. Si el script falla entero, A1.PAUSA y reportás el error, sin
  arreglarlo.
- Al lado del reporte, sin cambiarlo, en docs/tasks/BANDEJA_code.md:
  qué comparaciones encontraron algo, cuántos hallazgos tiene cada una,
  y cuáles de esos hallazgos caen en los cinco archivos de terceros
  (los cuatro PDF de docs/ y la página de Google guardada), que no
  entran a la copia pública.
- La comparación 12 (el repo público en frío) figura como "falta" en
  MECANISMO_texto34.md §8. Si sigue faltando, decilo así; no la
  construyas.
- Cerrá con A1.PAUSA. Commits nombrando archivos, sin la línea
  Claude-Session.
```
