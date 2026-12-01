# ESTADO — texto 24 (`se_para`, Simpson al lado, el segmento de calibrate, no repetir, el presente vertical)

*Lo escribe Code (Opus 5) en el Codespace. Última escritura: 2026-11-05 02:13 UTC.*
*Fuente: `docs/opus/TEXTO_PARA_CODE_24_REPO_CKM_se_para_simpson_segmento_calibrate_no_repetir_presente_vertical_04nov2026.md`.*

**CERRADO.** Los seis puntos. Reporte completo en `docs/tasks/BANDEJA_code.md`, entrada del 5 nov
02:13 UTC. (La versión anterior de este archivo decía "abierto en el 2d": era el corte del 4 nov por
límite de uso.)

## Cerrado

| punto | qué | commit |
|---|---|---|
| 1 | `se_para`: `margen_se_para`, `no_se_para` (`NO_SE_PARA`), `frac_rec_no_se_para`; los lectores de traza vieja leen las dos claves | `4567eea` |
| 2 a·b·c | `basin_counts`, `n_eff_simpson` → `(valor, causa)`, `estimador_n_eff` en la Config | `be606a9` |
| 2 d | los dos estimadores en el panel de Monitor y en el de COCO, de un solo muestreo | `50b6c9e` |
| 3 | el segmento: todas por `w_sha`, `calibrate_segment.json` en el `state_dir`, Monitor lo lee como contexto | `7c3de2e` |
| 4 | `_compute` no repite la extracción (clave explícita de cuatro circunstancias); 4b medido y no implementado | `900afe6` |
| 5 | el presente vertical: `get_texts`, `presente_vertical` puro, COCO lo calcula y lo reporta | `c5d78b8` |
| 6 | la simulación acotada del conjunto y los tiempos de 3, 4 y 5 | `ad3be44` |

**Suite al cerrar, en serie, dos veces: 965 passed, 7 xfailed, 0 failed** (52,2 s y 51,1 s), 972
recolectados. Tests nuevos del texto: 5 (`se_para`) + 11 (Simpson) + 6 (paneles) + 18 (segmento) +
9 (no repetir) + 10 (presente vertical) = **59**.

**Nada de lo hecho cambia una decisión del instrumento:** el plug-in sigue siendo el operativo, los
umbrales de COCO salen igual, los estados de `calibrate` son los mismos, el criterio sigue siendo el
colapso, y ni el segmento ni el presente vertical entran a ninguna decisión (con test que lo afirma).

## Espera decisión

1. **4b** — se puede cachear `analizar` por `(texto, sha de la declaración)` **bit a bit**, y **no lo
   hice**: lo medido es 1,7 %–13,5 % de `accumulate` y ~1,2 ms evitables por vivo. Leí la cláusula
   *"si se puede, hacelo"* un paso más allá de lo escrito, así que si delamor lo quiere igual son ~15
   líneas.
2. **3a** — la propuesta de la firma **estructural** del segmento (acepta la forma que produce
   `calibrate`, sin constante compartida), por si se prefiere otra forma.
3. **P19** — decidida (A y B); **la forma de A espera su propio texto**.
4. **El vivo** — no se corre sin orden explícita de delamor. Acordado el 5 nov: **simulación acotada
   primero** (hecha, punto 6), vivo después. Y el protocolo manual que propuso delamor —él mira la GUI,
   avisa si el canal quedó callado, Code lee el `state_dir` y dice si es cuota, `LEAVE` o cuelgue—
   queda aceptado **con su sesgo declarado**: un vivo cortado en un momento elegido por un humano no
   se compara número a número con los intentos 2 a 5, que corrieron los 1200 s completos, y el corte
   va escrito en el log.

## Anotado y no tocado

1. `services/monitor_service.py:322-324` dice *"qué entra a Δ_r NO cambia todavía"* y el código ya
   decide con el rechazo completo de período 2 (`:328-350`). Es el ejemplo que el texto 24 nombra.
2. `experiments/monitor_service.py` (8 jul 2026) **tapa** a la de `services/` si `experiments/` queda
   primero en `sys.path`. Verificado: ningún otro script de `experiments/` la importa, así que nada
   medido antes quedó afectado.
3. El intermitente `test_oda_continuo` (40 ms de reloj de pared) no falló en ninguna de las dos
   corridas del cierre.

## Lo que quedó medido y nadie decidió

- **El punto 4a ahorra el 49,7 %** del tiempo de un rebuild (55,45 → 27,92 ms): la extracción de más
  era la mitad.
- **El presente vertical cuesta 1,405 ms por evaluación en el caso de un vivo** (Δ_r se mueve en cada
  una, así que el lado de W_COCO está frío siempre), 4,840 ms en la primera evaluación de cada meseta,
  y 0,111 ms con todo cacheado. **El 3,40 % de una evaluación**, no el 0,27 % que daba la medición con
  cache caliente.
- **`D_vertical = 0` tiene dos lecturas y el panel no las separa**: "Δ es cero, nadie comprimió" y
  "la compresión no movió la órbita de ningún texto" dan el mismo 0. Es la misma forma que el
  `w_sha_match` que delamor dejó registrado como está, y que el `frac_rec = 1.0` de antes. No lo
  cambié: no es de este texto.
