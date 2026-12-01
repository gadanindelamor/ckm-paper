# ESTADO al cortar — 5 nov 2026 (Opus 5.5, Cowork) — cierre de la sesión larga del 2 al 5 nov

La traza está en `docs/opus/decisiones_en_el_acto.md`, del 2 al 5 nov. Lo anterior sigue en los ESTADO del 2, 3 y 4 nov. **La próxima sesión, de Opus o de Code, arranca de cero desde aquí.**

## Lo que vale ahora
- **Paper: la v40** (`docs/opus/PAPER_Landscape_Driven_Device_v40_borrador_opus.md` y `…_print_opus.md`). Es la v39 más lo decidido el 4 y el 5 nov. El detalle está en el bloque del borrador.
- **Ésta fue la última lista de pendientes** (delamor, 5 nov). Lo que surja se decide o se descarta en el acto.
- **El criterio para la capa de abajo** (decimales, librerías, máquina): un gap declarado, no concedido. Se declara una vez y no se persigue. Sólo se mira si una afirmación central depende de él.
- **Sesiones largas.** La estrategia de límites de uso está derogada.
- **Commits** con la noreply, sin `Claude-Session:`. El push lo hace delamor; Opus lo verifica con `git status`.
- **Lo que llega de Code es información.** No se le dan textos nuevos sin antes pensar y diseñar.
- **El instrumento, tal como quedó con el texto 24:**
  - el estimador operativo es el plug-in, con Simpson al lado en los paneles;
  - el segmento de calibrate guarda todas las calibraciones, persistidas;
  - el criterio se llama `se_para` y sigue siendo el colapso;
  - el presente vertical se mide y no regula nada;
  - el rebuild ya no repite la extracción.

## Lo que queda de delamor (dos puntos)
1. **Los Acknowledgments** con su voz, sobre el borrador que está en el bloque de la v40.
2. **El vivo:** cuándo.

## Lo que queda de Opus, para una sesión nueva
- **Evaluar los textos 17, 18 y 19** contra el repo y contra lo que el paper necesita ahora. Nunca se corrieron.
- **Escribir el texto de P19 A** (la tolerancia ε en `relax_orbit`) y lo barato: relevar P19 y P20 a `DECISIONES_opus.md`, el test intermitente con el clock del canal, y mover `experiments/monitor_service.py` a `process/`.
- **El review frío de la v40 `_print`,** si delamor lo quiere.

## Para Code
- Lo último está en la BANDEJA: el texto 24, cerrado; la respuesta de Opus del 5 nov (3a y 4b, aceptadas); y "no hay texto nuevo hasta pensarlo".
- El estado de Code está en `docs/tasks/ESTADO_texto24_se_para_simpson_segmento_vertical.md`.

## Raro
- **El permiso de borrado de Opus no dura entre turnos.** Git deja bloqueos que Opus renombra como `stale-…`, y hay varios en `.git`. Son inofensivos.
- **En `ckm___source/_to_delete/`** quedaron cuatro temporales del armado de la v40.
