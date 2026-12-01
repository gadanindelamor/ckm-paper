# El mecanismo — diseño, sin construir

*13 nov 2026, 04:01 UTC / 01:01 GMT−3, en `fc23f3f`. Punto (3) del texto 34 (el (4) del texto 30 v2). Lo escribe Code.*
*El texto 30 v2 nombraba `docs/tasks/MECANISMO_texto30.md`; el pedido llegó como texto 34 y el
archivo lleva ese número. Es el mismo diseño.*

**Qué es este archivo.** El diseño entero del mecanismo, **sin construirlo**: el texto 34 pide
diseñarlo y mirar su costo antes de escribirlo. Lo único que ya está construido son los cuatro
scripts del (1), que entraron porque guardarlos es aditivo y porque sin ellos no había con qué medir
el costo.

**Qué no es.** No es una decisión. La fuente única cambia dónde se escriben las cosas, y eso es de
delamor (`E1`, y la §9 del WORKFLOW lo tiene abierto desde el 10 nov).

---

## PARTE I — CONTRASTAR

### 1. El mecanismo propuesto, parte por parte, contra lo que hay

El mecanismo propuesto (texto 30 v2, Opus y delamor, 10 nov) tiene seis partes. Esto es qué existe
hoy como asset, medido, y qué falta.

| parte del mecanismo propuesto | estado | qué hay, medido hoy |
|---|---|---|
| **Una sola fuente**, que declara qué existe y de ahí se genera lo fáctico | **falta entera** | lo único generado hoy es `docs/indice/GLOSARIO_scripts_py_v1.md` (del repo, no de una fuente declarada). Todo lo demás está escrito a mano en 5 lugares distintos |
| **Comparaciones que muestran y se detienen** | **a medias: 4 de 12** | `tools/verify/` tiene 4, con control plantado y código de salida. Las otras 8 están en la tabla 3 |
| **A mano, lo que dice qué hace algo y por qué** | **existe y funciona** | los docstrings del repo; el barrido del texto 28 lo hizo a mano y encontró cosas que ningún script encuentra |
| **El mecanismo es un instrumento, y se le hace lo mismo** (ancla, M.M., NEWTON) | **a medias** | los 4 scripts tienen su control plantado y su "qué no compara". Lo que **no** existe es el reporte fechado: hoy el resultado vive en el chat y en la BANDEJA, no en un archivo que se agregue |
| **Nada se borra; ninguna corrida pisa un estado sin preservarlo** | **existe, y no cubre todo** | `iap_chatroom/run_dir.py` (oneshot, 11 nov) y `preservar_estado()`. Pero `detectar_escritura_al_importar.py` midió hoy **3 archivos que escriben o borran al importarse**, y el glosario generado marca **cuáles escriben con ruta fija**: esos dos números son la cobertura que falta |
| **Lo que se revisa periódicamente es sólo el mecanismo** | **falta** | no hay periodicidad escrita en ninguna parte |

### 2. Qué está repetido, qué hace dos cosas, y qué asset no encaja

**Repetido (unificar):**

- **los locks.** Mi `find .git -name '*.lock'` del arranque y el `for l in $(find .git …); do mv …`
  de Opus (`ASSETS_opus_v1.md`) son **dos líneas para una sola necesidad**, cada una viviendo en la
  memoria de una sesión distinta. Van al mecanismo, una vez, con el renombre (no el borrado) que el
  PROTOCOLO §9.1.3 ya decidió.
- **la hora en UTC y GMT−3:** la misma línea está en los dos relevamientos. Una función del
  mecanismo, y se termina.
- **`keepalive.sh` está dos veces** (`tools/` y `scripts/`). Ya está reportado y no se borra nada:
  va como candidato a abandono en `docs/indice/FRENTES_v1.md`.
- **la cuenta de `.py`, de REG, de tests:** cada reporte la rehace con su propio comando. Es una
  fila del listado generado, no un comando que cada uno recuerda.

**Hace dos cosas (separar):**

- **`verificar_rutas_en_md.py` hace dos:** verifica rutas **y** decide qué `.md` está vigente
  (`archivos_vivos()`, por la regla de la versión más alta). Lo segundo es de la fuente única, no de
  este script: hoy está adentro porque no hay fuente. **Cuando la fuente exista, ese método sale.**
- **el `.md` de cada ESTADO** es a la vez estado de trabajo y traza histórica. Es la divergencia 6
  de Fable, abierta y de delamor (WORKFLOW §9.2).

**Lo que no encaja en el mecanismo, y queda a mano:**

- **la edición con `assert s.count(viejo) == 1`** (Opus, y yo hoy) **sí encaja, y es lo más
  parecido al mecanismo que ya existe**: es un control positivo escondido en una línea de bash — si
  el ancla no está exactamente una vez, no escribe nada. Hoy me frenó dos ediciones mal ancladas.
  Va al mecanismo como herramienta de edición declarada.
- **el permisado de `.claude/`** no encaja: cambia con el entorno, no con el proyecto.
- **`correr_caso0.sh`** no encaja: es del caso 0, y el mecanismo no corre vivos.

### 3. El balance de las referencias por línea

El texto 30 v2 lo pide explícitamente, y hoy tengo el número: **45 citas `archivo:línea` en los
`.md` vivos, y 2 vencidas** (las dos de la DEFS, que la v21 heredó). Las dos **se recuperan por el
nombre que llevan al lado**, que es la mitigación que CONVENTIONS ya prescribe.

**Balance:** la cita por línea **no se prohíbe y no se mantiene a mano.** Se le pone el nombre al
lado (ya es regla) y el mecanismo la verifica en cada corrida: el costo de mantenerla es **0,67 s**
y el costo de no verificarla es que una cita de doce días apunte a otra cosa, que ya pasó dos veces.
Generar la línea en la corrida —la otra opción del texto 30 v2— cuesta más de lo que ahorra, porque
el `.md` lo escribe una persona y no una corrida.

---

## PARTE II — EL MECANISMO

### 4. La fuente única: qué declara, y sobre todo qué NO declara

**El principio que ordena todo el diseño:** la fuente declara **sólo lo que el repo no puede saber
de sí mismo**. Todo lo demás se **mide**. Una fuente que repitiera lo medible sería una quinta copia
que envejece, que es el problema que vino a resolver.

| lo que el repo **sí** sabe de sí mismo (se mide, no se declara) | con qué |
|---|---|
| qué archivos existen, y desde cuándo | `git ls-files`, `git log --diff-filter=A` |
| qué `.py` escribe, qué borra, qué corre al importarse, con ruta fija o por `state_dir` | el AST (ya hecho) |
| quién importa a quién | el AST |
| cuántas líneas, cuántos tests, cuántos REG | `wc`, pytest, `ls` |
| qué versión es la más alta de una familia | el nombre del archivo |
| qué dice un docstring, y en qué línea está un símbolo | el archivo |
| el sha256 de cualquier cosa | el contenido |

| lo que **no** puede saber (se declara en la fuente) | ejemplo |
|---|---|
| **el estado de una decisión** | "P16: decidido el 27 oct"; "el rótulo `OPERADOR_STOP_COCO`: abierto" |
| **de quién espera un frente** | delamor / Opus / Code / un device |
| **qué objeto nombra un rótulo, y desde cuándo** | las siete W; los tres Δ_r; "thermostat" es el nombre anterior |
| **qué afirmación de un `.md` o del paper es verificable, y con qué comando** | "§4.3.1: F(20) = 2,612244" → el comando que lo recalcula |
| **qué es traza y qué es vigente** | `process/` es traza; la DEFS v20 es traza de la v21 |
| **por qué algo está donde está** | el campo que no se genera nunca |

**Formato:** TOML, leído con `tomllib` (está en la stdlib de Python 3.11+; **cero dependencias
nuevas**, y lo verifiqué: el Codespace corre 3.12). Un archivo por familia, en `fuente/`:

```
fuente/frentes.toml      id, frase, duenio, desde, estado, fuente = "ruta#seccion"
fuente/objetos.toml      id, frase, defs_seccion, simbolo_codigo?, estado, desde
fuente/codigos.toml      clave, frase, se_amplia_en, homonimos?
fuente/lugares.toml      lugar, escritor_unico, que_lleva       (la tabla §4 del WORKFLOW)
fuente/afirmaciones.toml afirmacion, donde, comando, esperado   (el mapa de la Fase D)
fuente/traza.toml        qué es traza y por qué (process/, versiones viejas, freezes)
```

**Quién la escribe.** Un lugar, un escritor, como todo lo demás (delamor, 27 oct: *"Es DONDE. Ese es
el candado"*): `frentes` y `afirmaciones` las escribe **Opus**, porque son decisiones y
afirmaciones; `objetos`, `codigos` y `lugares`, **Opus también**, con Code proponiendo filas en la
BANDEJA; `traza`, **delamor** (es `E2`: decide qué es irreversible). **Code no escribe la fuente:
la lee, la compara con el repo y reporta.** Si Code pudiera escribirla, el mecanismo podría
"arreglar" una divergencia cambiando la declaración, que es exactamente lo que no tiene que poder
hacer.

**Qué se genera de ella** (y deja de escribirse a mano):

| se genera | de qué | hoy |
|---|---|---|
| `docs/indice/FRENTES_v1.md` | `frentes.toml` + lo medido (fechas, commits) | a mano |
| `docs/indice/GLOSARIO_codigos_v1.md` | `codigos.toml` | a mano |
| `docs/indice/GLOSARIO_terminos_objetos_v1.md` | `objetos.toml` + el `grep` de cada símbolo | a mano |
| `docs/indice/GLOSARIO_scripts_py_v1.md` | el repo | **ya generado** |
| la tabla de lugares del **WORKFLOW §4** | `lugares.toml` | a mano |
| los conteos y las listas de archivos del **README** y del **CHANGELOG** | el repo | a mano |
| la columna "dónde se define (código y función)" de **DEFS §OP** | el `grep` de cada símbolo | a mano |
| el **CHANGELOG** de cada versión | `git log` + los archivos nombrados en cada commit | a mano |

**Qué NO se genera, y por qué** (el texto 34 lo pregunta derecho):

- **de las DEFS, nada más que esa columna.** La definición, la fórmula, la derivación y el matiz son
  lo que dice **qué es** algo: es el material, no el índice. Generarlo sería generar el modelo.
- **del WORKFLOW, nada más que la tabla de lugares.** El resto dice **cómo** se trabaja y **por
  qué**: es la lectura de delamor.
- **de los docstrings, nada.** Un docstring dice qué hace una función y por qué; ahí el desfase con
  el código **es la señal**, y si se generara se perdería la señal. Lo único generable sería la
  fecha, y no vale la pena.
- **del README, sólo las listas y los conteos.** La explicación, no.
- **del paper, nada.** Lo que el mecanismo hace con el paper es **verificar** lo que el paper
  declara verificable (tabla 3, comparación 7), no escribirlo.
- **de `registers/`, nada. Nunca.** Clase R.

### 5. Las comparaciones

Cada una: qué compara · contra qué · cuándo corre · qué hace al encontrar · su divergencia
plantada. **Todas muestran y se detienen** (I5): ninguna corrige. **Todas salen con 1 si encuentran
algo**, para poder encadenarlas.

| # | compara | contra | cuándo | divergencia plantada | estado |
|---|---|---|---|---|---|
| 1 | las rutas que un `.md` cita | `git ls-files` + filesystem | antes de cada push; **criterio de cierre de la Fase C** | un `.md` con una ruta que no existe | **hecha** (`verificar_rutas_en_md.py`) |
| 2 | cada cita `archivo.py:N` con su nombre al lado | el archivo de hoy | ídem | una cita con un nombre que no está | **hecha** |
| 3 | qué `.py` escribe, borra o corre al importarse | el AST a nivel de módulo | antes de ampliar `testpaths`; antes de un vivo | un `.py` que escribe al importarse, y otro que escribe dentro de un `def` | **hecha** |
| 4 | dos árboles, ruta por ruta | sha256 | antes del tag; contra cada freeze de `process/` | un byte cambiado en una copia | **hecha** |
| 5 | lo que un docstring **afirma del comportamiento** ("devuelve None", "no toca X") | el código | cuando se toca un `.py` | un docstring que dice "devuelve None" en una función que siempre devuelve algo | **falta**. Es el instrumento del texto 28, el que más falsos positivos dio (11 de 20 en rutas; el `None` de un **parámetro** contado como retorno) |
| 6 | una **lista escrita** en un `.md` | la lista real que el código produce | antes de cada push | una entrada de más en la lista escrita | **falta** (el caso `ARCHIVOS_DE_ESTADO`) |
| 7 | **lo que el paper cita como verificable** (un número, un identificador, una ruta) | el código o el JSON de donde sale | antes de cada versión del paper | un número cambiado en el `.md` | **falta**. El caso que lo pide: la v41.5 §3.5 citaba `_rejected_pairs`, que **dejó de ser lo que entra a Δ_r el 8 oct**. Necesita `afirmaciones.toml` |
| 8 | la **versión citada** de un documento | el archivo de número más alto de su familia | antes de cada push | una cita a una versión anterior | **falta**. Lo encontré hoy: **el WORKFLOW §7 apunta al paper v41.4 y la vigente es la v41.5** |
| 9 | qué test **lee un archivo que no está trackeado** | `git ls-files` | antes de cada push | un test que lee un archivo sin trackear | **falta**. Es el patrón de P23 del otro lado: no el que escribe, el que depende |
| 10 | los `.py` que escriben con **ruta fija** | la lista de drivers habilitados a correr | antes de un vivo | un driver con ruta fija marcado como habilitado | **falta**; la columna ya la genera el glosario |
| 11 | un `Pn` de la BANDEJA | su respuesta en `DECISIONES_opus.md` | en el arranque de cada sesión | una pregunta sin respuesta | **falta como script**; hoy lo hago a mano en el ARRANQUE (§2 y §8 del PROTOCOLO) |
| 12 | el repo público nuevo, en frío | el mapa afirmación → comando | **antes del tag** (Fase D) | una afirmación cuyo comando no corre en el clon limpio | **falta** (§8) |

**Las tres que no son scripts y son parte del mecanismo igual:**

- **los locks**, al arrancar y alrededor de cada commit (una función, no dos líneas de memoria);
- **la edición con `assert count == 1`**, para cualquier `.md` largo;
- **el reporte fechado**, que es §7.

### 6. Lo que garantiza que ninguna corrida pise un estado

Tres cosas, y la tercera falta:

1. **`run_dir.py` (oneshot):** la carpeta de destino **no existe** y se crea; si existe, la corrida
   no arranca. Ya está, desde el 11 nov.
2. **`preservar_estado()`:** mueve el estado anterior a `process/` con fecha. Ya está — **pero vive
   dentro de un driver** (`iap_chatroom/tests/test_caso_serie2_caso0.py:499`), no en un lugar donde
   se la busque. **Propuesta:** que viva al lado de `run_dir.py`, sin borrar la de allá hasta que el
   caso 0 se vuelva a correr.
3. **La que falta: el gate.** Antes de un vivo, la comparación 10: si un driver que va a correr
   escribe con ruta fija y no pasa por `run_path()`, **el vivo no arranca**. Eso es lo que hubiera
   evitado P23: los dos drivers armstrong escribían con ruta fija a `process/experiments/` y nadie
   los frenó. **Hoy el mecanismo los encuentra en 0,57 s.**

### 7. Cuándo corre, quién lo corre, y cómo se fecha

| cuándo | qué corre | quién |
|---|---|---|
| **en el arranque de una sesión** | 11 (los `Pn` abiertos) + los locks | Code, como parte del §2 |
| **antes de cada push** | 1, 2, 6, 8, 9 | Code |
| **antes de un vivo** | 3, 10 | Code; **el vivo no arranca si alguna encuentra algo** |
| **antes de cada versión del paper** | 7 | Opus pide, Code corre (Opus no ejecuta) |
| **antes del tag (Fase D)** | todas, más 4 y 12 en un clon limpio | Code, y delamor ve el reporte |
| **cuando se toca un `.py`** | 5 | Code |

**NEWTON — cómo se fecha.** Cada corrida escribe
~~`docs/indice/REPORTE_mecanismo_<AAAAMMDD>T<HHMM>Z.md`~~
`docs/indice/REPORTE_mecanismo_<AAAAMMDD>T<HHMMSS>Z.md`: la hora en UTC y GMT−3, el commit, qué
comparaciones corrieron, **qué no se comparó**, y lo encontrado. **Los reportes se agregan; ninguno
se reescribe.** Una divergencia encontrada mañana no vuelve mentira al reporte de hoy: lo fecha. Y
el reporte **no lleva veredicto global**, igual que el ARRANQUE: tres listas, revisé / encontré / no
pude revisar.

> **El sello lleva segundos, no minutos — corregido el 14 nov 2026 (`P34`).** Esta línea decía
> `<HHMM>`, con minutos. Con minutos, **dos corridas dentro del mismo minuto caen en el mismo
> nombre**, y el criterio de cierre del paso 1 del plan (§11) es justamente *"dos corridas seguidas
> dejan dos archivos, y ninguno reescribe al otro"*: el oneshot haría que la segunda **no arranque**
> en lugar de dejar su reporte. Lo encontró Code al construir el paso 1 y lo preguntó como `P34`;
> **respondió Opus el 14 nov** (`BANDEJA_opus.md`, 19:58 UTC): *"P34: segundos. El sello lleva
> `<AAAAMMDD>T<HHMMSS>Z`, como `run_dir`"*, y pidió que la corrección la escribiera Code acá, que es
> su documento. Es además el formato de `run_dir.STAMP_FORMAT` y el de las carpetas de `process/`.

**M.M. — qué no compara, dicho entero.** Cada script ya lo lleva en su docstring, y el reporte lo
junta. Lo que el mecanismo **no** puede ver, y por eso no queda verificado aunque el reporte salga
limpio:

- si una afirmación es **pertinente** o **verdadera**: sólo compara lo declarado con lo hecho;
- la **ausencia declarada**: un `.md` que dice "hoy no existe `.devcontainer/`" es verdadero y sale
  como roto. Ese discernimiento es del lector;
- lo que vive **fuera del repo** (la PC de delamor, `antropic/`);
- lo que un docstring dice sobre **por qué** hace algo;
- las **decisiones**: si están tomadas, por quién, y si siguen valiendo;
- lo que **nadie declaró**: una afirmación que no está en `afirmaciones.toml` no se verifica, y el
  reporte no puede saber que falta. **Esa es la grieta del diseño, y queda escrita.**

### 8. La Fase D: el mecanismo sobre el repo público nuevo

El release va a un repo **nuevo**, armado desde una copia curada y sin historia (delamor, camino A,
11 nov). El mecanismo tiene que poder correr **ahí**, antes del tag, y es ahí donde más vale:

1. **`afirmaciones.toml` es el mapa afirmación → comando.** Cada afirmación verificable del paper y
   del README, con el comando que la reproduce y el resultado esperado. Lo que no tenga comando se
   marca `sin_comando`, y **eso también es un dato**: dice qué parte del paper no se puede
   reproducir desde el repo público.
2. **La prueba en frío:** `git clone` del repo público a un directorio vacío, `pip install` de lo
   declarado, y correr el mapa entero. Lo que falle es lo que al repo público le falta.
3. **La comparación 4** entre el repo público y este, por sha256, archivo por archivo: dice
   exactamente qué se dejó afuera, y se adjunta al tag.
4. **Lo privado no sale nunca** (`process/replay/_private/`, `process/datasets_private/`). El
   mecanismo lo verifica al revés: ninguna ruta de `traza.toml` marcada privada puede aparecer en el
   clon público.

### 9. El costo, medido hoy

| qué | cuánto |
|---|---|
| las 4 comparaciones que existen, en serie | **2,0 s** (0,60 + 0,67 + 0,57, más el generador aparte) |
| el generador del glosario de scripts | **19,0 s** — es O(n²): cruza 270 archivos contra 270. Con un índice de imports en una pasada baja a ~1 s. **No está optimizado a propósito:** es un borrador |
| los cuatro juntos | **20,8 s** |
| la suite completa, hoy | **94 s**, 1030 recolectados |

**El mecanismo cuesta una quinta parte de la suite.** No hay razón de costo para no correrlo antes
de cada push.

**Qué rompe si falla.** Nada del instrumento: ningún script del mecanismo escribe en el repo (salvo
el generador, que escribe su propio `.md`, y el reporte fechado). Un falso positivo cuesta una
lectura; un falso negativo cuesta lo que costaba antes del mecanismo. **El riesgo real es otro:**
que el reporte salga limpio y se lea como "está todo bien". Por eso el reporte no lleva veredicto
global y lleva su "qué no comparé".

**Cómo se revisa el mecanismo.** Lo único que se revisa periódicamente (texto 30 v2). Tres
preguntas, en cada tag: ¿qué comparación no encontró nada **nunca** desde que existe? (candidata a
que esté mal apuntada, no a que no haya nada); ¿qué divergencia apareció a mano que ninguna
comparación vio? (ésa es la comparación que falta); ¿sigue andando cada control plantado?

### 10. Qué cambia en el PROTOCOLO, en `CLAUDE.md` y en CONVENTIONS si se adopta

| dónde | qué se agrega |
|---|---|
| `PROTOCOLO…v1.md` §2 | el arranque corre la comparación 11 y los locks, en vez de hacerlo a mano |
| `PROTOCOLO…v1.md` §4 | antes de cada push, las comparaciones 1, 2, 6, 8 y 9; antes de un vivo, 3 y 10, **y el vivo no arranca si encuentran algo** |
| `PROTOCOLO…v1.md` §5 | quién escribe la fuente, por familia; **Code no la escribe** |
| `CLAUDE.md` | una línea: el mecanismo corre antes de cada push, y su reporte va fechado a `docs/indice/` |
| `readme/CONVENTIONS.md` | que un listado generado **no se edita a mano**; y que una afirmación verificable del paper va a `afirmaciones.toml` el día que se escribe |
| `docs/opus/WORKFLOW_TRUST_v1.md` §4 | la tabla de lugares pasa a generarse de `lugares.toml` |

### 11. El plan de construcción, en pasos chicos

Cada paso cierra con algo verificable, y **cada uno sirve solo**: si se corta en cualquier punto, lo
hecho ya vale.

| paso | qué | criterio de cierre |
|---|---|---|
| **0** | **hecho hoy:** los 4 scripts, con control plantado y código de salida | corren, y encontraron 3 cosas reales (las 2 citas de la DEFS, los 3 `.py` que escriben al importarse, `process/datasets_private/`) |
| **1** | el reporte fechado: un `tools/mecanismo/correr.py` que corre las que existan y escribe `REPORTE_mecanismo_<ts>.md` | dos corridas seguidas dejan **dos** archivos, y ninguno reescribe al otro |
| **2** | la comparación 8 (versión citada contra la más alta) | encuentra el WORKFLOW §7 → v41.4 contra la v41.5 de hoy; y una cita plantada |
| **3** | la comparación 9 (un test que lee algo sin trackear) | encuentra un test plantado que lee un archivo no trackeado; **0 hallazgos reales en `tests/` sería el resultado esperado hoy** |
| **4** | `fuente/codigos.toml` + generar `GLOSARIO_codigos_v1.md` | el `.md` generado **es igual** al de hoy salvo el encabezado: eso prueba que la fuente alcanza |
| **5** | `fuente/objetos.toml` + generar el glosario de objetos, con el `grep` de cada símbolo | la columna "en el código" sale medida, no escrita; y las siete W salen con su naturaleza |
| **6** | `fuente/frentes.toml` + generar `FRENTES_v1.md` | ídem; y un frente sin `duenio` **no compila** |
| **7** | `fuente/afirmaciones.toml` con las afirmaciones del paper, y la comparación 7 | cada afirmación corre o dice `sin_comando`; el conteo de `sin_comando` es el dato |
| **8** | la comparación 5 (docstring contra comportamiento) | encuentra un docstring plantado, **y** separa el `None` de un parámetro del de un retorno (el falso positivo del texto 28) |
| **9** | el gate de los vivos (comparación 10) | un vivo con un driver de ruta fija **no arranca** |
| **10** | la Fase D: la prueba en frío desde un clon limpio | el mapa entero corre en el clon, o dice qué falta |

**Dónde viviría:** `tools/mecanismo/` para el que corre y los generadores; `tools/verify/` para las
comparaciones (ya está); `fuente/` para la fuente; `docs/indice/` para lo generado y los reportes.

### 12. Las dos cosas que este diseño deja abiertas, y son de delamor

1. **Dónde se escribe la fuente es cambiar dónde se escriben las cosas** (`E1`), y la §9 del
   WORKFLOW ya tiene abiertos los dos lugares de las decisiones y las dos familias de ESTADO. La
   fuente única **toca eso de frente**: si se adopta, `frentes.toml` y `decisiones` serían el mismo
   objeto, y uno de los dos lugares deja de ser el lugar.
2. **El principio no es un candado** (y esto lo digo por el proyecto, no por prudencia): el gate del
   paso 9 **frena un vivo**. Una marca persistida que decide sola es sesgo de control. Propongo que
   frene **y diga qué driver y qué ruta**, y que delamor pueda correrlo igual con una línea
   explícita en la consigna — que es lo que ya pasa con todo lo demás: la decisión es de él, el dato
   es mío.
