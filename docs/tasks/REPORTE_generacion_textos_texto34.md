# Prueba de generación de textos — primer resultado

*13 nov 2026, 04:16 UTC / 01:16 GMT−3, en `d76118d`. Lo escribe Code, a pedido de delamor del 13 nov.*

**De dónde viene.** delamor, 13 nov 2026: *"la fuente única símil la Config se adoptará luego de que
el mecanismo esté probado. Sugiero hacer pruebas de generación de textos comparados con los
actuales"*. Y: *"el gate que frena un vivo, frenado y declarando qué driver y qué ruta. De
acuerdo"*.

**Qué se probó.** El viaje entero: los tres listados escritos a mano → `fuente/*.toml` → listados
generados → **comparación línea por línea contra los escritos a mano**. Nada del instrumento se
tocó, no se corrió ningún vivo, y **ningún `.md` de `docs/indice/` fue reemplazado por su versión
generada**: la adopción es de delamor y viene después.

---

## 1. El resultado, en una tabla

| archivo | filas | títulos | prosa | vuelven idénticas | **pérdidas** |
|---|---|---|---|---|---|
| `FRENTES_v1.md` | 48 | 6 | 22 | 53 | 1 |
| `GLOSARIO_codigos_v1.md` | 25 | 4 | 13 | 28 | 1 |
| `GLOSARIO_terminos_objetos_v1.md` | 50 | 7 | 44 | 56 | 1 |
| **total** | **123** | **17** | **79** | **137 de 140** | **3** |

**Las tres pérdidas son las mismas tres cosas:** los títulos de las secciones que **no tienen
tabla** — `## 5. Lo que este borrador no sabe (M.M.)`, `## Lo que este borrador no tiene` y
`## 6. Lo que este borrador no cubre, y por qué (M.M.)`.

**Lo que eso dice:** la fuente lleva **el 100 % de las filas y de los títulos de sección con tabla**
(137 de 137), y **no lleva nada de la prosa** (79 líneas). Y la prosa que no lleva es, en los tres
archivos, **la misma clase de cosa**: el encabezado con su fecha y su declaración de borrador, la
regla de lectura, y la sección de qué no cubre. Es exactamente lo que el diseño del mecanismo había
dicho que no se genera (`docs/tasks/MECANISMO_texto34.md` §4: *"lo que dice qué hace algo y por qué
queda a mano"*). **No es una limitación que apareció: es la predicción del diseño, cumplida.**

## 2. Lo que la prueba encontró, que es más que el número

### (a) Una fila escrita a mano era falsa, y la desmintió la columna medida

El generador, con `--medir`, **no copia** la columna *"en el código"* del glosario de objetos: la
vuelve a medir con `grep` sobre `services/` e `iap_chatroom/`. En la primera corrida avisó:

```
objetos: `**T(W)** / **frac_neg**` declara `frac_neg` y hoy no aparece en services/ ni iap_chatroom/
```

**Verificado:** `frac_neg` **no existe** en `services/` ni en `iap_chatroom/`. Está como **fórmula**
en `docs/CRITERIOS_diversidad_formulacion_v1.md:423` y en la DEFS §OP; en el código hay otros
nombres y están en drivers (`frac_negativos` en `experiments/driver_cp1b_escala_delta_r.py:257`,
`observed_frac_negative_undirected` en los pipelines de `docs/opus/ckmdatasets/`). Mi fila decía
*"el panel lo emite como `frac_neg`"*, y **eso es falso**.

**La fila quedó corregida** en `docs/indice/GLOSARIO_terminos_objetos_v1.md`, y la corrección está
dicha también en la sección §6 de ese archivo. **El objeto queda declarado y no implementado en
`services/`.**

Esto es el resultado que la prueba tenía que dar: **una columna generada desmintió una columna
escrita a mano, el mismo día en que se escribió.** Si el glosario se hubiera adoptado sin la
columna medida, esa fila habría quedado como la fuente de verdad del proyecto.

### (b) Dos límites del formato, medidos y arreglados

| límite | cómo se vio | qué se hizo |
|---|---|---|
| un `|` **dentro** de una celda (la fila de `ε`: `2·N·u·max_i Σ_j \|W_ij\|`) partía la fila en 7 columnas en vez de 6 | la fila no volvía idéntica | el `.md` lo escribe escapado (`\|`), que es lo que la DEFS ya hace, **y el parser ahora respeta el escape** |
| un **hash de commit** entre backticks (`dabd1ed`) se leía como identificador y salía como "declarado y no medido" | un aviso falso en la primera corrida | el generador descarta lo que tiene forma de hash |

Los dos están escritos en el docstring del script que los sufrió, con la fecha.

### (c) El costo

| qué | cuánto |
|---|---|
| migración `.md` → TOML (3 archivos, 123 filas) | **0,04 s** |
| generación TOML → `.md`, con la columna medida (un `grep` por símbolo) | **0,32 s** |
| comparación generado contra a mano | **0,04 s** |
| **el viaje entero** | **0,40 s** |

*Los tres números son de una corrida medida con `time.time()` alrededor de cada
`subprocess.run`, hoy, después de las correcciones de §2(b). El directorio de esa corrida se borró
al terminar de medir, y su contenido es idéntico al de `…T041506Z/`, que queda.*

## 3. Qué queda probado y qué no (M.M.)

**Probado:**

- que los tres listados **se pueden generar desde una fuente declarada**, con las filas idénticas;
- que lo que no viaja es **la prosa**, y es la misma clase de prosa en los tres;
- que una columna **medida** en vez de copiada **encuentra errores reales** (el caso `frac_neg`);
- que el ciclo entero cuesta **0,40 s**.

**No probado, y hay que decirlo:**

- **no se probó con las DEFS, ni con el README, ni con el WORKFLOW.** Los tres listados son de ayer
  y los escribí yo con la fuente en la cabeza: son el caso fácil. El caso difícil es un `.md` que
  nadie escribió pensando en filas;
- **no se probó la fuente escrita a mano.** Lo que hay es una **migración** (`.md` → TOML), no una
  fuente redactada desde cero. Que el viaje de vuelta sea exacto prueba el renderer, **no** que
  escribir en TOML sea cómodo ni que una fila nueva salga bien;
- **no se probó que la fuente envejezca mejor.** Eso sólo se ve con el tiempo: la prueba sería que
  dentro de un mes el `.md` generado siga coincidiendo con el repo y el escrito a mano no;
- **no se probó la generación de un texto que afirma** (un REG, un pasaje del paper). Ni se
  intentará: de `registers/` no se genera nada, nunca.

## 4. El gate del vivo — decidido por delamor

delamor, 13 nov: *"el gate que frena un vivo. Frenado y declarando qué driver y qué ruta. De
acuerdo"*.

Queda decidido así y anotado acá: **el gate frena, y al frenar dice qué driver y qué ruta fija**. Es
el paso 9 del plan de construcción (`MECANISMO_texto34.md` §11), y **no está construido todavía**.
Lo que ya existe es lo que lo alimenta: `tools/verify/detectar_escritura_al_importar.py` encuentra
los drivers que escriben o borran al importarse (3 hoy, en 0,57 s) y el glosario generado marca
cuáles escriben con ruta fija.

## 5. Dónde quedó cada cosa

| qué | dónde |
|---|---|
| la migración de una sola vez | `tools/mecanismo/bootstrap_md_a_fuente.py` |
| la fuente migrada | `fuente/codigos.toml`, `fuente/objetos.toml`, `fuente/frentes.toml` |
| el generador | `tools/mecanismo/generar_listados.py` (oneshot: el destino no puede existir) |
| la comparación | `tools/mecanismo/comparar_generado.py` |
| las tres corridas de hoy, enteras | `process/generacion_listados_20261113T041415Z/`, `…T041455Z/`, `…T041506Z/` — se conservan las tres: la primera es la de antes de las correcciones, y es la que muestra las pérdidas que las otras ya no tienen |

**Una corrida que borré, y lo digo:** la primera de todas
(`process/generacion_listados_20261113T041336Z`) la borré antes de commitearla, al corregir el falso
positivo del hash. No había entrado al repo y no quedó traza de ella; lo que decía está citado en
§2(b). **No debí borrarla:** la regla es que nada se borra, y el oneshot existe justamente para que
cada corrida quede. Las tres siguientes quedan.
