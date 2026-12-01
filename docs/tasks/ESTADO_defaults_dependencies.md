# ESTADO — TASK_defaults_dependencies_v1

*Lo escribe Code. Última escritura: 18 nov 2026, 20:14 UTC / 17:14 GMT−3.*

## Último cerrado

**Unidades 1 y 1b, juntas** (texto 43), con su paso (0). Commit: ver `BANDEJA_code.md`, entrada
del 18 nov 20:14 UTC. Reporte: `docs/tasks/REPORT_defaults_dependencies_v1.md`.

- Paso (0): 4 tensiones declaradas, ninguna bloqueante.
- Unidad 1: 35 filas (18 de (a), 17 de (b)); 12 dependientes, 11 fijos, 5 "no sé", 6 sin fuente.
- `n_runs`: medido en el Codespace (3 scripts, ~10 s), traza en
  `process/defaults_dependencies_probe_20261118/`.
- Unidad 1b: 3 tablas; 25 filas en la tabla 1, **2 reglas no alineadas**, más una desalineación de
  baselines **medida** en 18 de 23 ciclos de tres vivos, con el mecanismo confirmado 23/23.

**No se tocó ningún valor, ni código, ni tests.** Es sondeo.

## Qué espera, y de quién

**A1.PAUSA, de delamor** (vía Opus). Lo que la dispara: la premisa de la unidad 1b —que en el
rebuild los dos W_eff valen Wᵢ— **no se sostiene como está escrita**. De qué se divide `D_ckm` es
E3, así que no lo decido.

Dos cosas más que quedan a la espera, no bloqueantes:
- la unidad 2 (la forma de cada dependencia) no se abrió: va después del OK;
- la divergencia de `D_max` como cota sigue escrita en 5 lugares (§4 del reporte). No la corregí,
  por orden del texto 43.

## Pendientes de trabajo que arrastro, de antes de esta TASK

- **P38** (Opus, 15 nov): el texto exacto que arma el gate de `autonomous_device.py`.
- El **comando de verificación de los disparos de COCO** sobre la traza de cualquier vivo
  (Opus, 17 nov 02:05 UTC), y que la GUI de seguimiento lo muestre.
- `tests/test_version_citada.py:96` falla porque tiene clavado `v41.7` y ya existe el paper v41.8.

---

## Corrección — 18 nov 2026, 20:22 UTC / 17:22 GMT−3 (A3, por delamor)

**La A1.PAUSA perdió su base.** delamor: *"es CORRECTO no son los mismos insumos para monitor que
para coco. los Weff no son iguales. No deben serlo. no es Weff lo que se iguala"* — *"es W, la
construida, la del rebuild"*.

- Lo que reporté como desalineación de baselines **no lo es**: son los baselines de dos
  representaciones distintas, y difieren por diseño. Clasificarlo como E3 fue error mío.
- **Lo que se alinea es W**, y co-alinea: `w_matches` (`monitor_service.py:886`) da **True en 209 de
  209 evaluaciones** de los tres vivos, incluidas todas las de rebuild.
- Sobrevive sólo un hecho sobre el **momento**: COCO toma su baseline en el instante del rebuild,
  Monitor una evaluación después. No lo clasifico.
- **No hay nada de E3 abierto por este reporte.** Lo que espera es el OK para la unidad 2, y nada más.

Detalle en la sección CORRECCIÓN de `REPORT_defaults_dependencies_v1.md`.

---

## Corrección 2 — 18 nov 2026, 20:28 UTC / 17:28 GMT−3 (delamor)

**Vuelve a haber una A1.PAUSA con base, y es E3.** delamor: *"el baseline de Monitor es W construida
y delta pares vacío, se vacía en el rebuild"*. Ése es el criterio; la igualdad de los dos baselines
era consecuencia, no criterio.

- **Medido: el código no lo cumple en 18 de 23 ciclos.** El vaciado ocurre en el rebuild, pero los
  expulsados del texto en curso entran a Δ_r **antes** de que `_D_ckm` fije `_A0`. Los 5 ciclos que
  quedaron sobre W sola fue porque ese texto no expulsó pares.
- Mecanismo: Monitor fija su baseline perezoso, COCO eager. La asimetría es el mecanismo entero.
- **No se corrigió el código** (orden explícita de delamor, 20:28 UTC). Cero cambios en `services/`,
  `iap_chatroom/`, `tests/`, verificado con `git diff` sobre toda la sesión.

**Espera:** la decisión de delamor sobre el baseline de Monitor (E3), y el OK para la unidad 2.

---

## Corrección 3 — 18 nov 2026, 20:32 UTC / 17:32 GMT−3 (delamor: "lo que yo digo no es una definición")

**Retiro el marco de las dos correcciones anteriores**: no hay "criterio" ni "divergencia código vs
criterio", y retiro también la propuesta de implementación que había escrito. Queda sólo lo medido y
lo leído, con fecha. Lo que no se movió en ningún turno son las mediciones.

- **No hay decisión sobre el baseline de Monitor** en DECISIONES, decisiones_en_el_acto, BANDEJA_opus,
  la BANDEJA histórica ni `registers/`. Hay una lectura de Opus del 10 oct marcada "no decidida", y
  el código declara que el baseline es lo único sin unificar.
- **Ya estaba medido antes del 9 nov** (BANDEJA histórica, 41 de 41 filas). Lo de hoy es réplica.
- Las dos observaciones de delamor quedan medidas: "coinciden en t(0)" (tres lecturas, 1/3, 5/23, o
  no comparable) y "divergen comprima o no comprima" (se sostiene: 86/106 y 58/61 con 0
  compresiones; la compresión agrega una segunda fuente).

**No espera ninguna decisión mía ni propongo nada.** Lo que espera es la lectura de delamor, si la
quiere hacer, y el OK para la unidad 2.

---

## Corrección 4 — 18 nov 2026, 20:38 UTC / 17:38 GMT−3 (el paper)

Leí el PAPER v41.8 por pedido de delamor. **El engine único está en §4.2.3 y los dos baselines en
§4.3.1, con su cuenta (24 de 27).** Lo que reporté como hallazgo ya estaba escrito.

- **Verificado:** una sola definición de cada función del engine en el camino vivo, y las dos
  puertas (Monitor por `count_attractors`, COCO por `basin_counts`) dan el mismo número, 18/18.
- **Reparo del paper aplicado:** la diferencia hay que compararla contra la dispersión **de la
  diferencia**, medida sobre la W real: 5,2–7,9 % (16 nov) y 1,1–2,7 % (17 y 18). Clasificadas:
  **6 superan 2 sd, 4 ambiguas, 8 dentro del muestreo, 5 nulas.** La cuenta "18 de 23" no se
  informa sola.
- **W se cuelga en CorpusService primero:** 5/12/7 colgadas contra 5/11/7 evaluadas; en el vivo del
  17 una quedó sin evaluar nunca.
- El panel no lleva la `seed` de COCO: por eso el paper deja abierto si las dos comparten semilla.

**No espera ninguna decisión mía.** Lo que espera es el OK para la unidad 2.

---

## Unidad 2 — cerrada el 18 nov 2026, 20:53 UTC / 17:53 GMT−3

`docs/tasks/REPORT_defaults_dependencies_unidad2_v1.md`. **Nada implementado; cero cambios en
`services/`, `iap_chatroom/` y `tests/`.**

- **Corrección de delamor incorporada:** son **dos defaults distintos** (`valor_de_arranque` fijo y
  `default_por_W` dependiente). El inventario de la unidad 1 pasa de 35 a **37 filas**: 12
  dependientes, 13 fijos, 5 «no sé», 6 sin fuente.
- **Forma cerrada nueva: `n_runs`**, demostrada (delta method) y verificada contra lo ya medido.
  `sd·√n` es constante de W y `2^N` no aparece.
- `BASIN_DISTANCE_CADA`: forma medida, reproducida (67 ms / 235 ms). `MIN_TEXTS_FIRST_W`: forma
  medida que falta, con la medición nombrada. 13 declarados fijos con su razón. 5 «no sé» fijos con
  su razón y su medición nombrada.
- **CORRECCIÓN 5:** retiré todos los conteos que cruzaban vivos. Los vivos son series de testing del
  instrumento, no réplicas: hay LLMs de verdad y entre ellos hay **6 commits** al instrumento. El
  paper lo declara en §4.2.4.

**Espera:** nada mío. Las dos unidades de sondeo están cerradas.
