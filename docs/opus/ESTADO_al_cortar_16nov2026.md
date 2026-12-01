# Estado al cortar — 16 nov 2026 (03:49 UTC / 00:49 GMT−3) — Opus 5.5

delamor: *"Code ya está cerrando. Nos preparamos para lo mismo"*. La sesión empezó el 15 nov con *"no cambiar NADA, AHORA. PAUSA. PENSAR"* y terminó con el vivo corrido. Al escribir esto la PC está en `1d0d6cf` y falta el push de este cierre.

## Lo decidido (detalle y citas en `decisiones_en_el_acto.md`, 15 y 16 nov)

| qué | dónde quedó |
|---|---|
| Nombres en inglés, la regla de siempre; y no cambiar también es una decisión, que se pesa con la misma firmeza | `readme/CONVENTIONS.md`, "Nombres en inglés" |
| El mecanismo es un componente de TRUST, no de CKM: sale de `tools/` (ejemplo de delamor: `/workflow/`), y se mueve y se renombra en un solo movimiento | decisiones; TASK por escribir |
| Las GUI separan los roles: device humano ("channel info", lo mismo que recibe un device IA) y seguimiento (visual) | decisiones; TASKs por escribir |
| "Panel" es Babel (seis objetos en el código) | WORKFLOW §9, punto 15 |
| Lo operativo se resuelve y se declara, no se escala | WORKFLOW §5.1 |
| Engine y analytics: el criterio de delamor ("¿la necesita para funcionar o solo reporta?") y el de propósito (dinámica, declaración, fórmula), **en prueba**; "un solo corazón" | `TASK_metrics_inventory_v1`, puntos 6–9 |
| Para el paper: cautela con "aislar" (l. 331, 626 del print v41.7) y con el azar pseudoaleatorio (l. 398); las observaciones valen en el marco declarado, con sus ausencias | decisiones |
| Qué ve un device en el vivo: lo mismo que antes (la línea del campo queda; se revisa después) | decisiones |

## Lo que se hizo

- **`TASK_metrics_inventory_v1`** (Code): 29 métricas, `docs/tasks/REPORT_metrics_inventory_v1.md`. `analytics.py` tiene cinco funciones sin llamador ni tests. La coercividad está cortada en `cluster_nodes`. SALAMANCA y Néel aparecen 34 veces en las DEFS y no están en `services/`.
- **P38, medida:** la línea del gate es `D_ckm | temp_signal | c_S=None | fi=None | Delta_r=None`. En el vivo, `c_S` se calculó 42 veces y no llegó nunca al device. Los vivos anteriores también vieron `None` (leído en git).
- **Los criterios de diversidad** (Code, `DRAFT_REG_diversity_criteria_vs_code_v1.md`): la ponderación por masa estaba especificada el 9 sep, y `TASK_criterios_diversidad_services_v1` a `v6` tiene tres decisiones de delamor que nunca se cerraron: **D2** (ponderar, que delamor ya decidió el 15 nov), **D3** (el alcance) y **D4** (los nombres de las dos coercividades).
- **El vivo `serie2_caso1`** (16 nov, commit `6d21c49`; registro `docs/tasks/DRAFT_REG_serie2_caso1_v1.md`):
  - COCO se conectó, con 42 evaluaciones y 0 disparos; 71 textos; TOO_COLD.
  - El gate corrió por primera vez y no frenó.
  - Qwen: 31 vueltas y 1 LEAVE.
  - Los artefactos dicen `caso0` / `S2-C0`.
  - El diff desde el intento 6 y el stack están declarados.

## Lo que espera, en orden (de a una)

1. **delamor lee:** el registro del vivo, el inventario y los criterios (*"no quiero precipitarme"*). Después: D3, D4, cuáles métricas no van, y si los dos borradores de REG pasan a `registers/`.
2. **La GUI de seguimiento,** visual, como proceso aparte que lee los logs: puede mostrar este vivo. TASK por escribir.
3. **La GUI del device humano** ("channel info"). delamor: *"BLOQUEA PAPER"*.
4. **Renombres al inglés y el mecanismo a `/workflow/`,** con el nombre del caso (`S2-C0`, constante del instrumento y 8 aserciones).
5. **La próxima versión del paper:** los márgenes de §7.4 anteriores a ε, la cautela con aislar y con el azar, lo abierto reescrito como pregunta, y el grupo B.
6. **Antes del próximo vivo:** preguntarle a delamor si se incluye a Qwen (BANDEJA_opus).

## Lo raro, del día

- **La regla del inglés "dicha mil veces" no llegaba:** estaba en chats y en textos de tareas, no donde lee cada instancia. Lo mismo pasó con D2: especificada el 9 sep y vuelta a decidir el 15 nov. **No hay lista de TASK abiertas ni de decisiones pendientes:** lo que no está listado no se busca.
- **Opus, A3 varias veces:**
  - pasó de "grep no encontró" a "no está" (la lección 2 de CONVENTIONS, que ya estaba escrita);
  - dijo "ruido" y "no es verdad" de la línea del campo;
  - registró como decisión el "LandscapeAnalytics, ponele";
  - usó "invitar" para Qwen.
- **Code dijo "primer vivo con Qwen":** Qwen está en los logs de los intentos 2 a 6.
- **El prompt del gate no se registra:** lo que leyó cada device en el vivo no tiene traza.
