# ESTADO — texto 25 (P19 A, docstrings, P18, el reloj, la copia de monitor_service)

*Última escritura: 2026-11-06 03:20 UTC. Lo escribe Code (Claude Opus 5).*

## Estado: CERRADO

Los seis puntos corridos y commiteados. El reporte entero está en `docs/tasks/BANDEJA_code.md`,
entrada **REPORTE texto 25 — 2026-11-06 03:17 UTC**.

| punto | qué | commit |
|---|---|---|
| 1 | P19 A: ε en la regla de empate, el hueco medido en las 16 W, el recálculo | `a7bec84` |
| 2 | los docstrings del instrumento | `5f4c774` |
| 3 | P18: el caso vivo anclado al intento 4 preservado | `de08f44` |
| 4 | el test intermitente corre vueltas declaradas; la anomalía declarada y fechada | `6137860` |
| 5 | `monitor_service.py` del 8 jul a `process/` | dentro de `de08f44` |
| 6 | la convención de la anomalía declarada donde se observa | `a8d239b` |

**Suite al cerrar:** `python -m pytest tests -q` → **972 passed, 7 xfailed, 0 failed** (56,4 s).
Eran 965 + los 7 de `tests/test_epsilon_del_empate.py`.

## Lo que cambió el instrumento

`relax_orbit` aplica `|h_i| ≤ ε ⇒ conserva σ_i`, con `ε = epsilon_empate(W) = 2·N·u·max_i Σ_j |W_ij|`
y `u = 2^-53`. Una sola definición, en `services/landscape_engine.py`. **Todos los números del repo
anteriores al 6 nov 2026 son del paso de float64**, y están fechados en
`process/paso_de_float64_hasta_05nov2026/`.

Lo que el recálculo movió y lo que no, en una línea: **ningún signo cambió** (ni el `separa` de los 14
márgenes, ni `d_exacto`, ni el λ del mínimo, ni `n_eff_exacto ≥ 2`, ni `α ≤ 2/3`); **F(20) =
2,6122437438 idéntico**; **el −21,8 % del abstract no cambia**; se movieron los valores de N_eff (14/14
márgenes, 54/80 puntos de la curva), κ en las 14, el conteo "a menos de 0,01 del piso" (10 → 9), un
booleano del estimador muestreado (3/14 → 4/14 leen por debajo de 2, y es el sesgo del plug-in) y
`caso09 forzado` de la medida de referencia (804 → 670 órbitas).

## Decidido en el chat

- **La divergencia 1 queda como está** (delamor, 6 nov: *"el punto 5 entro … ok"*). El punto 5 vive
  dentro del commit del punto 3 y el mensaje de ese commit no lo nombra; la traza es la BANDEJA. No se
  reescribe historia.

## Lo que espera

- **P21 (NO BLOQUEA)**, en la BANDEJA: si ε entra a `medido(W)` —que es su lugar por I5— o queda
  declarada aparte como regla del paso. Default vigente: declarada aparte, porque meterla en `medido`
  obliga a tocar el `Ciclo` congelado y la serialización ya persistida.
- Las divergencias 2, 3 y 4 del reporte, por si alguna no va.
- **El vivo**, que no se corre sin orden de delamor.
- El relevo de **P19** y **P20** a `DECISIONES_opus.md`, que es de Opus.
