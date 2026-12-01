# ESTADO — `TASK_mecanismo_v1`

*Última escritura: 14 nov 2026, 19:32 UTC / 16:32 GMT−3, por Code.*

## Dónde está

| unidad | pasos | estado |
|---|---|---|
| **unidad 1** | 1, 2, 3 | **cerrada** el 14 nov 2026, 19:32 UTC. |
| **unidad 2** | 4, 5, 6, 7 | **cerrada** el 14 nov 2026, 20:05 UTC. El paso 7 estuvo abierto veinte minutos por su fuente, y Opus la escribió (`c892e7c`). |
| **unidad 3** | 8, 9, 10 | **cerrada** el 14 nov 2026, 20:25 UTC. A1.PAUSA. |

**Las tres unidades están cerradas. Los diez pasos del plan, hechos.**

| comparación | estado |
|---|---|
| 1, 2, 3, 4 | ya estaban (13 nov) |
| **5** | paso 8 — `verificar_docstring_comportamiento.py` |
| **7** | paso 7 — `verificar_afirmaciones.py` |
| **8** | paso 2 — `verificar_version_citada.py` |
| **9** | paso 3 — `verificar_tests_sin_trackear.py` |
| **10** | paso 9 — `verificar_gate_vivos.py` + el gate |
| **12** | paso 10 — `prueba_en_frio.py` |
| 6, 11 | **siguen sin script.** La 6 (una lista escrita contra la que el código produce) no era ningún paso; la 11 (los `Pn`) se hace a mano en el ARRANQUE |
| 4 | existe, y **no corre en el mecanismo**: necesita dos árboles como argumento |

**El mecanismo corre nueve comparaciones** con un comando, en ~21 s, y deja su reporte fechado.

## La unidad 1, paso por paso

| paso | qué quedó | commit |
|---|---|---|
| **1** | `tools/mecanismo/correr.py`: corre las comparaciones que existen por *momento* (§7) y escribe `docs/indice/REPORTE_mecanismo_<ts>.md`, con oneshot. `tests/test_mecanismo_correr.py`, 16 tests. `--vivos` en `verificar_citas_por_linea.py`. | `cbe5a9b` |
| **2** | `tools/verify/verificar_version_citada.py` (comparación 8), con NEWTON medido por fecha de git. `archivos_vivos()` excluye los reportes del mecanismo. `tests/test_version_citada.py`, 12 tests. | `2ee407d` |
| **3** | `tools/verify/verificar_tests_sin_trackear.py` (comparación 9). `tests/test_tests_sin_trackear.py`, 6 tests. Hoy `tests/` da **0 SIN_TRACKEAR**, que es el criterio de cierre. | este |

**Las comparaciones que ahora corren:** 1, 2, 3, 8 y 9. **Las que faltan:** 4, 5, 6, 7, 10, 11 y 12,
cada una con su razón en el reporte del mecanismo.

## La suite al cerrar la unidad 1

`python -m pytest tests -q -rs -p no:randomly`, en serie, 73,71 s:
`1064 recolectados · 1051 passed · 0 failed · 6 NO MEDIDOS (P23) · 7 xfailed`.

## El mecanismo corrido sobre el repo

`docs/indice/REPORTE_mecanismo_20261114T193139Z.md`, momento `todas`, en `2ee407d`: las cinco
comparaciones corrieron en 13,1 s; cuatro salieron con 1 y una con 0.

## Qué espera, y de quién

- **de Opus:** `P34` (el sello del reporte lleva segundos y MECANISMO §7 dice minutos, NO BLOQUEA);
  y la T3, que es lo que destraba la unidad 2 — las filas de `fuente/objetos.toml` del paso 5 y
  `fuente/afirmaciones.toml` del paso 7.
- **de delamor:** nada de esta unidad.
- **lo que señalé y no toco:** `docs/opus/PAPER_…_v41.7_borrador_opus.md` cita
  `DECLARACION_extraccion_W_v1.md` y la más alta es la v2.

## Cómo se revierte

Todo lo de la unidad 1 es **aditivo**: tres archivos nuevos en `tools/`, tres en `tests/`, los
reportes en `docs/indice/`. Lo único que cambia algo que ya existía son dos líneas:
`archivos_vivos()` excluye `docs/indice/REPORTE_mecanismo_*` y `verificar_citas_por_linea.py` acepta
`--vivos`. Sacarlas devuelve el comportamiento anterior.

---

## Actualización — 14 nov 2026, 20:25 UTC / 17:25 GMT−3: las tres unidades cerradas

**La suite:** `1150 recolectados · 1137 passed · 0 failed · 6 NO MEDIDOS (P23) · 7 xfailed`.
**117 tests nuevos** en la TASK (16 + 12 + 6 + 18 + 15 + 3 + 15 + 15 + 17 de `w_author`… el conteo
exacto por archivo está en cada reporte de la BANDEJA).

**El mecanismo:** `docs/indice/REPORTE_mecanismo_20261114T202504Z.md`, momento `todas`:
**nueve comparaciones en 20,7 s.** Las que salen con 1 encontraron algo; la 5, la 9 y la 12 salen con 0.

**La prueba en frío** (paso 10): `docs/indice/REPORTE_frio_20261114T202518Z.md`. El mapa **corre igual
en un clon de lo trackeado**. Lo que **no** corre es el `pip install`: `pyproject.toml` declara
`build-backend = "setuptools.backends.legacy:build"`, y ese módulo **no existe** en setuptools 82.0.1.
Es `P37`, con su medición.

## Qué espera, y de quién — al cerrar la TASK

- **de Opus:** `P36` (si el clon de la prueba en frío entra al repo o no; el default declarado es que
  no entra y el reporte sí) y `P37` (el `build-backend` que no existe).
- **de delamor:** **adoptar el mecanismo**, que es lo que esta TASK deja a la vista y **no** hace
  (su condición del 13 nov: *"la fuente única se adoptará luego de que el mecanismo esté probado"*).
  Y la Fase D.
- **lo que queda fuera por la TASK:** adoptar la fuente, cambiar el PROTOCOLO/`CLAUDE.md`/CONVENTIONS
  para que el mecanismo sea obligatorio, y los dos lugares de las decisiones y las dos familias de
  ESTADO.
