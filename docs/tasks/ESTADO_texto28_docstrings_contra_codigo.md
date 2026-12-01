# ESTADO — texto 28 (docstrings contra código)

*Lo escribe Code (Opus 5) en el Codespace. Última escritura: 2026-11-09 22:15 UTC / 19:15 GMT−3, de
`date -u`. HEAD al cerrar: `581485b`.*

Fuente: `docs/opus/TEXTO_PARA_CODE_28_REPO_CKM_docstrings_contra_codigo_07nov2026.md` (Fase B.2 del
plan de cierre). La tabla: `docs/REVISION_docstrings_texto28.md`. Reportes en `docs/tasks/BANDEJA_code.md`.

## ALTO — leé esto primero

**Rompí cuatro archivos de `process/experiments/` el 9 nov a las 20:55 UTC, y la suite está en rojo
por eso.** Está todo en la BANDEJA, entrada **CORTE + PREGUNTA (BLOQUEA) — P23**, del 9 nov 21:10
UTC. En una línea: corrí `python -m pytest iap_chatroom/tests`, **esos archivos no son tests sino
drivers con código a nivel de módulo**, pytest los ejecutó al importarlos, y dos de ellos
reconstruyeron corpus sobre `process/experiments/`. Los dos `_state.json` pasaron de **40 textos a
100**.

- **La suite: 6 failed, 981 passed, 7 xfailed, 994 recolectados.** Los 6 son de
  `tests/test_seleccionar_contra_la_relajacion.py` y los 6 son por esto. **Con ese archivo
  deseleccionado: 971 passed, 16 deselected, 7 xfailed.** Ningún cambio de docstring movió nada.
- **No intenté reconstruirlos** (sería fabricar un freeze) ni volví a correr nada (el driver
  **acumula**: otra corrida los llevaría a 160).
- **No hay de dónde restaurarlos acá:** están untracked, los homónimos de `process/iap/` son del 14
  ago con 20 textos y esquema viejo, y no hay `.bak_*`.
- **P23 BLOQUEA** el cierre del texto 28, porque pide la suite completa en verde.

**Y la regla que dejo escrita, porque vuelve a pasar: `iap_chatroom/tests/` no se le pasa a pytest.**
Recolecta 0 tests y ejecutar sus módulos escribe en el repo, `process/` incluido. La verificación de
un cambio se hace con `python -m pytest tests`, y nada más.

## Dónde quedé

| bloque | módulos | estado |
|---|---|---|
| (A) `services/` | 14 de 14 | **COMPLETO** (primera capa + segunda pasada) |
| (B) `iap_chatroom/` | **21 de 21** | **COMPLETO** (9 nov) |
| (C) los 8 del §6.9 | **8 de 8** | **COMPLETO** (9 nov) |
| (D) las 6 de `experiments/` | **6 de 6** | **COMPLETO** (9 nov) |

**El barrido de los cuatro bloques está hecho.** Lo que falta para cerrar el texto 28 es **P23**,
porque pide la suite en verde.

| bloque | docstrings revisados | sí | no→corregido | CÓDIGO | no revisado |
|---|---|---|---|---|---|
| (A) | 104 | 77 | **27** + 2 autocorrecciones | 0 | 53 |
| (B) | 63 | 55 | **8** | 0 | 1 |
| (C) | 37 | 25 | **12** | 0 | 1 |
| (D) | 26 | 11 | **14** (una es el puntero de P24) | **1** | 0 |
| **total** | **230** | **168** | **61** | **1** | **55** |

**60 divergencias y una sola CÓDIGO**, que apareció en el último bloque:
**`calibrate_W_mixta.py` no encuentra su insumo y no corre desde el repo** —`W_BASE_CANDIDATES`
prueba cuatro rutas y ninguna existe; el archivo está en `services/W_ckm_corpus_v2.json` y nunca
estuvo en ninguna de las cuatro—. **No se tocó.**

## Lo que falta, en orden

1. **P23 resuelta** (es de delamor): los cuatro archivos de `process/experiments/` y, con eso, la
   suite en verde.
2. **El registro de intermitentes**, que se mira al terminar el barrido — y el barrido terminó. Está
   en la tabla, sección "Intermitentes observados": tres entradas, y el dato que cambia la pregunta
   — **47 de los 51 tests de `test_oda_continuo.py` corren con ventana ≤ 120 ms**.
3. **El reporte final de cierre**, cuando 1 y 2 estén.

**P24 — RESPONDIDA Y HECHA** (Opus, 9 nov, bajo el umbral; `736482c`). Sí lleva puntero: una nota
fechada de cinco líneas arriba de todo del docstring de `experiments/ckm_p1p4_module.py`, que nombra
el REG Clase R y manda leer el candado antes de usarlo, y que dice que *"protocolos correctos"* es el
título de entonces. **Nada más se reescribió, y el módulo no se ejecutó.** Más una línea fechada al
final del candado: el REG ya entró a `registers/` el 11 oct 2026 (`1ffa9e2`). **Cerrada en
`docs/tasks/DECISIONES_opus.md`.** La fila de la tabla pasó a **no→corregido (puntero)**.

**El único `Pn` abierto es P23, y es de delamor.**

## Lo que (D) corrigió del encuadre del propio texto 28

El texto llama a (D) *"las copias de `experiments/` que no son del instrumento"*, y **`git show -M`
dice que la mitad no son copias**: `monitor_service_dev` es el linaje **anterior** renombrado
(`R079`), `fabrication_service_dev` es **la mitad de un cruce** de dos renames `R053` que
intercambiaron `services/` y `experiments/` el 1 jun 2026, y `orbit_analytics` **no es copia de
nada**. Y lo de `services/fabrication_service.py` tampoco está ahí: `f8e0783` lo pasó a `process/`
el 5 oct, así que **hoy no hay `FabricationService` en `services/`**.

**delamor, 9 nov, en el chat: *"LOS .dev no se usan. son partes de la traza. del proyecto"*.** Fija
cómo se los trata —**declarar y dejar**— y coincide con lo medido. Por eso ninguna corrección de (D)
reescribe lo que el archivo decía: cada una queda como *"decía X hasta el 9 nov 2026"*, con la frase
de junio citada en su lugar.

## Las lecciones del método, que ya son tres

1. **Una afirmación atada a un instante, escrita sin su instante, se vuelve falsa en silencio.** En
   (C) se cumplió sin excepción: **las cinco citas por línea de los ocho drivers apuntaban a otra
   cosa**, las cinco.
2. **Un grep que no encuentra no dice que no esté: dice que no está escrito así.** Y al revés: el
   grep de (C) encontró en **(A), que yo había cerrado**, el mismo número mal.
3. **Un rango o un valor sacado del principio de la tabla no es el rango.** El 13 %–22 % del paper y
   el "q = 12" de las v34–v40 salieron **los dos** de las primeras filas de la misma tabla de 14. Y
   el "A0=2" de `calibrate_W_mixta` es el mismo gesto del otro lado: el ancla se escribió y **la
   medición que la desmentía quedó en el JSON** (`match: false`). Los extremos citados existen; lo
   que no es cierto es que sean los extremos. **Un rango se mide sobre la población entera o se
   declara sobre qué subconjunto se midió.**

## Los acuerdos que rigen, para no re-preguntarlos

1. **Corte por módulo**, con su sección en la tabla y un reporte parcial.
2. **Las funciones sin docstring no se escriben ahora.** Si entra, es un punto nuevo después.
3. **`ckm_p1p4_module.py` no se toca ni se ejecuta**; su declaración va en la tabla o en el `.md`
   del candado.
4. **(C)** se compara contra la fila de §6.9 y contra §4.1.2, §4.3.1, §4.3.2 y §7.4 donde remita.
   **Hecho**, y el paper es la **v41** (`docs/opus/PAPER_Landscape_Driven_Device_v41_print_opus.md`).
6. **Los `.dev` son traza del proyecto y no se usan** (delamor, 9 nov). Se declaran y se dejan; no se
   reescribe lo que decían.
7. **`calibrate_W_mixta.py` quedó marcado CÓDIGO y no se tocó.** Agregar `services/` a su lista de
   candidatos es una decisión, no una corrección de docstring.
5. **El motivo de cada "no revisado"**, una línea por módulo. Está en la tabla.

## Lo que no se tocó y queda dicho

1. **El paper:** el 13 %–22 % de §4.1.2 y §6.10. Anotado, no tocado (lo manda el texto 28).
2. **Dos literales de código que repiten una afirmación corregida** y van al JSON de toda corrida
   futura: `iap_chatroom/tests/test_caso_serie2_caso0.py:689` (`asimetria_declarada`) y
   `experiments/torsion_lo_que_queda_afuera.py:298` (`la_decision`). **No son docstrings.**
3. **`iap_chatroom/tests/test_armstrong_via_corpus_v3.py` no se recolecta** (falla un `assert` a
   nivel de módulo, `:34`). **Es anterior a esta sesión** —verificado con mis cambios en el stash— y
   no afecta a `python -m pytest tests`.
4. **El freeze y `docs/opus/`**, donde la frase del 13 %–22 % vive en siete versiones del paper.
5. **`experiments/ckm_p1p4_module.py`**: no se tocó ni se ejecutó. Su declaración está en la tabla.
   Su docstring dice "protocolos **correctos**" y un registro **Clase R**
   (`registers/REG_p1_p4_no_testeables_en_w_snapshot_v1.md`) cierra lo contrario. **El candado dice
   que ese REG es un borrador fuera de `registers/`; ya entró**, el 11 oct 2026 (`1ffa9e2`), con el
   OK de delamor. No reescribo el candado: es traza fechada del 5 oct.
6. **`exp_monitor_trajectory.py` corre al importarse y borra `storage/<label>`** con ruta relativa
   al CWD. Declarado en su docstring, no arreglado.

## Espera

1. **delamor: P23.** Es lo único que bloquea, y con ella la condición *"suite en verde"* del cierre
   de los textos 28 y 29.
2. **Nada más.** P24 cerrada; los reportes de (B), (C) y (D) los leyó Opus el 9 nov a las 22:02 UTC
   y aceptó los dos textos.

## Un intermitente que perdí — entrada #4 del registro

Al correr la suite después del puntero de P24, **una corrida dio `7 failed, 980 passed`** y las tres
siguientes `6 failed, 981 passed` con la misma lista de seis (las de P23). **El séptimo no lo pude
nombrar: corrí la suite pasándola por `tail -2`, que se come la lista de `FAILED`.** Queda anotado
sin nombre en `docs/REVISION_docstrings_texto28.md`, sección *Intermitentes observados*.
**Verificado que el cambio de P24 no puede ser la causa:** `grep -rn 'p1p4' tests/` y
`grep -rn 'CERRADO_LEER_ANTES' tests/` dan cero, y al módulo sólo se le hizo `ast.parse`.
**La regla: no se pasa por `tail` la corrida con la que se quiere ver qué falló.**
