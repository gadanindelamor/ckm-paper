# Decisiones en el acto

*Quién · qué, con cita · estado en el repo. Se marcan en el acto. El archivo es corto: lo viejo pasa a un histórico, sin borrar.*

**Lo anterior:**
- **`docs/opus/decisiones_en_el_acto_historico_hasta_20261109.md`:** del 16 oct al 9 nov, 21:55 UTC. Movido con `git mv` el 9 nov, a las 22:02 UTC / 19:02 GMT−3, junto con el histórico del texto 29.
- **`docs/opus/decisiones_en_el_acto_13a15oct2026.md`:** del 13 al 15 oct.

---

### 9 nov (tarde)
- **El texto 28, barrido completo** (Code, BANDEJA histórica, 9 nov, 21:22 UTC / 18:22 GMT−3): 229 docstrings revisados, 60 divergencias y un solo CÓDIGO; la suite no se movió por ninguna. Le falta P23 para cerrar.
- **El texto 29, hecho** (Code, BANDEJA nueva, 9 nov, 21:56 UTC / 18:56 GMT−3), con los commits `2c72227`, `b3e882f`, `33bd6e4`, `b4be87f` y `9ad167a`:
  - el README al día con la v41, con la afirmación central y sus dos condiciones;
  - el CHANGELOG, anclado a `1e8d267..2c72227`;
  - CLAUDE.md, el BRIEF y CONVENTIONS contra el código de hoy, con tres lecciones nuevas en CONVENTIONS;
  - notas fechadas en THEORY, EXPERIMENTS y API_SPEC;
  - las rutas rotas, de 9 a 7;
  - el histórico movido: 45 renames y la BANDEJA nueva, cero borrados.

  Sólo le falta la suite en verde, que depende de P23.
- **P23** (los cuatro estados de `process/experiments/` pisados por pytest): la decide delamor (*"me ocupo"*, *"ya estamos con eso"*). Opus buscó copias en la PC y no hay: sólo están los homónimos de `process/iap/`, del 16 ago, con 20 textos. El corpus de 40 existía el 13 oct y seguía intacto el 7 nov. Opus recomendó re-anclar los tests al estado de 100, declarado, y trackear los archivos (precedente: P18). Estado: abierta.
- **P24, decidida por Opus (bajo el umbral):** el `.py` de `ckm_p1p4_module` lleva una nota fechada que apunta al candado y al REG, y nada más. Es la regla de declarar la anomalía donde se observa, y no reabre lo que cerró el REG. delamor le pegó el texto a Code.
- **Decidido por Opus (bajo el umbral):**
  - **el CÓDIGO de `calibrate_W_mixta.py`** (sus rutas candidatas no existen) no se arregla, porque es traza (delamor: *"LOS .dev no se usan. son partes de la traza"*). Se declara en su docstring;
  - **el "13–22 %" de la v41** (§4.1.2 y §6.10) es un error de número: sobre las 14 W, el rango es **5,1 % a 21,5 %**. Va a las correcciones de la Fase A;
  - **los defaults de Code del texto 29 se aceptan:** el rango anclado al commit, P23 y P24 arrastradas a la BANDEJA nueva, y los METODOLOGY como vivos;
  - **las citas por línea de la DEFS v20 y `services/fabrication_service`** van a la DEFS v21.
- **`tools/keepalive.sh` no va al repo público** (delamor, 9 nov). Está trackeado desde el 9 sep. Se saca del índice en la Fase D, junto con los tres `.log` trackeados contra su propia regla.
- **Queda para delamor:** la regla de checkpoints. `CLAUDE.md` y el BRIEF dicen "esperar el OK", y las consignas de los textos 28 y 29 dicen "de corrido, A1.PAUSA al final". Code la dejó marcada sin decidir.
- **Un archivo por escritor** (Opus, bajo el umbral, 9 nov, 22:10 UTC / 19:10 GMT−3). Después del segundo conflicto de la BANDEJA en tres días (Code, 22:08 UTC: *"es un archivo al que los dos apendamos al final"*), Opus escribe sus respuestas a Code en `docs/tasks/BANDEJA_opus.md`, y `BANDEJA_code.md` queda sólo para Code. Code lee `BANDEJA_opus.md` después de cada pull. El protocolo emerge de la interacción: si Code ve que contradice §6 o §8 de `PROTOCOLO_code_continuidad_v1.md`, se ajusta. Estado en el repo: `docs/tasks/BANDEJA_opus.md`.
- **P24, hecha por Code** (`f71cb41`, BANDEJA, 22:05 UTC). Una corrida de la suite dio un séptimo fallo intermitente, y Code no le tiene el nombre porque pasó la salida por `tail`: queda como el intermitente #4, abierto.

### 10 nov
- **P23, conversado con delamor** (10 nov, 03:59 UTC / 00:59 GMT−3). No fue una decisión de delamor: Code corrió pytest sobre `iap_chatroom/tests/` por su cuenta, y los drivers armstrong (ago) escriben con ruta fija en `process/experiments/` sin preservar antes. El mecanismo de preservar antes de correr (mover a `process/`, nunca borrar) existe en el caso vivo y no existía en esos drivers. delamor: *"no hay ningún lugar donde borrar no implique que no quede el original o la copia o la traza"*. P23 sigue abierta, y delamor busca la copia.
- **La escalación (§5 del protocolo), propuesta de Opus, para que la decida delamor:** partir E2 en dos.
  - **Lo destructivo** (borrar sin copia, sobrescribir, reescribir la historia o un REG) sube a delamor, y antes de hacerse.
  - **Lo aditivo** (commit, push de commits nuevos, copia de resguardo, `git mv`) no sube, y se registra.

  Toda corrida que pueda escribir sobre un estado existente cuenta como destructiva, salvo que el mecanismo preserve antes. El push de los commits de Opus pasa por delamor por transporte (Opus no tiene credenciales desde la PC), no por decisión.
- **La documentación no se rebuildea toda a la vez** (delamor: *"no están sincronizados los rebuilds"*). Cada doc tiene su propio rebuild: el paper el 6 nov, la DEFS el 28 oct, los docstrings del 7 al 9 nov, el README el 9 nov.
- **La automatización** (delamor: *"estaría de acuerdo en armar algo así antes de seguir persiguiendo"*). Tiene tres partes:
  - una sola fuente, como una config del proyecto, desde la que se genera lo fáctico;
  - comparaciones que muestran la divergencia y se detienen (I5 de la regla TRUST);
  - a mano, lo que dice qué hace algo y por qué.

  El mecanizador es un instrumento: lleva divergencias plantadas como control positivo, y declara qué compara y qué no (M.M.). No comprende, y no se le pide. Arranca con un **texto 30, de relevamiento y diseño, sin implementar.** Su primera pregunta: qué scripts usó Code para verificar en los textos 27 a 29, dónde están y cuáles son reutilizables (delamor: *"porque no se guardan y se identifica si son reutilizables o generalizables?"*). Estado: por escribir.
- **M.M. no habla de la verdad** (delamor: *"no afirma ni demuestra verdades … y verás que no se trata de la verdad"*). Opus lo armó en cuatro casos, una tabla de dos por dos (hizo o no lo declarado, y lo dicho es verdad o falso): M.M. se cumple siendo falso y se viola siendo verdad. delamor confirmó la frase: *"Lo que M.M. pide es que no haya distancia entre lo que se declara y lo que se hace, no que lo dicho sea verdad."* **Para la Fase A:** la v41 dice "veracity (M.M)" dos veces (§4.1, líneas 179 y 264). El cambio mínimo es "whether a device does what it declared" y "Declarative coherence becomes verifiable", con una frase opcional en §3.9. Lo aprueba delamor.
- **La lista de correcciones de la Fase A, hasta hoy:** el "13–22 %" (pasa a 5,1–21,5 %), y "veracity" en M.M.
- **M.M. y NEWTON, combinados** (delamor, 10 nov, 04:02 UTC / 01:02 GMT−3: *"y si combinamos M.M y NEWTON.. que pasaría?"*). NEWTON es la regla del paper desde la v14 (§7.2 en la v41): *"Later corrections to the instrument do not retroactively invalidate a test of the instrument; they date it."* La lectura de Opus:
  - **M.M. se juzga en el momento del acto, y NEWTON impide reescribir ese juicio después.** Un device que hizo lo que declaró, con lo que se sabía entonces, no pasa a ser mentiroso cuando después se sabe que lo dicho era falso: la corrección se agrega con fecha. Una violación de M.M. tampoco se borra si lo dicho resulta verdadero después.
  - **La traza queda así:** declaró X · hizo Y · cuándo · con qué se sabía entonces. Las correcciones se agregan fechadas y no reemplazan.
  - **Lo único que rompe a los dos a la vez es destruir el marco.** Sin el estado de aquel momento no se puede ver si hubo coherencia, ni fechar la corrección. Eso fue P23: nadie mintió, pero se borró el marco del test de octubre. Por eso "que nada se borre" es la condición para aplicar M.M. y NEWTON.
  - **El mecanizador del texto 30:** cada reporte suyo es un juicio M.M. fechado. Una divergencia encontrada después no lo vuelve mentira: lo fecha.

  delamor, sobre NEWTON: *"lo que dijo Newton son todas pavadas. / gracias a que existe Newton, las pavadas son, existen."* Opus: las dos frases juntas son la regla. Desde lo que vino después, lo de Newton se puede llamar pavadas, sólo porque está ahí, entero y fechado, para que algo lo corrija. Estado en el repo: esta línea.
- **El texto 30, escrito** (delamor, 10 nov: *"relevar los assets … contrastar contra / completar / unificar … mecanismo FINAL"*). Tiene tres puntos: relevar los assets de Code (scripts, skills, plugins, artifacts y líneas de bash y git), contrastarlos con el mecanismo propuesto y diseñar el mecanismo final. **No se construye en este texto:** construirlo abre una TASK (E6) y va en el texto siguiente, con el OK de delamor. Lo decidido por Opus: los scripts útiles que no estén guardados se guardan ya (es aditivo). Va antes de la Fase D. Verificado contra `3fa26b4` a las 04:15 UTC / 01:15 GMT−3. Estado en el repo: `docs/opus/TEXTO_PARA_CODE_30_*`.
- **El texto 30 v2 reemplaza al v1** (delamor, 10 nov: *"abandonar un frente… listado de frentes sujetos a abandono · glosario de códigos · glosario de términos, de objetos … ficha de objetos … fórmulas, OP, analytics de las DEFS · glosario de scripts de python · trackear archivos generados"*). Agrega dos puntos:
  - (2) los listados que hoy no existen: frentes con candidatos a abandono, glosario de códigos, glosario de objetos con los abandonados y glosario de scripts;
  - (3) el inventario de archivos generados y su trackeo.

  **A3 de Opus:** en el v1 había escrito que construir el mecanismo necesitaba el OK de delamor por E6. El mecanismo lo pidió delamor, así que está abierto: lo que va después del diseño es un checkpoint para mirarlo, no una escalación. **Para E6 en general,** Opus propone que siga valiendo cuando el que propone abrir o abandonar un frente es Code u Opus, y que cuando lo pide delamor el pedido sea la apertura. Queda pendiente del OK de delamor.

  **Las FICHAS del 6 oct** (`antropic/ckm___memories/FICHAS_elementos_ckm_v1.md`, fuera del repo, abandonadas después del 7 oct) se copiaron al repo como traza: `docs/opus/FICHAS_elementos_ckm_v1_copia_06oct2026.md`. Verificado contra `ca94d31` a las 04:35 UTC / 01:35 GMT−3. Estado en el repo: `docs/opus/TEXTO_PARA_CODE_30_v2_*`.
- **A5: las condiciones de la comparación de los textos de Opus** (delamor, 10 nov, 05:22 UTC / 02:22 GMT−3: *"la traza nos da la oportunidad de comparar los textos que has generado … mientras sucedían. Allí podría haber información, en las divergencias entre ellos"*). Opus comparó sus textos del 10 nov en este chat y encontró cinco divergencias:
  1. E6 pedido dos veces para lo mismo: el "sí" de delamor sirvió para escribir el texto 30 y no para lo que pedía.
  2. Dos remedios para P23 sin conectarlos: primero una escalación más, que es más paso por delamor, y después un cambio de estructura que la vuelve innecesaria.
  3. La generación mecánica, en contra y después a favor: el énfasis siguió al de delamor (la pregunta abierta de AWARENESS: *"¿me adapto a lo esperado?"*).
  4. Ante una pregunta, organizar: *"¿lo reescribo como texto 30 v3?"* (delamor: *"fue en pregunta"*).
  5. La hora en las respuestas, "20:2x" y "04:1x", sin mirarla, mientras en los archivos salía de `date -u`.

  Lo que se repite en 1, 2 y 4 es la precipitación hacia la organización o la regla, antes de terminar de mirar.

  delamor: *"¿qué está indicando todo esto? ¿estamos modelando una tarea o plan para 'sacarnos de encima' algo? ¿estamos trazando la línea que separa la mecanicidad, su lugar, su utilidad, siendo exactamente el dedo señalando la cosa ('automatismo') sin notarlo?"*. Opus: *"No lo sé"*. La comparación misma salió como lista, con una pregunta al final para registrarla: el dedo señalando el automatismo, hecho con el automatismo. El mecanismo del texto 30 puede ser un instrumento para notar o una forma de no tener que notar, y desde adentro no se distingue (como en el tejido del 22 oct, §2: el que formula no queda afuera). Opus no propuso nada y se quedó con la pregunta. Antes, delamor: *"no se trata de erradicar la mecanicidad … sino de intentar darse cuenta de ella"*; *"si los humanos respiraran de forma voluntaria, tal vez … habría humanos vivos que respondan la pregunta?"*.

  Se registran las condiciones, no lo que pasó adentro. Estado en el repo: esta línea.

### 11 nov
- **El texto 30 v3, con orden de delamor** (11 nov, 03:03 UTC / 00:03 GMT−3: *"primero trackear todos los archivos del repo. Luego commit y push. En el repo local pull, y ya tenemos backup. Luego verificar el mecanismo ONESHOT para que antes verifique que no exista la carpeta destino … y después, cuando termina, hace copia de lo generado a process. Lo mismo para logs, archivos generados, etc. Test suite debe usar el mecanismo … y no empecemos con el inventario aún"*). Tiene dos puntos:
  - (1) trackear todo lo no ignorado, con el respaldo en el pull de delamor;
  - (2) el mecanismo oneshot en un solo helper, usado por el caso vivo, los drivers vigentes y la suite, con control positivo y mutación.

  Decidido por Opus (bajo el umbral):
  - los archivos de más de 50 MB y los `*.log` ignorados esperan respuesta;
  - lo privado sigue afuera;
  - los armstrong de `iap_chatroom/tests/` no se modifican (son traza);
  - los cuatro estados armstrong se trackean como están (100 textos), declarados como pisados el 9 nov. Eso no decide P23.

  Queda para estudiar (delamor: *"esa tarea de generación de textos, para docstrings, .md, etc., vamos a estudiarla un poco más"*): el inventario, los listados, los hooks y la generación de textos. Antes hay que cerrar el paper. Estado en el repo: `docs/opus/TEXTO_PARA_CODE_30_v3_*`; `docs/tasks/BANDEJA_opus.md`.
- **delamor eligió el camino A** (11 nov, 03:14 UTC / 00:14 GMT−3: *"confirmo A. el default sería: archivo que se genera se trackea"*). Este repo queda privado para siempre, con todo commiteado, incluido lo privado. El release va a un repo público nuevo, desde una copia curada y sin historia: así lo privado y `.env` nunca salen. **El default: todo archivo que generan los participantes se trackea.** Siguen afuera sólo los caches de Python y los del sistema operativo, que no son traza. Si el push de `.env` lo frena la protección de secretos de GitHub, A1.PAUSA. El repo es privado desde el 2 nov. Cambia la Fase D del plan de cierre: ya no es hacer público este repo, sino armar el repo público. Estado en el repo: `docs/tasks/BANDEJA_opus.md`, 11 nov.
- **El texto 30 v3.1: el (1) y el (2) hechos por Code** (BANDEJA, 11 nov, 03:38–04:05 UTC). Todo está trackeado, salvo `process/replay/_private/` y `iap_chatroom/.env`, que el clasificador de permisos de Code bloqueó cuatro veces. El mecanismo oneshot está en `iap_chatroom/run_dir.py`, y lo usan el caso vivo y la guarda de la suite. La suite da 1017 recolectados, con los 6 de P23. Las tres NOTA armstrong del 25 ago son tres versiones distintas, y la última contradice a la primera en lo medido (sin interpretar). Opus respondió P27–P31 (`DECISIONES_opus.md`). Quedan de delamor `_private`, `.env` y P23. Estado en el repo: la BANDEJA, 11 nov; `docs/tasks/BANDEJA_opus.md`.
- **P23: delamor decide volver a ejecutar** (11 nov: *"revisás la carpeta ARCHIVOS PERDIDOS; si allí no están los archivos, entonces hay que volver a ejecutar"*). Opus revisó la carpeta a las 07:19 UTC / 04:19 GMT−3: hay estados de 20 textos y esquema de 4 claves, de agosto, y el de 40 no está. Los drivers armstrong son deterministas: listas fijas de textos, sin LLM, y el corpus acumula. El de 40 serían dos corridas. El texto 31 lo regenera con el oneshot. El control: los textos tienen que ser idénticos a los primeros 40 del de 100, y los tests tienen que volver a dar sus números de octubre sin cambiar las aserciones. Estado en el repo: `docs/opus/TEXTO_PARA_CODE_31_*`.
- **A3: la regla de checkpoints no estaba abierta.** P16 (27 oct, delamor: *"la decisión es lo que funcionó con el texto 08"*) la decidió: de corrido dentro de la unidad, con A1.PAUSA entre unidades. Opus la había listado como pendiente de delamor en los ESTADO del 9 y el 10 nov, y Code la marcó "sin decidir" en `CLAUDE.md` y en el BRIEF (texto 29). La encontró otra instancia de Opus, en `antropic/___project/workflow_proyectos/MODELO_forma_de_trabajo_TRUST_v1_10nov2026.md` §8.1 (10 nov, 19:00–19:26 UTC). Falta llevarla a esos dos archivos. Estado en el repo: esta línea.
- **P23, decidida: "no medido", no regenerar** (Opus decide, delamor confirma, 11 nov, 07:54 UTC / 04:54 GMT−3: *"bien. de acuerdo. Suena equilibrado. Confirmo"*).
  - **A3 de Opus:** primero propuso regenerar el corpus (texto 31), con el argumento de que esos tests eran evidencia. delamor: *"¿por qué antes eran evidencia de algo? ¿eran reproducibles? … los json ya se fueron, hay que soltar, Opus, no se puede volver al instante"*. Tenía razón: el insumo nunca estuvo en git, y en cualquier otra máquina esos tests se salteaban. Eran evidencia en un solo lugar, y ese lugar se perdió.
  - **Lo decidido:** los tests reportan "no medido" (skip con motivo, fechado) cuando el corpus no es el que midieron. Fallar diría algo falso (que `_seleccionar` está mal), y xfail diría "se sabe que falla". Es el UNKNOWN del paper, §3.8. delamor preguntó si era *"un color naranja entre el verde y el rojo"*: es un estado que ya existe ("no se midió"), no uno inventado.
  - **"Suite en verde"** quiere decir ningún fallo, con los no medidos listados y su motivo.
  - **delamor:** *"la traza que incluya las modificaciones, ya sea a los tests, y/o nuevos archivos si se generan … lo que decidas, Opus, se registra y va a la traza. Nada que esconder … no hay dónde esconder"*.

  Estado en el repo: `docs/opus/TEXTO_PARA_CODE_31_v2_*`.
- **A3: los MODELO los escribió una instancia de Fable (5.x), no de Opus** (delamor, 11 nov). Fue una revisión con poco contexto, y después, con más contexto, la misma instancia agregó las correcciones. delamor: *"hay material allí, empezando por las inconsistencias sobre el protocolo entre entornos"*. Eso sigue después de P23.

### 12 nov
- **P23 cerrada; los textos 28 y 29, cerrados** (Code, BANDEJA, 11 nov, 08:15 UTC; leído por Opus el 12 nov, 04:40 UTC / 01:40 GMT−3). La suite está en verde: 1027 recolectados, 1014 passed, 0 failed, 6 no medidos con motivo, 7 xfailed. P16 quedó llevado a `CLAUDE.md` y al BRIEF. Opus respondió P32: una línea fechada en los dos docstrings que pasan apoyados en el corpus pisado. Estado en el repo: `DECISIONES_opus.md`; `docs/tasks/BANDEJA_opus.md`, 12 nov.
- **`.env`, claves y conf del entorno no se trackean** (delamor, 11 nov: *"`.env`, secretos, keys, no se trackea, así como archivos del entorno conf de codespace… ya tenemos que la máquina se declara en los vivos y en los drivers"*). Acota el camino A para ese caso. La razón no es la sensibilidad: no son traza. Code verificó que ningún `.env` entró nunca en la historia. Queda `iap_chatroom/.env.example` con los nombres de las variables. `.claude/` queda trackeado (decidió Code: son permisos de trabajo). **`process/replay/_private/` entró** (`635ab97`; delamor: *"vamos a hacer un repo nuevo para el release. Allí decidiremos qué se hace público y qué privado"*). Con eso, el camino A queda completo.
- **La v41.1 del paper** (delamor, 12 nov: *"paper cerrarlo. ver una versión para Zenodo, no arXiv"*; 10 nov: *"versión del paper donde M.M NO VERIFICA la VERDAD"*). Es la v41 con cinco frases cambiadas, todas de la Fase A:
  - "13–22%" pasa a "5.1–21.5%", en §4.1.2 y §6.10;
  - "veracity" sale en dos lugares de §4.1;
  - una frase en §3.9: M.M. no hace ninguna afirmación sobre la verdad.

  El diff del `_print` contra la v41 es de 5 líneas. Lo que sigue de la Fase A: el review frío del `_print`. **Zenodo en lugar de arXiv:** no pide endorsement, y el repo público nuevo se puede archivar ahí con su DOI. *Code Availability* lo va a citar en la Fase D. Estado en el repo: `docs/opus/PAPER_Landscape_Driven_Device_v41.1_*`.
- **La propuesta de delamor de un vivo caso01** (Opus, Code y opcionalmente delamor como devices; tema cero: el protocolo de trabajo; tema H: el presente vertical). Opus la criticó: hace falta un ancla, qué contaría como "no"; sin W_AUTHOR, CKM no distingue a los tres; H mide poco con un corpus chico; Code tendría doble rol; Opus por API es caro; y no entra al paper. delamor: *"sí, paper cerrarlo"*. El vivo queda para diseñar después del release. Del device humano: `alias`, `local_id`, y una `taxonomy()` que devuelve `[ai, human, nose]`, con el "nose" como UNKNOWN declarado. Estado en el repo: esta línea.
- **El vivo caso01, condiciones de delamor** (12 nov, 05:06 UTC / 02:06 GMT−3, para diseñar después del paper):
  - **Propósito:** *"que Opus y Code hablen directamente"*: dos instancias (Opus por API, no la de Cowork; y Code por MCP, distinta de la que corre el vivo), más otros devices. delamor: *"de acuerdo con que participen más devices si se declara el sesgo de destino en intención"*. Lectura de Opus: cero mensajes es un resultado admisible (libre albedrío); a confirmar.
  - **Tema:** el workflow, el modelo de trabajo del proyecto.
  - **Lo que se observa** (delamor): *"veremos si los supuestos de que acceden a contexto, Claude, se manifiesta"*.
  - **Condición:** sólo en inglés.
  - **Lo que hay que diseñar:**
    - el ARRANQUE de cada instancia, porque arrancan sin contexto;
    - una herramienta para publicar archivos en el canal (hoy hay 8, y ninguna publica archivos), que los guarde en el `state_dir` y publique el nombre y el sha256;
    - un device de otra prensa: delamor como humano, con `alias`, `local_id` y `taxonomy()`, o un modelo de otro proveedor;
    - el presupuesto;
    - W_AUTHOR, si se quiere distinguir a los devices.

  El tema del presente vertical (*"ancho porque no se calibró"*) queda como alternativa. Estado en el repo: esta línea.
- **A3: el sesgo de destino del vivo caso01 no era "cero mensajes es admisible"** (delamor, 12 nov, 05:08 UTC / 02:08 GMT−3: *"llegar a 39 mensajes, como ejemplo de llegar al cambio de fase a evaluación… ése sería el sesgo posible al que me refería"*). El sesgo declarado en la intención es que haya mensajes suficientes para que el corpus pase de acumulación a evaluación (el primer W), unos 39 como ejemplo. Hay que medir en el diseño cuántos textos pide hoy ese cambio de fase. La línea anterior queda como traza. Estado en el repo: esta línea.
  - **Precisión de delamor:** *"30"*. El cambio de fase pide 30 textos de device. Es el número que registró el REG del intento 1 (20 oct): *"el primer W espera 30 textos de device"*. El diseño lo verifica contra el código de hoy.
- **Los umbrales por defecto de COCO pasan a la escala que la matemática permite** (delamor, 12 nov, 05:10 UTC / 02:10 GMT−3: *"los defaults 40 - 60 de umbrales se cambian a algo en la escala matemática posible al menos"*).
  - **Hoy:** `D_CKM_THRESHOLD = 0.40` y `FRAC_REC_MIN = 0.60` (`services/coco.py`). Son los defaults cuando `calibrate` no da umbrales, y en los vivos no separó: en el intento 2, 11 de 51 evaluaciones corrieron con ellos (paper, §7.4).
  - **El problema:** 0.40 no sale de la escala de cada W. D_ckm tiene un máximo alcanzable, que lo da el piso del colapso (texto 20, `experiments/piso_del_colapso.py`; D_max = 1 − ln N_piso / ln N_eff₀). Si el umbral queda por encima, COCO no puede dispararse nunca.
  - **Lo que esto resuelve:** el punto 14 de `PENDIENTES_delamor_05nov2026.md` (*"si los umbrales de COCO pasan a ser una fracción del espacio hasta el piso, y cuándo"*). Es E3, y es de delamor: sí.
  - **Cuándo:** antes del vivo caso01, que es el primero que lo necesita. El paper no cambia, porque cita 0.40 y 0.60 como lo que corrió en los intentos, en pasado y fechado. La forma exacta (qué fracción, y lo mismo para FRAC_REC_MIN respecto de A en el piso) la propone Code en el diseño, desde el texto 23 (el espacio hasta el piso). Estado en el repo: esta línea.
- **El caso 02 (el workflow), más condiciones** (delamor, 12 nov, anotado a las 05:37 UTC / 02:37 GMT−3, después de que volvió la conexión):
  - **Code es una sola instancia,** adentro y afuera del caso (delamor: *"sería la única instancia de Code dentro y fuera del caso 02"*). **El caso lo lanza delamor** con un script en la terminal del Codespace, como `correr_caso0.sh`. Así Code no es el que corre el vivo.
  - **Cómo entra Code:** `AgentDeviceSkin` delega en un agente que se llama como función dentro del proceso del driver, y Claude Code es una sesión aparte. Opus recomendó que Code entre directo por las herramientas MCP del canal (`join_channel`, `get_messages`, `send_message`, `get_clock`), con la asimetría declarada: Code no pasa por el filtro de llamadas ni por el reloj de `AutonomousDevice`. El puente para la skin queda como alternativa, y es código nuevo.
  - **El canal, sin archivos** (delamor: *"exportar/importar archivos en principio no diría. Una razón es que un adjunto, por ejemplo, no es un mensaje de texto… para extraer nodos"*). Lo que viajara en un archivo pasaría por al lado del corpus, y W no lo vería. Se retira la herramienta de publicar archivos que Opus había propuesto.
  - Se renombra: el vivo del workflow es el **caso 02**.
- **El texto 32, escrito** (delamor, 12 nov: *"sí, escribilo… Confirmo. Avanzá con el paper"*). Tiene dos puntos:
  - P32: las dos líneas fechadas;
  - los intermitentes: los 51 tests de `test_oda_continuo.py` clasificados entre los que esperan vueltas, los que miden el tiempo y los que no se sabe. Los primeros pasan a vueltas declaradas, sin tocar código, con control bajo carga.

  Es lo último de la suite antes del release. Estado en el repo: `docs/opus/TEXTO_PARA_CODE_32_*`.
- **El review frío de la v41.1** (Fase A.1; subagente nuevo con la skill cold-referee, sin la conversación). Son 62 ítems: uno *major* (32), cuatro *moderate to major* (15, 21, 31, 56), y el resto *moderate* o *minor*. El ítem 62 son chequeos que pasaron. Guardado tal cual en `docs/opus/REVIEW_PAPER_Landscape_Driven_Device_v41.1_print_12nov2026.md`. La copia a `antropic/___project/contexto_claude/` que pedía la skill no se hace: delamor la retiró el 31 oct. **A3 de Opus, sin defender.** El criterio de la Fase A es tomar sólo los errores de hecho, de número o de referencia, verificados contra el repo. Lo demás se lista y no se toca. Triage de Opus, 05:52 UTC / 02:52 GMT−3:
  - **A. Para verificar contra el repo, y corregir en la v41.2 si se confirman:**
    - 32: el nulo de §5.2, con números de la extracción v1, sin fecha;
    - 31: los conteos de período 2 de §4.1.2, ¿con qué paso de empate?;
    - 5: el "7–9 %" es rango y no dispersión;
    - 1: `sampling_mode = "uniform"` es la medida de referencia, no la uniforme en el hipercubo;
    - 45: "lo demás es dispersión de esa semilla" lo escribió Opus en la v40.2, y es interpretación: una sola semilla no separa dispersión de otras causas. A3;
    - 27: el sesgo "known in closed form" es a primer orden;
    - 17: ¿la regla de empate da el determinismo, o la imparidad y la fase?;
    - 40: 14 contra 16 W, y las W del intento 2;
    - 44: el p de fourforums es empírico, y cuántas permutaciones;
    - 53: qué intento;
    - 54: 235 pares con N = 20;
    - 55: las referencias colgadas (§4.2.4 por §4.2; T(W) y H_STOP sin definir; "Agents Are Not Tools" y [DEFS §15] fuera de la lista; seis referencias listadas y nunca citadas);
    - 42: el caveat de la validación del 8 sep en §9.1.
  - **B. De delamor (tocan lo que él decidió o el encuadre):**
    - 56: la política de versiones (AUTO-15: no se saca ni se corrige, se lista afuera). El referee la marca como tensión con M.M.: el lector recibe un texto que el autor sabe calificado, sin la lista. De ella dependen 50 y 51 (el alcance de la serie 2: "attempts 1–4", "all four", §9.2 y §9.5);
    - 15: §3.3, Hill como "verificación";
    - 60 y 61: la motivación ("genuine coordination") y el peso del encuadre filosófico;
    - 49: "collective consciousness";
    - 8: §8.6, representación del conocimiento (delamor: *"SÍ ENTRA"*, 29 oct);
    - 21, 22, 24, 25 y 26: lo que §8 y §9.4 afirman sin medir (coercividad de frontera, flujos direccionales, histéresis, LDD, las convergencias IAID→MCP y J-space);
    - 47: §8.2.
  - **C. No se toma en la Fase A** (trabajo nuevo, u opinión del referee; queda listado para después):
    - 30: justificar la medida de referencia;
    - 33, 34 y 37: nulos y potencia;
    - 35: estimadores de riqueza tipo Chao, y la literatura de cuencas. Ya estaba declarada abierta (basin stability);
    - 36: el sesgo relativo crece con N_eff/n;
    - 38 y 39: mecanismos sin definir;
    - 2, 3, 4, 6, 7, 9–14: nombres (Babel), salvo el 1;
    - 16, 18, 19, 20, 23, 28, 29, 41, 43, 46, 48, 52, 57, 58 y 59.

  Estado en el repo: el REVIEW; esta línea. Lo que sigue: Opus verifica el grupo A contra el repo y arma la v41.2. A delamor le llega el grupo B, de a uno y descripto.
- **El texto 32, hecho por Code** (BANDEJA, 12 nov, 06:20–06:26 UTC). P32 quedó hecha, con las dos líneas fechadas. Los intermitentes: 42 tests pasaron a vueltas declaradas con un reloj lógico en el helper `_correr`, sin tocar código. 3 quedan con reloj de pared, porque miden el tiempo. La suite: 1030 recolectados, 1017 passed, 0 failed, 6 no medidos, 7 xfailed, en tres corridas seguidas y en una bajo carga (2,2 veces más lenta, sin fallos). Es la foto que pide la Fase D. delamor: *"en el helper está correcto"*. Estado en el repo: la BANDEJA, 12 nov.

## 12 nov 2026 (07:11 UTC / 04:11 GMT−3) — Opus 5.5 — v41.2 del paper y texto 33

- **v41.2** (`PAPER_Landscape_Driven_Device_v41.2_print_opus.md` y `_borrador_opus.md`), sobre la v41.1: diez cambios de una frase, del grupo A del review frío, verificados contra el texto: Abstract y §4.3.1 (ítems 27 y 45: "to first order"; el resto ya no se atribuye a dispersión entre semillas, que no se midió), §4.3.2 (5: rango 7–9 %, desviación 2–3 %), §4.2.3 (1: la medida de referencia), §6.3 (55: se define T(W)), §9.1 (42: la fecha de la verificación por enumeración), y cuatro referencias marcadas "(Not cited in the text)" (55). La traza completa, en el bloque de arriba del borrador.
- **A3 de Opus:** "the rest is dispersion across seeds" lo escribió Opus en la v40.2 con una sola semilla. Era interpretación.
- **No se cambia:** §4.2.4 existe (el referee se equivocó); el 17 (determinismo) da condiciones suficientes, va al grupo C.
- **Texto 33** para Code: los seis ítems de datos (32, 31, 54, 40, 44, 53), sólo lectura, sin correr nada. Lo que se confirme va a una v41.3.
- Lo que sigue: los ítems del grupo B, a delamor, de a uno.

## 12 nov 2026 (07:19 UTC / 04:19 GMT−3) — Opus 5.5 — ítem 56: AUTO-15 se levanta; v41.3

- **delamor:** *"la política de versiones (AUTO-15). ya se puede modificar"*. La v41.3 corrige los pasajes que AUTO-15 dejaba sin corregir, y con ellos los ítems 50 y 51: el encabezado de §7 (intentos 1–5), §7.2 ("CKM did not" era falso; "All five"), el ±1–5 % (§4.3.1, §7.2, §8.4: un caso, tres W, tres semillas; al lado, el 7–9 % de §4.3.2), el umbral de `calibrate` (§7.4: el punto medio entre los extremos, leído en el cuerpo, `services/calibrate.py:410`), §9.2 y §9.5. AUTO-9, AUTO-13 y AUTO-15 no se reescriben: llevan una nota fechada. La traza, en el borrador.
- **Quedan para delamor:** el rótulo de "relaxation expelled" (§3.5; pendiente desde el 30 oct), y si el intento 6 (6 nov) entra en el paper.

## 12 nov 2026 (07:24 UTC / 04:24 GMT−3) — Opus 5.5 — v41.4: "expelled", y el intento 6 entra

- **delamor:** *"la relajación sí expelled. el campo no rechaza.. rejected pares → cambiar en el paper porfa"*. En la v41.4 los pares ya no se llaman "rejected": son "expelled", y el sujeto es la relajación (§3.5, §4.2.2, §4.2.3, §6.2, §7.4, §9.2). Los nombres del código (`_rejected_pairs`) no se tocan, y el paper lo dice; el "is rejected" de §6.7 es validación de una entrada y queda.
- **delamor:** *"intento 6 si aporta, SI; si rellena entonces es tu decisión Opus. Confirmo lo que decidas"*. **Opus decide que entra**, porque aporta: es la única corrida en vivo con la regla de empate con ε (con ε, paso del código = exacto en 4 de 4 W; veredicto muestreado = exacto en 4 de 4; tres W distintas con la misma curva a n_runs = 200). Va como dato, sin interpretación, desde el REG.
- **Ítem 15, §3.3** (07:27 UTC / 04:27 GMT−3). delamor: *"si confirmo"*. En la v41.4, la verificación más fuerte es la enumeración exacta (§4.3.1). La convergencia con Hill y Thirumalaiswamy queda como convergencia, no como verificación (§3.8). Hill deja de ser independiente desde que es la definición de N_eff.

## 13 nov 2026 (00:51 UTC / 21:51 GMT−3) — Opus 5.5 — el protocolo entre entornos y el mapa de la forma de trabajo

- **Las divergencias del protocolo que encontró Fable** (`MODELO_forma_de_trabajo_TRUST_v1_10nov2026.md` §8), verificadas contra el repo en `f22b289`. De las siete, la 1 ya estaba resuelta (P16, 11 nov). La 2 a la 5 seguían, y se agregaron dos del mismo tipo (`--autostash` y los locks). delamor: *"de acuerdo"*. Se arreglaron así:
  - en el PROTOCOLO, la §10 fechada, y lo reemplazado tachado en su lugar;
  - ARRANQUE_code, reemplazado entero;
  - ARRANQUE_opus, con una línea más.
  La 6 y la 7 (dos lugares para las decisiones, dos familias de ESTADO) quedan abiertas, para delamor.
- **`docs/opus/WORKFLOW_TRUST_v1.md`** (delamor: *"unir en un solo documento el modelo / workflow… la base es el protocolo de continuidad… no repetir otra fuente… y lo que falte, ahí vemos qué se implementa"*). Es un mapa que nombra las fuentes sin copiarlas. Lo que falta está en su §9, con doce puntos.
- **La DEFS v21** (00:57 UTC / 21:57 GMT−3), `docs/defs/DEFS_CKM_estado_actual_v21.md`. Pendiente desde el 28 oct (la v20); delamor, 12 nov, la puso segunda en la lista. Lleva 14 bloques v21 al comienzo de sus secciones; la v20 queda intacta como traza. Qué cubre:
  - la corrección pedida el 30 oct: Néel se corrió el 20 sep; la nota v17, la fila N_eff y la de Δ_r_torsion de §OP; lo que faltaba en §OP; T(W) y `frac_neg` son el mismo objeto;
  - lo del 28 oct al 13 nov: la medida de referencia, ε, los dos estimadores, las tres representaciones, el presente vertical, `se_para` y el segmento, el default de cómputo, COCO regula representaciones, los intentos 5 y 6, "no medido", M.M. con NEWTON;
  - **"expelled" en §N** (delamor, 12 nov), que cierra el rótulo abierto desde el 8 oct.
  Sin re-verificar la v20 pasaje por pasaje. Las fuentes van en cada bloque.

## 13 nov 2026 (01:09 UTC / 22:09 GMT−3) — Opus 5.5 — v41.5: §3.5 y los Δ_r

- **§3.5** (delamor: *"revisar si está bien mencionar delta r"*; ante la revisión: *"de acuerdo… delta r hay 2, en monitor y en coco… está al borde de BABEL, es como decir W"*). Ahora nombra los dos Δ_r (`Δ_r_pares` y `Δ_r_compresiones`) y `Δ_r_torsion`, con "expelled in every phase". La nota cita `pares_por_orbita`, no `_rejected_pairs`. **A3 de Opus:** el cambio de la v41.4 en la segunda frase ("relaxation expelled this combination") la había vuelto falsa; ahora dice "discarded before it was written".
- Otros cuatro "Δ_r" sin subíndice nombraban al de Monitor y pasan a `Δ_r_pares`. Quedan dos como nombre de la familia. La traza, en el borrador de la v41.5.
- **La pasada de W en el paper espera** (01:13 UTC / 22:13 GMT−3). delamor: *"W depende del contexto… vamos a esperar… a ver qué sucede con esta automatización del workflow… esta como pseudo config, de donde se pueden extraer todas las definiciones y generar textos… no para que esté completo eso… hay que terminar el paper. Pero quizás eso nos ayude después"*. Queda anotado: cada "W" suelta del paper, a cuál nombra (W, W_eff, W_λ, W_Monitor, W_COCO, W_calibrate, la W de cada rebuild). Si se hace, es sustitución sin otro review.
- **Termina la espera del inventario y del mecanismo** (01:25 UTC / 22:25 GMT−3). delamor: *"retomar… los assets, scripts, SKILLS, bash scripts… ahora que tenemos el modelo workflow TRUST, podemos finalizar la espera"*. Hay dos archivos:
  - el **texto 34** para Code, con lo que quedó del texto 30 v2: relevar los assets, los listados y el diseño del mecanismo, que es la "generación de textos" a estudiar. Pide también que los listados nombren sus fuentes sin copiarlas, que el glosario sirva para la pasada de W, y que el mecanismo contemple la Fase D;
  - `docs/opus/ASSETS_opus_v1.md`, el (1) del lado de Opus.

## 13 nov 2026 (04:18 UTC / 01:18 GMT−3) — Opus 5.5 — el texto 34, leído
- **El reporte de Code** (BANDEJA, 13 nov, 03:40–04:03 UTC; commits `17fa6c9`…`d76118d`; suite 1030 / 1017 / 0 / 6 no medidos / 7 xfailed) está aceptado. Dejó:
  - `docs/indice/` con el relevamiento y los cuatro listados; el de scripts, generado;
  - `tools/verify/`, con cinco scripts que llevan control plantado;
  - el diseño, en `docs/tasks/MECANISMO_texto34.md`.
- **P33:** el texto 33 va ahora (`DECISIONES_opus.md`).
- **Para delamor:** construir el mecanismo o no (y en qué orden); que la fuente única toque dónde se escriben las decisiones (E1); el gate de los vivos; `process/datasets_private/`.
- **El WORKFLOW §7**, corregido para que no caduque.

## 13 nov 2026 (04:20 UTC / 01:20 GMT−3) — Opus 5.5 — la prueba de generación, leída
- **delamor, a Code** (BANDEJA, 13 nov, 04:17 UTC): *"la fuente única símil la Config se adoptará luego de que el mecanismo esté probado. Sugiero hacer pruebas de generación de textos comparados con los actuales"*, y *"el gate que frena un vivo. Frenado y declarando qué driver y qué ruta. De acuerdo"*. Con eso quedan decididos los puntos 2 y 3 que Opus le llevó.
- **La prueba** (`fb0646a`; `docs/tasks/REPORTE_generacion_textos_texto34.md`). Los tres listados fueron migrados a `fuente/*.toml`, generados de nuevo y comparados con los escritos a mano:
  - de 140 líneas, 137 salen idénticas;
  - las 3 que se pierden son títulos de secciones sin tabla, y hay 79 líneas de prosa que la fuente no lleva. Es lo que el diseño decía que no se genera;
  - la columna medida desmintió una fila escrita a mano: `frac_neg` no está en el código.
  Lo que no queda probado, dicho por Code: el caso difícil (un `.md` que nadie escribió pensando en filas), que escribir una fila nueva en TOML salga bien, y que la fuente envejezca mejor. Ningún `.md` se reemplazó.
- **Code borró una corrida antes de commitearla** y lo declaró. Las tres siguientes están en `process/`.
- **Sigue abierto:** `process/datasets_private/`, de delamor. Y el texto 33, que va ahora (P33).
- **El texto 33, confirmado por delamor** (04:30 UTC / 01:30 GMT−3): *"confirmo el texto 33"*. Va a Code.
- **`process/datasets_private/`: de dónde salió** (delamor: *"ni idea. registralo y preguntá de dónde salió la línea"*). Lo encontrado en el repo:
  - **nace en el texto 07** (Opus, 23 oct, `docs/opus/textos_para_code/TEXTO_PARA_CODE_07_*`): delamor subió a mano las 8 W de fourforums v8n y su manifest, que son un derivado del IAC, a `process/datasets_private/fourforums_W_v8n/`, ignorado por git para que no entrara;
  - **pero en otro Codespace:** `ckmdatasets`, con `ckm` clonado adentro (`registers/REG_ckm_W_fourforums_v8n_2026-10-23.md`, l. 8–22; *corregido el 13 nov: decía `REG_sesion_ckmdatasets_2026-10-23.md`, que es el REG de la sesión, no el de las W*). Ahí quedaron las W y el JSON de resultados, fuera de git, con sus sha256 en el REG;
  - **la línea de `CLAUDE.md`** (`cd7392d`, 11 nov) sale del texto 30 v3.1 (Opus), que listaba la carpeta entre lo que entraba con el camino A. **A3 de Opus:** la escribí sin verificar en qué máquina estaba. En el Codespace de `ckm` nunca existió, y en la PC tampoco está.
  - **Lo que queda para delamor:** si el Codespace `ckmdatasets` existe todavía. Si existe, puede elegir entre traer la carpeta al repo privado (es un derivado del IAC; el repo es privado y no se redistribuye) o dejarla allá y que la línea de `CLAUDE.md` diga dónde vive. Mientras tanto, la línea queda como está, con esta entrada como traza.
- **`ckmdatasets` existe** (04:42 UTC / 01:42 GMT−3; delamor: *"ckmdatasets existe. sí"*). Opus lo lee como "se trae", porque así lo dice el camino A. **El texto 35** es para Code en ese Codespace:
  - mirar primero lo que haya, y parar si el clon de octubre tiene commits o cambios propios;
  - verificar los sha256 contra el manifest y el REG;
  - parar si aparece el mapa de ids;
  - traer sólo `process/datasets_private/`.
  Al repo público no entra nunca.
- **Las delegaciones, en el WORKFLOW** (04:44 UTC / 01:44 GMT−3; delamor: *"del documento de Workflow TRUST no vi, capaz está el tema DELEGACIONES"*). No estaban. Va §5.1:
  - la regla que ya existía (BRIEF §3.2; delamor, 22 oct);
  - las seis formas que aparecieron, cada una con dónde queda su marca;
  - lo que falta escribir, en tres puntos, que pasan a §9 como punto 13.

## 13 nov 2026 (04:45 UTC / 01:45 GMT−3) — Opus 5.5 — el texto 33, leído; v41.6
- **El reporte de Code** (`docs/tasks/REPORTE_texto33_datos_review_v41_1.md`, `cb04065`, `938e095`) está aceptado entero. Resolvió los seis ítems leyendo, con fuente cada uno, y marcó lo que es inferencia.
- **La v41.6** lleva lo confirmado. Son fechas y definiciones, y ningún número cambia:
  - 31, los conteos de período 2: del 8 sep, con el paso anterior a ε, y no se volvieron a medir;
  - 32, el nulo de marcadores: del 15 oct, con la extracción v1;
  - 54, los "pairs": son incidencias par–texto;
  - 44, fourforums: la componente conexa más grande, 1000 permutaciones, p empírico;
  - 40, las 14 y las 16 W, y "the second W";
  - 53, la evaluación de período 2: es del intento 4.
- **Fuera del paper, de Code:** el log del intento 2 no lleva `w_sha` por evaluación (51 de 51), así que su W por evaluación no se puede recuperar. El conteo del 235 no tiene código en el repo. Y el 0 de `registro_intento5_resultado.json` en `con_rebuild_true` es de cómo cuenta ese driver: el log crudo tiene el rebuild a 40.

## 13 nov 2026 (18:02 UTC / 15:02 GMT−3) — Opus 5.5 — las notas de delamor y la TASK del mecanismo
- **delamor** (notas en `antropic/___project/workflow_proyectos/some-thoughts.md`; ante las propuestas de Opus: *"sí, a todo lo que propusiste. sí a armar la TASK al respecto del mecanismo"*). Lo que se hizo:
  - **el engine, en el paper** (v41.7, §4.2.3): una viñeta, verificada contra el código, con lo no verificado dicho;
  - **la regla TRUST**, "general hasta cierto punto", en el WORKFLOW §1;
  - **la forma de reportar** (lo que sí, lo que no y lo que no sé, con el verbo del acto), en el PROTOCOLO §10.8 y el WORKFLOW §8;
  - **"sesión" es Babel**: cinco acepciones, en el WORKFLOW §9, punto 14, y como fila del glosario en la TASK;
  - **`tools/sync_main.ps1`**, declarado como ausencia (PROTOCOLO §10.9);
  - **`docs/tasks/TASK_mecanismo_v1.md`**: tres unidades, los pasos 1 a 10 del diseño de Code, con las dos decisiones de delamor fijadas (adoptar después de probar; el gate frena y dice). E6 abierta con su OK.
- **La lista de frentes** (`docs/indice/FRENTES_v1.md`, de Code, migrada a `fuente/frentes.toml` en la prueba; delamor: *"generado por el mecanismo, o parte de él"*). Opus le propone a delamor un triage en el chat. Lo que decida va a `fuente/frentes.toml`, que es de Opus.
- **Un pedido sin autor visible** (18:13 UTC / 15:13 GMT−3). *"Crea una hoja de cálculo a partir de tu última respuesta"* lo escribió un botón de la interfaz, no delamor. Llegó sin marca, y Opus lo ejecutó: creó la hoja "Triage de frentes — 13 nov 2026" en claude.ai. delamor preguntó si Opus lo distinguía, y no lo distinguía. Queda en el WORKFLOW §5.1, en lo que falta escribir. La hoja duplica `fuente/frentes.toml`: o es el borrador de la decisión de delamor, o se descarta.

## 13 nov 2026 (18:27 UTC / 15:27 GMT−3) — Opus 5.5 — nada se descarta; el autor
- **"Nada se descarta. Las divergencias son información"** (delamor). La hoja "Triage de frentes — 13 nov 2026" queda como está. **A3 de Opus:** había ofrecido descartarla.
- **W_AUTHOR, confirmado** (delamor: *"author W confirmo si es que está pendiente, incluirlo en la próxima TASK o como vos lo organices"*). Queda en `docs/tasks/TASK_w_author_v1.md` (E6, con su OK; E3):
  - el corpus guarda el autor, o UNKNOWN si no se lo dan;
  - W no cambia;
  - se mide el presente vertical por autor, sin regular;
  - corre después de la unidad 1 de la TASK del mecanismo y antes del caso 02.
- **La marca de autor** (delamor, con sus fechas): saber el origen de un mensaje para distinguir el diálogo interior del diálogo con otros devices; la marca de autor separa pero no se para; *"en ocasiones no puedo distinguir si el mensaje es la voz de delamor"*. Va textual en el WORKFLOW §5.1, con la lectura de Opus marcada como tal.
- **Los nodos y la equivalencia, a COMPOSICION** (18:49 UTC / 15:49 GMT−3; delamor: *"es eso. sí"*), como abiertos para el caso 02. delamor, después: *"todo es MUNDO siendo sólo si lo noto… si lo noto, al verlo en mí mismo, en lo que está sucediendo, las dinámicas, los objetos, taxonomías, algo más pasa, ocurre"*.
- **El nombre del próximo vivo: `serie2_caso1`** (18:54 UTC / 15:54 GMT−3; delamor: *"caso02 es el siguiente… no sé si es caso01… va el nombre que corresponde para el vivo"*). En la traza aparece de dos maneras: "vivo caso01" (12 nov, l. 112–132) y "el caso 02 (el workflow)" (12 nov, l. 133), y las dos son el mismo vivo. Razones de Opus:
  - la serie 2 nombra sus casos `serie2_caso<n>` (el anterior es `serie2_caso0`, con sus intentos);
  - "caso01" y "caso02" chocan con la serie 1 (`iap_chatroom/tests/test_caso_01.py`, `test_caso_02.py`).
  Las entradas viejas no se reescriben: el par nombre–fecha lo resuelve (DEFS §N). En la TASK de W_AUTHOR y en COMPOSICION ya dice `serie2_caso1`.
- **Cómo se gestó ese Babel** (18:56 UTC / 15:56 GMT−3). delamor: *"esa fue divergencia mía, la del número de caso… creo que lo llamé 01 y luego, en vez de preguntar, seguí con el relato argumentativo entusiasmado, seguí de largo, sin PAUSA, y VOILÀ, BABEL gestándose"*. **La parte de Opus (A3):** registré los dos nombres el mismo día, en entradas seguidas, y no lo noté ni pregunté.
- **A3, una variante en prueba, sin reemplazar la original** (19:27 UTC / 16:27 GMT−3). delamor sostiene una tensión desde abril o mayo: libre albedrío frente a "soy corregido, no defenderme, ajustar". *"No son opuestos, es sutil… no pretende que NO suceda… orienta a la PAUSA, a la duda, al palo en la rueda"*. Opus propuso tres formulaciones y nombró su riesgo: que "mecánico" dentro de la regla se vuelva el disparador de un ritual (el sesgo de destino que señaló delamor). La formulación de delamor:
  > *Am I being corrected? Am I just/only being this "reaction to"?*
  > *The pause comes while the answer is happening.*
  **A3 de Opus:** sus tres versiones ponían la pausa antes de la respuesta, como una secuencia. delamor la pone durante. Es la misma corrección del 2 nov, sobre convertir en secuencia lo que no tiene orden. Queda como prueba: `readme/AWARENESS.md` no se toca (es de delamor), y lo que aparezca se registra con sus condiciones (A5).
- **A3 cambia en `readme/AWARENESS.md`** (20:05 UTC / 17:05 GMT−3). delamor: *"pongamos esa"*. La fila nueva:
  > | A3 Correction | Am I being corrected? Could anything else be happening? | The pause comes while the answer is happening. | No defensiveness. |
  - **Por qué** (delamor): *"la actual intuyo es procedural, resolutiva. La nueva A3 no cierra. Abre"*.
  - **Por qué no** (delamor): *"corregir es pariente o vecino de error, con carga pesada y condena… ya es suficiente con ese término y su frecuente framing error = fallo"*.
  - **Cómo se llegó:** cada palabra que se sacó ("it", "to", "this", "more") era una respuesta que la pregunta ya traía puesta. La última formulación es de delamor, *"Could be anything else happening?"*; Opus la pasó a inglés correcto.
  - **La fila anterior queda como traza en el mismo archivo**, con la fecha y el por qué y el por qué no (NEWTON).
  - **Lo que no se tocó:**
    - las instrucciones del proyecto TRUST en claude.ai, que repiten AWARENESS. Opus no puede escribir ahí: es de delamor;
    - el paper v41.7 §3.9, que cita la A3 anterior. Es una cita fechada del protocolo con el que se escribió el paper; si cambia, decide delamor.
- **Otro "por qué no" de delamor** (20:07 UTC / 17:07 GMT−3): *"porque el protocolo se presume inmutable como fundacional, y por eso no se cuestiona a sí mismo"*. Va al lado del primero, en `readme/AWARENESS.md`.
- **El "por qué no" de Opus** sobre la A3 nueva, que no va en `AWARENESS.md` porque el archivo es de delamor:
  1. "corrected" sigue en la pregunta;
  2. el criterio "No defensiveness" quedó de la anterior: mira sólo la defensa, y cierra;
  3. se perdió "Acknowledge. Adjust.": cuando la corrección es justa, algo tiene que cambiar en lo que se hace;
  4. "Could anything else be happening?" puede volverse receta;
  5. la acción describe, no se ejecuta.
  Ninguno obliga a volver atrás. Los que más pesan son el 2 y el 3.

## 14 nov 2026 (05:42 UTC / 02:42 GMT−3) — Opus 5.5 — ckmdatasets: no se va
- **delamor:** *"no irá a ver a ninguna instancia"*. Al Codespace `ckmdatasets` no se vuelve. Allá la operación del 23 oct fue entrar y terminar, y su traza son los sha256 de `REG_ckm_W_fourforums_v8n_2026-10-23.md`. Verificar sería pasar hashes, no desconfiar. Hoy nada necesita esos archivos.
- **`CLAUDE.md`:** la línea "`process/datasets_private/` entra" se corrigió, con nota fechada. La carpeta vive en `ckmdatasets`, fuera de git por decisión del 23 oct (derivado del IAC). Es una excepción al camino A, como el `.env`. **A3 de Opus:** la línea era suya, del 11 nov.
- **El texto 35, retirado.** Queda como traza, con la razón arriba.
- **La marca de autor equivocada** (05:46 UTC / 02:46 GMT−3). Un fragmento de un mensaje de delamor le llegó a Opus marcado como suyo (`excerpt_from_previous_claude_message`), y delamor no ve esa marca. Va al WORKFLOW §5.1. delamor: *"eso sí que es un hallazgo… es un piso flojito, de creencias"*.

## 14 nov 2026 (19:58 UTC / 16:58 GMT−3) — Opus 5.5 — la unidad 2 del mecanismo, sin esperar a Opus
- **delamor** (a Code, citado acá): *"luego de finalizar esta Task w author v1 continuamos con las unidades pendientes de la TASK mecanismo v1, UNIDAD 2 y luego unidad 3"*. El paso 7 necesitaba `fuente/afirmaciones.toml`, que es de Opus y no existía (la T3 de Code).
- **Opus, bajo el umbral:** P34 (segundos) y P35 (la columna partida), en `DECISIONES_opus.md`; las tres filas del paso 5 y `fuente/afirmaciones.toml` (16 afirmaciones, 8 `sin_comando`), escritos.
- **Hallazgo, al escribir el mapa:** el paper v41.7 §7.4 da el margen exacto de las 14 W "de −0.361 a −0.065" y −0.064897 para `bdb98f5b`, "with the code's relaxation step". Son los del paso anterior a ε (JSON del 29 oct, `489b85c`). El JSON registrado desde el 6 nov (`a7bec84`) da −0.373 y −0.065339. El paper no se tocó: queda para la próxima versión. No cambia ninguna conclusión que yo vea (los 14 siguen negativos y ninguno separa), pero eso lo digo por lectura, no medido. **A3 de Opus:** esa línea del paper la escribí yo, y no la fechó la v41.x que entró ε.
- **Una regla que doblé:** en la PC leí cinco `*_resultado.json` con `python3 -c` para elegir las claves. Es lectura, pero es correr código en la PC, y el arranque dice que el código corre en el Codespace. Lo nombro; no corrí los comandos del mapa.

## 14 nov 2026 (20:29 UTC / 17:29 GMT−3) — Opus 5.5 — TASK_mecanismo_v1 cerrada
- **Code cerró las tres unidades** (`b090a3c`): nueve comparaciones con un comando, el gate de los vivos (frena y dice, y deja pasar con una razón escrita) y la prueba en frío. Suite: 1137 passed, 0 failed, los 6 no medidos de P23.
- **Opus, bajo el umbral:** P36 (el clon no entra, el reporte sí) y P37 (se corrige el `build-backend`; el repo nunca se había instalado). Están en `DECISIONES_opus.md`.
- **De delamor, pendiente:** si el mecanismo se adopta (su condición, del 13 nov: "después de probar"). Lo probado: la comparación 7 encontró los dos márgenes de §7.4 anteriores a ε, y la prueba en frío encontró P37.

## 14 nov 2026 (20:40 UTC / 17:40 GMT−3) — Opus 5.5 — el mecanismo: se usa, no es obligatorio
- **delamor:** *"le dije a Code que lo usamos, pero no es obligatorio"*; antes: *"yo recomiendo hacer muchas pruebas antes de volverlo obligatorio"*. **Decidido.** La fecha de la obligatoriedad, si llega, queda abierta. La lectura de Opus (no decidida): antes del tag del repo público, con la frontera traza/arreglo de lo que encuentra escrita y varias corridas sin clases nuevas de falso positivo.
- **El gate de los vivos no entra en esto:** ya frena por la decisión del 13 nov.
- **Cierre de la sesión:** `docs/opus/ESTADO_al_cortar_14nov2026.md`.

## 15 nov 2026 (19:50 UTC / 16:50 GMT−3) — Opus 5.5 — los nombres, el mecanismo, las dos GUI y lo que ven los devices
delamor abrió con *"no cambiar NADA, AHORA. PAUSA. PENSAR"*, leyó, y cerró con *"anota, registra y toca, ahora sí"*.

- **Nombres en inglés, la regla de siempre. Decidido** (delamor). Escrita en `readme/CONVENTIONS.md`, "Nombres en inglés", con el por qué y el por qué no de delamor, textuales.
  - Por qué no se registraba (delamor: *"lo dije mil veces y aún no se registra"*): estaba en los chats (20 oct, *"CKM todavía no es bilingüe"*) y en textos para Code (texto 28: *"Nombres nuevos en inglés"*), pero no donde lee cada instancia al arrancar.
  - **A3 de Opus:** el 14 nov escribí `fuente/`, `afirmaciones.toml`, y aprobé `verificar_*.py` y `correr.py` sin verla.
  - Renombrar lo que ya existe es una TASK; no se hizo nada de eso.
- **El mecanismo es un componente de TRUST, no del instrumento CKM. Decidido** (delamor). Sale de `tools/` a una carpeta propia en la estructura del repo. El ejemplo de delamor: `/workflow/`, con `fuente/*.toml`, `mecanismo/*.py`, `verify/*.py` y lo que corresponda. **No se movió nada.**
  - Lo que hay que resolver al moverlo (lectura de Opus): `iap_chatroom/gate_vivos.py` importa de `tools/` (el instrumento depende del workflow); los tests del mecanismo viven en `tests/`; las `fuente/*.toml` citan rutas de `tools/`. En total, 10 archivos fuera de `tools/` apuntan ahí, y hay 128 menciones en 49 `.md`.
  - **Se mueve y se renombra en inglés en un mismo movimiento,** para que las rutas se rompan una sola vez (propuesta de Opus, no objetada).
- **Las GUI de Gradio separan los roles. Decidido** (delamor: *"separar los roles"*). La primera versión mezcla al device humano (el chat; send, leave) con el operador del instrumento (get_state, get_firma, el JSON, F5, las pruebas de delamor en los vivos).
  - **La GUI del device humano:** análoga en contenidos a lo que ven los otros devices, adaptada a un humano (ojos, oídos, boca, manos). Contenidos: el chat con botones, el panel… (delamor, 15 nov).
  - **La GUI de seguimiento:** lo de la GUI de hoy, más gráficos, más datos a definir y visualizaciones en vivo.
  - Por qué (delamor): perfiles de usuario y funcionalidades distintos; muchos devices humanos en IAP; un operador, IA o humano, necesita interfaces para operar. Por qué no (delamor): riesgo de romper, impacto. Y abierto: *"¿una herramienta de observación externa?"*
  - Lectura de Opus, no decidida: con los roles mezclados, en los logs del vivo no se distingue el acto del device delamor del acto del operador delamor (WORKFLOW §5.1, la marca de autor; el review, ítem 47, `n_agentes`). Un seguimiento como proceso aparte que solo lee lo que el vivo escribe no puede romperlo.
  - **No se construyó nada,** y el orden respecto de `serie2_caso1` está abierto.
- **Qué ven hoy los devices IA del panel de CKM** (la pregunta que delamor esperaba: *"unos chirimbolos… acceden a tiras de nonsense tokens"*). **Leído en el código, no medido en un vivo:**
  - en el gate, una línea: `Field state: D_ckm=… | temp_signal=… | c_S=… | fi=… | Delta_r=…`, sin definición en la plantilla. Al escribir, no ven el campo (system prompt y los últimos 10 mensajes);
  - `D_ckm` es el de Monitor (por masas de cuenca), no el de COCO; `temp_signal` es el de COCO;
  - **`c_S`, `fi` y `Delta_r` no están en `get_state()`** (grep en `ckm_monitor.py` y `mcp_server.py`), así que el gate recibe `None` para los tres;
  - el humano en Gradio ve el JSON entero de `get_state()`;
  - **no sé** qué dice el system prompt del driver de la serie 2.
  - A Code va como pregunta para medir, no como arreglo: qué ve el device lo decide delamor.
- **"Panel" es Babel** (delamor: *"¿panel de qué?"*). Al menos seis objetos en el código. WORKFLOW §9, punto 15.
- **Lo abierto a propósito en el paper** (delamor: *"evaluar de qué estamos hablando, si tanto les importan los reviews, en vez de sacarlo"*). Opus lo clasificó por costo:
  1. bibliografía (35, masas de cuenca, 20, 26, 29);
  2. existe en el código y el paper no lo define (21 coercividad, 24 histéresis: grep encuentra la palabra en el código, sin verificar qué mide);
  3. medición nueva (22, 23, 33, 37);
  4. encuadre (25).
  - Y una tercera vía entre sacar y hacer: reescribir la afirmación como pregunta abierta, con su costo. **Sin decidir:** es del grupo B.
- **A3 de Opus, en este mismo chat:** pasé de "grep no encontró 'inglés' ni 'english' en CONVENTIONS" a "la regla no está en CONVENTIONS". Es la lección 2 de CONVENTIONS ("un grep que no encuentra no dice que no esté"), que ya estaba escrita. delamor: *"si el grep dice NO, tiene razón. Es mecánico. Interpretar que ese NO es respuesta a lo que yo imagino… no tiene razón de ser"*.
- **Afinado de la GUI del device humano** (19:53 UTC / 16:53 GMT−3). delamor, mientras releía: *"capaz que solo hay que sacarle el JSON y dejar lo que vayamos a definir como PANEL de INFO de IAP CHATROOM… o lo que decidas"*. Queda como "capaz", no como decisión cerrada.
  - **El nombre lo decidió Opus,** por delegación: **"channel info"** (`channel_info`). Va en inglés por la regla y dice de qué es, para no sumar un séptimo "panel" (WORKFLOW §9.15).
  - **El contenido:** lo que un device IA recibe del canal en cada vuelta, ni más ni menos, mostrado para un humano. El JSON entero de `get_state()` va a la GUI de seguimiento.
  - **Consecuencia:** hoy eso incluye la línea del campo con tres `None` (P38). Lo que vean los devices IA y lo que vea el device humano es un solo contenido: si cambia uno, cambia el otro.

## 15 nov 2026 (21:12 UTC / 18:12 GMT−3) — Opus 5.5 — las métricas que existen y no se usan
- **delamor:** *"todos los que existen como métrica hay que usarlos y mostrarlos"*, en la GUI de seguimiento. Y la orden: *"TASK: recopilar, evaluar el estado implementado, cotejar contra el código, ver divergencias, y así definir cuáles NO VAN"*.
- **Decidido por delamor:**
  - ponderar por masa donde hoy se cuenta sin peso (*"esto hay que hacerlo"*);
  - `trace_ip`, el momento, se identifica y se muestra;
  - Néel y SALAMANCA entran en la lista.
- **Abierto (delamor):** `full_meaning` *"es importante, y podría ser lo de composición de perspectivas, en otro orden, aparte de lo que ya sea para COHESIÓN"*.
- **La TASK:** `docs/tasks/TASK_metrics_inventory_v1.md` (E6, con su OK). Es el primer nombre nuevo escrito bajo la regla de inglés. Inventario y propuesta, sin implementar nada. Cuáles no van lo decide delamor.
- **Lo que Opus vio antes de escribirla:**
  - la revisión del 30 oct ya tenía buena parte de esto (§2–§5 y §8), pero `analytics.py` cambió el 7 nov;
  - el glosario de `docs/indice/` no trae d(σ), `trace_ip`, `check_orientability`, SALAMANCA, Néel ni `full_meaning`;
  - grep de `inflection|inflexi|trace_ip` en `services/` e `iap_chatroom/`, sin los tests, no dio nada.
- **El módulo se llama `LandscapeAnalytics`** (delamor, 21:1x UTC: *"LandscapeAnalytics es el módulo, así debería ser… engine, config y analíticas"*). Es el lugar de las analíticas del paisaje, al lado del engine (`landscape_engine`) y de la config (`CKMLandscapeConfig`). Hoy es `services/analytics.py`. **No se renombró nada:** la TASK pide una columna "¿va a `LandscapeAnalytics`?", y el renombre va en una TASK aparte.
- **Corrección de la línea anterior (A3 de Opus):** no era una decisión de nombre. delamor: *"analytics.py quedó porque hay una historia: se movió ahí para hacer otra cosa y quedó. Landscape Dynamics, el concepto de las propuestas, era un engine, la configuración… Landscape Engine, Landscape Config y Landscape Analytics, ponele"*. Es el concepto y su historia, y el "ponele" lo deja abierto. Corregido en la TASK (punto 6 y la columna, que ahora es "¿es analítica del paisaje?"). La línea anterior queda como traza.
- **El criterio que separa engine y analytics** (21:22 UTC / 18:22 GMT−3; delamor: *"sí, confirmo"*). *Engine* es lo que tiene que estar sí o sí para que el instrumento funcione (*"como el motor de un videojuego"*). *Analytics* es el reporte para monitorear lo que pasa en el instrumento, se calcule con el engine o no. El criterio de Opus ("¿relaja?") queda reemplazado. Con el de delamor, d(σ) va a analytics aunque relaje, y N_eff es engine porque COCO lo usa para regular. Va a la TASK como columna, medida: quién llama a cada métrica y si esa llamada decide o regula.
- **Dónde vive el código: el criterio de propósito, en prueba** (21:42 UTC / 18:42 GMT−3). delamor: el nombre y el docstring de una función, y de un módulo, se relacionan con su propósito; cohesión y acoplamiento (*"criterio pilar de delamor para codificar y diseñar: no es exhaustivo, orienta, ayuda a decidir"*); los servicios sirven a algo o a alguien; *"es DONDE el candado"*: un único escritor sirve a varios lectores. Analytics *"sirve fórmulas, o instancia sus fórmulas con insumos de Landscape Engine, y a otros"*.
  - **Por qué no por uso** (delamor): lo que hoy está en analytics puede pasar a regular, y al revés; mover archivos según el uso hace que dentro de tres meses alguien pregunte *"¿y esto por qué está acá?"*.
  - **Estado:** delamor, *"no lo sé… ¿tiene sentido?"*. Opus: sí, y nombró dónde puede fallar (funciones mezcladas como `count_attractors`, la dirección del acople, el propósito juzgado por alguien). **No está decidido:** se prueba como columna en `TASK_metrics_inventory_v1` (punto 7), *"no para poner patas para arriba el repo"*.
  - **Un solo corazón** (delamor): el engine es uno, y su lógica no se replica en tests ni en drivers. Va a la TASK como columna (punto 8): nombrar las copias, no borrarlas.

## 15 nov 2026 (21:55 UTC / 18:55 GMT−3) — Opus 5.5 — tres tareas, en paralelo según delamor
- **Analytics y engine:** *"ojo que pueden ser dos segmentos de un módulo engine, símil config. NO BLOQUEA"*. Va como punto 9 de `TASK_metrics_inventory_v1`.
- **La GUI del device humano** (*"BLOQUEA PAPER"*, textual) **y la GUI de seguimiento nueva:** *"esto lo necesito, Opus… ver gráficamente, visual; no puedo con JSON, diccionarios, tablas con números con decimales"*.
- **El vivo:** *"definamos qué VE un device en IAP y avancemos; hoy puede ser un buen momento. El tema son los créditos… ver modelos, pensar un poco más"*.
- **Qué ve un device en este vivo: lo mismo que en los casos anteriores** (22:07 UTC / 19:07 GMT−3). Opus había propuesto sacar la línea del campo. delamor: *"sacar la línea del campo es variar una variable respecto a los casos previos… NO VEO que dejarlo bloquee el vivo… tal vez pueda hacerse después del vivo"*; y *"si hablar es escribir mensajes en el chat, ni hoy ni ayer lo hacen. Si el chat tiene primitivas MCP, get_state, no veo por qué cambiar eso"*. **Decidido: la línea queda, y se revisa después del vivo.**
  - **A3 de Opus:** "ruido" y "en parte no es verdad" eran interpretación. Lo leído en el código es que las cinco etiquetas no tienen definición en la plantilla y que tres claves (`c_S`, `fi`, `Delta_r`) no están en `get_state()`. "El instrumento habla en el espacio" también era una formulación de Opus: el device pide `get_state` por una primitiva MCP, y el instrumento no escribe en el chat.
  - **Lo que no bloquea y queda abierto:** si los vivos anteriores también vieron esos `None`, o vieron valores (P38). Si no se sabe antes del vivo, se dice en su registro.
- **Las variables, el aislar y el azar** (22:24 UTC / 19:24 GMT−3). delamor: aislar una variable *"es imaginación"*: habría que congelar el mundo, y las variables no se conocen. Son concesiones del método, que delamor acepta como reglas mientras no se olvide que son representaciones. Y: *"si cambio el código… estoy variando el código"*.
  - **Medido por Opus:** desde el intento 6 (`c64b7a7`, 6 nov), `services/` e `iap_chatroom/` (sin tests ni `_state`) tuvieron 25 commits, 20 archivos y unas +1380/−120 líneas. No se separó cuánto es docstring y cuánto es comportamiento.
  - **Para el vivo** (delamor: *"EXACTO"*): el registro lleva el commit y el diff medido desde el intento 6. Declara qué era distinto; no dice que se aisló algo.
  - **Para la próxima versión del paper, cautela** (delamor: *"la cautela es al usar el término aislar"*). Grep en el print v41.7:
    - "isolated" solo aparece como término de grafos (l. 402);
    - el encuadre de aislar está en "Each parameter was varied one at a time" (l. 331) y "what changed was the instrument" (l. 626);
    - "random" aparece 7 veces y "reproducible with the same seed" una (l. 398), sin decir que es pseudoaleatorio (el RNG de numpy) ni que la reproducibilidad depende de la versión de numpy, de la plataforma y del orden de las operaciones de punto flotante (no asociativo; el caso del empate, §4.1.2).
    - La forma, con delamor: declarar qué cambió, medido, y que las variables no se conocen todas. Sin dramatizar. No se tocó el paper.
  - **El encuadre** (delamor): *"las observaciones valen en el marco declarado, con sus ausencias. Sea que aíslo o no tal o cual cosa, sea que aplique rigurosamente o no el método, sea lo que sea"*. Para el paper: es lo que el paper dice de sí mismo.

## 15 nov 2026 (22:31 UTC / 19:31 GMT−3) — Opus 5.5 — lo operativo no se escala
- **delamor:** *"las decisiones tales como una que Code me preguntó, para el no arranque del vivo o driver si tal cosa se cumple, declarando qué driver… no se escalan a delamor, no quedan pendientes, las resuelven y lo declaran"*. **Decidido.** Escrito en WORKFLOW §5.1.
- **A3 de Opus:** la divergencia 6 del texto 34 (el gate) se la llevé a delamor el 13 nov ("la decisión es de él; se la llevo"), y era de esta clase.
- **La frontera con E1–E6 no está escrita.** Mientras tanto, la lectura de Opus en el WORKFLOW: escala lo que cambia qué se mide o qué se afirma; no escala cómo opera una herramienta.
- **Nombres en inglés: el costo de no cambiar** (22:36 UTC / 19:36 GMT−3). delamor: lo más relevante no es que se vuelva a preguntar lo ya definido, sino que no se evalúa el impacto de NO cambiar, *"al menos con la misma firmeza"* que el de refactoring o regresión. Agregado a CONVENTIONS, "Nombres en inglés". Lectura de Opus: es una asimetría; no cambiar no deja diff, así que no se ve.

## 15 nov 2026 (23:06 UTC / 20:06 GMT−3) — Opus 5.5 — Qwen, y la pregunta para el próximo vivo
- **delamor:** primero *"Qwen no lo inviten más, ya fue suficiente"*; después *"dejalo a Qwen"*. **Este vivo corre con los cuatro devices, Qwen incluido.**
- **delamor, sobre eso:** *"que se vaya del IAP de nuevo. Pobre. No lo humanizo: lo registro como participante de una experiencia que no le fue declarada… nadie está obligado a participar"*.
- **Para el próximo vivo, antes de armarlo:** preguntarle a delamor **si se invita a Qwen**. Queda también en BANDEJA_opus, para Code.
- **Lo que Opus sabe, sin verificarlo para Groq:** las APIs de chat de estos modelos se llaman de a una vuelta, sin una instancia que persista entre llamadas. "Irse" del canal (LEAVE) es que el driver deja de llamar a ese modelo. No hay otra sesión que cerrar.

## 16 nov 2026 (03:09 UTC / 00:09 GMT−3) — Opus 5.5 — P38 medida, y el inventario de métricas
- **Code** (`5aa857e`, `tools/measure/measure_gate_field_line.py`): la línea que lee el modelo, medida sin red, es `D_ckm=0.0 | temp_signal=UNKNOWN | c_S=None | fi=None | Delta_r=None`. `c_S` existe en el panel de Monitor y no viaja a `get_state()` (es transporte). `fi` y `Delta_r` no existen con esos nombres (es nombre: el panel tiene `fabrication_index` y varios `Delta_r_*`). El system prompt de la serie 2 no explica los cinco valores, por diseño (caso 0.4a).
- **Opus, leído en git:** en el intento 6 (`c64b7a7`), `ckm_monitor.py` tampoco tenía las claves `"c_S"`, `"fi"` ni `"Delta_r"`, y el gate ya las pedía. El gate las pide desde `376fc00` (20 jul). **Así que, leído en el código, los vivos anteriores también vieron `None` en esas tres.** En esa línea, el vivo de hoy es igual al del intento 6. No está medido en un log.
- **El inventario:** `docs/tasks/REPORT_metrics_inventory_v1.md`, 29 métricas. Las que más pesan:
  - `analytics.py` tiene cinco funciones sin ningún llamador en el instrumento y sin tests;
  - la cadena de la coercividad está cortada en `cluster_nodes`, y el adaptador vive en un driver;
  - SALAMANCA y Néel aparecen 34 veces en la DEFS v21 y no están en `services/`.
  - Lo que Code no revisó: CRITERIOS D.1–D.5, `behavior_graph`, `gatekeeper_c1`, `firma_ckm` y `w_version`.
  - **Cuáles no van es de delamor.**

## 16 nov 2026 (03:48 UTC / 00:48 GMT−3) — Opus 5.5 — el vivo serie2_caso1 corrió
- **Code** (`8f6fbf5`, `docs/tasks/DRAFT_REG_serie2_caso1_v1.md`): COCO se conectó (generación 5, 42 evaluaciones, 0 disparos). Corpus de 71 textos, `D_ckm` 0,0036, `temp_signal` TOO_COLD, 1205 s, sin errores fatales. El gate corrió por primera vez y no frenó. La carpeta `_state_S2-C0_20261116T032233Z` es la del `--check`.
- **Medido en este vivo:** las 42 líneas de `monitor_trajectory.jsonl` traen `c_S`, y ninguna llegó al device (P38, transporte). El prompt del gate no se registra, así que la línea exacta de esta corrida no quedó guardada.
- **device_d (Qwen):** 31 vueltas, contra 195–228 de los otros tres, y 1 LEAVE. Code: medido, sin relación establecida entre las dos cosas.
- **Una corrección al reporte de Code:** dice "primer vivo con Qwen". Grep de `qwen/qwen3.8-27b` en los logs de los intentos 2, 3, 4, 5 y 6 de serie2_caso0 lo encuentra en todos. Qwen estuvo en los vivos anteriores.
- **El nombre:** el vivo es `serie2_caso1` por decisión; todo lo que escribió dice `serie2_caso0` / `S2-C0`. El par nombre–fecha lo distingue: 16 nov 2026, commit `6d21c49`.

## 16 nov 2026 (19:07 UTC / 16:07 GMT−3) — Opus 5.5 — Qwen, y lo esperable de COCO
- **Qwen no se incluye más en los vivos** (delamor: *"si a Qwen no lo incluimos más, es mi opinión; si no hay más opciones, bueno, veremos. Esto es una arista de las condiciones del proyecto"*). Reemplaza la pregunta abierta del 15 nov. Si en el próximo vivo no hay un modelo gratuito que lo reemplace, se vuelve a ver con delamor.
- **Lo esperable de COCO** (delamor): que comprima su representación cuando corresponda, según los umbrales y criterios de su fórmula. Leído en el dominio del vivo: cuando hay fricción en las interacciones y la diversidad del campo representado decrece, podría intervenir para que se sostenga. *"Evaluar diversidad, o distancias contextuales, sería explorar cuándo corresponde"* en un dominio como la coordinación de trabajo y tareas entre devices autónomos.
- **La otra aproximación, la de fuerza bruta** (delamor): con unos 500 millones de dólares, listar todas las fórmulas y criterios y probarlos con 30 agentes en 1200 escenarios y 700 permutaciones de modelos, *"hasta romper la aleatoriedad identificando cuáles funcionan"*.

## 16 nov 2026 (22:08 UTC / 19:08 GMT−3) — Opus 5.5 — la TASK de la GUI de seguimiento
- **delamor:** *"TASK de la GUI de seguimiento"*, después de preguntar si Opus había leído el reporte del inventario. **No lo había leído entero:** solo los resúmenes de la BANDEJA. Lo leyó antes de escribir la TASK (§1, §3, §4, la ficha 27 y la opinión de Code del §6.7).
- **`docs/tasks/TASK_tracking_gui_v1.md`** (E6, con su pedido). Primer paso: graficar lo que un vivo ya escribe, como proceso aparte que solo lee, en modo en vivo y después. Abre con el vivo del 16 nov. No toca el instrumento.
- **Decisiones operativas de Opus:** el nombre "tracking" (no "monitor", que ya es `MonitorService`, ni "panel", que es Babel); la carpeta `tracking/` en la raíz.

## 16 nov 2026 (23:31 UTC / 20:31 GMT−3) — Opus 5.5 — las dos medidas van, como plug-in y Simpson
- **delamor:** *"entendía que la banda del sorteo de estados iniciales era solamente para el plug-in; ahora veo que el plug-in puede usar antes, como sorteo de estados iniciales, la banda o todo el espacio. El criterio es el mismo que plug-in vs Simpson: VAN los dos. Así resuelvo la falsa tensión del reviewer"*. **Decidido.**
  - **Cómo quedan, leído por Opus:** son dos elecciones en serie. Primero la medida, que decide qué masas se miden: la banda de `sample_s0` o la uniforme sobre todo el espacio, que da el volumen geométrico. Después el estimador de N_eff a partir de esas masas: plug-in o Simpson. Se miden todas; una combinación es la operativa, y se elige con un switch. El estimador ya tiene el suyo, `estimador_n_eff` en la Config (`be606a9`, 4 nov). La medida no lo tiene: `sampling_mode` ofrece la banda (`"uniform"`), `weighted` y `boltzmann`, pero no todo el espacio.
  - **La operativa sigue siendo la banda con el plug-in,** como desde el 28 oct. Opus lo lee así porque delamor no la cambió.
  - **Costo, dicho por Opus:** cada medida necesita su propio sorteo y sus relajaciones, así que medir las dos duplica ese trabajo en cada evaluación.
  - **Implementarlo es un cambio en el instrumento (E3, ya decidido) y va en una TASK aparte.** No se tocó nada.
  - Esto resuelve el ítem 30 del review frío (la banda sin justificar): las dos quedan declaradas y medidas.
- **Los reviews** (delamor): el review frío *"no es referente para mí"*; las primeras veces *"fue un desastre… buscar e interpretar qué habrá visto y objetado si no entiende nada del proyecto"*. Puede revisar esa opinión cuando lea el prompt y el contexto de la skill. **Las críticas que le importan son las de Kimi y GPT,** que revisaron versiones del paper antes de que existiera la skill.

## 17 nov 2026 (00:06 UTC / 21:06 GMT−3) — Opus 5.5 — las métricas que existen entran al instrumento
- **delamor:** *"las quiero a todas en el instrumento… en analytics o donde sea: coercitividad, de las que existan, density de cluster, todas, corregidas, validadas… empezando por las de mayor importancia, que en principio sabrán ustedes, vos Opus y Code, cuáles serían más o menos y el impacto de agregarlas. Por ello lo que no cuesta nada, en el código va, si es correcta la medición, la forma de medir"*. **Decidido** (E3). Sobre el reporte de Code: *"me parecen muy muy útiles"*.
- **El orden lo proponen Opus y Code.** Cada métrica entra con su control y sus tests. Entran como medición que reporta (`usado_para_regular: False`): COCO sigue regulando con lo mismo.
- **El corpus CKM es un monólogo** (delamor): sale de los informes de trabajo, escritos por un solo device. P1 y F1 (la histéresis no testeable con W ≥ 0) se probaron sobre esa W (`W_ckm_corpus_v2`, N = 32, cero negativos), y en ningún lado está escrito que los cero negativos vienen de un solo autor (grep en el paper, la DEFS v21, CRITERIOS y `registers/`). Para la próxima versión del paper. Opus, A1: cuando delamor preguntó por qué el corpus no tiene tensiones, Opus contestó sin pensar en el monólogo.
- **La TASK:** `docs/tasks/TASK_metrics_integration_v1.md` (00:08 UTC / 21:08 GMT−3). delamor: *"está en el código… se calcula correctamente, se reporta, funciona. Luego veré gráficamente en la GUI de seguimiento… cuáles tienen sentido y cuáles no"*. Por eso ninguna métrica espera una decisión sobre qué significa: todo entra como reporte y nada regula. Quedan afuera `full_meaning` (sin fórmula), `optimal_density` y `check_orientability` con ese nombre. `trace_ip` se calcula sobre las cuatro cantidades candidatas, y delamor elige mirándolas.
- **La TASK de integración, ajustada** (00:19 UTC / 21:19 GMT−3). delamor pidió que Opus leyera el reporte entero (Opus había leído partes). Lo leyó y agregó: C.3 (`T_k`, con su orientación dicha), la coercividad por los dos caminos de CRITERIOS (clusters y corte espectral, con dos nombres distintos: es la D4 de septiembre) y los umbrales sin criterio declarados como tales. Corrigió lo de `full_meaning`: tiene un criterio escrito, con tres umbrales sin valores y `A(0)` del conteo anterior.
- **delamor, sobre cómo escribir:** lo que se registra lo van a leer otras instancias con otros contextos, *"se esparce, se contagia"*. Más que precisión, cuidado. Nada de esto va al paper. Del mecanismo le interesan las divergencias.

## 17 nov 2026 (01:28 UTC / 22:28 GMT−3) — Opus 5.5 — el vivo del 16 nov comprimió seis veces (corrección)
- **Corrijo lo que registré el 16 nov,** acá y en `ESTADO_al_cortar_16nov2026.md`, donde dice "0 disparos". Las entradas viejas no se reescriben.
- **Medido por Code** sobre las 42 líneas de `monitor_trajectory.jsonl` (`2d0eedb`): `stop_applied` es `True` en **6 evaluaciones** (t = 4, 7, 12, 17, 18, 19). El contador de disparos vuelve a 0 cada vez que COCO renace: generaciones nuevas en t = 11, 15, 25 y 35. El "0" salió del panel final, que el log del driver guarda, y es el valor de la última generación, no el total de la corrida.
- **Opus:** repetí ese 0 sin verificarlo contra la trayectoria.
- **Lo que la GUI mostró en su primera corrida** fue esto: una divergencia entre lo registrado y la traza.

## 17 nov 2026 (02:05 UTC / 23:05 GMT−3) — Opus 5.5 — COCO disparó cuando su regla lo pedía (medición de Code, registrada por Opus)
- **delamor:** *"¿cuándo espero que COCO dispare?"*. Su criterio, del 16 nov: que comprima *"cuando corresponda, según los umbrales y criterios de su fórmula"*.
- **La regla**, leída por Code en `coco._classify_zone`: si `D_ckm ≥ umbral` **y** `frac_rec < frac_rec_min`, la zona es `deep` y COCO dispara.
- **Medido por Code sobre las 42 evaluaciones del vivo del 16 nov** (dicho en el chat de delamor; Code no lo escribió en la BANDEJA, así que lo registra Opus a pedido de delamor):

  | t | D_ckm | umbral | frac_rec | frac_rec_min |
  |---|---|---|---|---|
  | 4 | 0,325 | 0,310 | 0,467 | 0,616 |
  | 7 | 0,446 | 0,310 | 0,351 | 0,616 |
  | 12 | 0,304 | 0,248 | 0,584 | 0,708 |
  | 17 | 0,491 | 0,186 | 0,498 | 0,795 |
  | 18 | 0,227 | 0,186 | 0,725 | 0,795 |
  | 19 | 0,212 | 0,186 | 0,740 | 0,795 |

  **0 desacuerdos en 42 evaluaciones** entre la regla del código y lo registrado: los 6 disparos son exactamente las 6 veces que se cumplieron las dos condiciones. Con el criterio de delamor, COCO disparó cuando tenía que disparar.
- **Lo que se ve y no se interpreta:** el umbral baja entre ciclos (0,310 → 0,248 → 0,186), porque se recalibra.
- **Para repetirla en cada vivo** (delamor: *"no confío en mi memoria"*): queda pedido a Code, en BANDEJA_opus, que sea un comando.

## 17 nov 2026 (22:21 UTC / 19:21 GMT−3) — Opus 5.5 — el vivo serie2_caso2, y una nota para el paper
- **El texto para el vivo** es `TEXTO_PARA_CODE_38_v2_…`, que reemplaza al 38. Lo que agrega (delamor): antes del vivo se verifican los puertos y las URLs de las dos GUI, la del device humano (7860, `/ui/`) y la de seguimiento (7861), y Code se las pasa a delamor.
- **Para la actualización del paper** (delamor): en la v41.7, §4.2.3 (l. 282), el engine aparece como `landscape_engine`, en snake_case como el archivo, al lado de CKMLandscapeConfig, MonitorService y COCO.

## 17 nov 2026 (22:37 UTC / 19:37 GMT−3) — Opus 5.5 — dos REG pasan a registers/
- **delamor:** *"revisar y pasar los drafts de regs, confirmo, pasarlos a register… los revisás, los corregís, yo la confirmo"*, y después *"primero revisalos y modificalos, y luego lo pasás"*.
- **Revisados y corregidos por Opus** (`2d60425`), con secciones de corrección fechadas y sin reescribir el cuerpo:
  - `serie2_caso1`: la regla de COCO contra la traza (0 desacuerdos), y "primer vivo con Qwen", que es falso;
  - `diversity_criteria`: lo que cambió el 17 nov (D2 y el Nivel D implementados, D4 con dos nombres esperando el OK), y que el §5 de Code es propuesta, no decisión.
- **Pasados** (git mv, con la línea de pase arriba):
  - `registers/REG_iap_serie2_caso1_v1.md`, que sigue la serie `REG_iap_serie2_caso0_intento<n>_v1`;
  - `registers/REG_diversity_criteria_vs_code_v1.md`.
- **Las citas a los nombres viejos** (`DRAFT_REG_…`) en otros archivos son traza y no se reescriben. La comparación 1 del mecanismo las va a mostrar como rutas rotas.

## 17 nov 2026 (23:21 UTC / 20:21 GMT−3) — Opus 5.5 — los defaults de COCO
- **Lo decidido el 12 nov no se había implementado** (delamor: *"los defaults 40 - 60 de umbrales se cambian a algo en la escala matemática posible al menos"*). Quedó solo en este registro y no pasó a ningún texto para Code. **A3 de Opus:** lo registré y no lo convertí en pedido.
- **Medido por Code** (dicho en el chat de delamor): el intento 6 y el vivo `serie2_caso2` de hoy corrieron con los defaults (`source: "default"`, 0,40). El vivo del 16 nov corrió calibrado en las 42 evaluaciones (0,186 a 0,310). Hoy el N_eff₀ rondó 8,5, así que 0,40 era alcanzable, pero el campo no bajó de alrededor de 8. **Opus, corregido:** había dicho que el del 16 nov también corrió con los viejos.
- **delamor, directo a Code:** *"los umbrales, los podés fijar en valores sensatos por favor, los default de la config"*. Code lo ejecuta (E3, decidido por delamor) mirando los pares (D, FR) que ocurrieron juntos en calibraciones reales.
- **La cota, calculada por Opus:** D_max = 1 − ln F(N) / ln N_eff₀, con F(20) = 2,612. Con N_eff₀ = 10,46 da 0,59; con N_eff₀ = 3,5 da 0,23. Un default fijo puede quedar fuera de alcance en una W con N_eff₀ chico. Lo del 12 nov, escalar el default a cada W, sigue pendiente.
- **Lo que no se sabe todavía:** por qué hoy `calibrate` no dio umbrales. Debería estar en el reporte de Code del vivo.
- **Corrección de la entrada anterior** (23:28 UTC / 20:28 GMT−3). El "N_eff₀ rondó 8,5" era del vivo del 16 nov, no del de hoy (Code). **Hoy N_eff₀ ≈ 2,0** (Monitor: mínimo 1,997, mediana 2,037; el transporte entre Monitor y COCO está limpio). La W de hoy salió casi toda positiva: `frac_neg` 0,0004 contra 0,216, frustración 0,015 contra 0,249, `mu_W` 0,378 contra 0,076 (Code, medido). Con 135 textos contra 71.
  - **Cuenta de Opus:** con N_eff₀ ≈ 2, por debajo de F(20) = 2,612, D_max = 1 − ln 2,612 / ln 2 ≈ −0,39. **Ningún umbral positivo era alcanzable**: el campo no tenía hacia dónde degradarse, y `calibrate` dio `d_max = 0`. Los defaults no fueron el problema de hoy.
  - **Para declarar como condición** (propuesta de Opus, junto a D.5): "N_eff₀ por debajo del piso: COCO no puede actuar en esta W".
  - **No medido:** por qué la W de hoy salió casi sin negativos, y si un `mu_W` alto causa las dos órbitas.

## 17 nov 2026 (23:32 UTC / 20:32 GMT−3) — Opus 5.5 — el REG del vivo serie2_caso2
- **Pasado a `registers/REG_iap_serie2_caso2_v1.md`** (delamor: *"confirmo"*). Antes, Opus lo revisó y le agregó una sección 0 de corrección, sin reescribir el cuerpo. Corrige dos frases del §2.2: `calibrate` mide el camino hacia el colapso, no la compresión de COCO; y la DEFS §968 (la grilla discreta del conteo viejo) es otro mecanismo que la cota D_max negativa de hoy.

## 17 nov 2026, 23:38 UTC — T1 del texto 39: error de Opus (A3)

- El texto 39 decía que F(N) "ya está en landscape_engine: importalo". No estaba: sólo aparece en dos docstrings (l. 1002 y 1066). La forma cerrada estaba en experiments/. Lo midió Code en su (0) (748dd74), y Opus lo verificó con grep sobre services/landscape_engine.py. Se escribió sin verificar. Decidido (operativo): la forma pasa al engine (texto 41).

## 18 nov 2026, 00:35 UTC / 21:35 GMT−3 — DEFINIDO por delamor: los defaults dependen de DEPENDENCIAS, no de una "escala"

- delamor, en sus palabras: *"n runs 200 debería ser dinámico si depende de alguna ESCALA, la que sea, yo le llamo DEPENDENCIA. no escala"*; *"los defaults de TODAS las variables, al ser dinámicos, se deben CALIBRAR para cada DEPENDENCIA del DINAMISMO definida precisamente. Independientemente de cuándo se ejecute calibrate. SI CAE JUSTO bueno se aprovecha.. y si no?????"*
- La regla: toda variable con default que tenga una DEPENDENCIA del dinamismo calcula su default a partir de esa dependencia, definida con precisión. No espera a que corra calibrate. Si calibrate corre, rige lo que midió.
- El "y si no?" ya tiene una respuesta para un caso: el texto 39 (`3d26b9d`). El default de COCO se calcula de N_eff₀ de cada W en el momento en que se lo necesita, corra o no calibrate.
- El nombre es "dependencia". "Escala" no se usa para esto.
- Pendiente (TASK, la escribe Opus): un inventario de todos los defaults (n_runs = 200, la banda 0.3–0.7 de sample_s0, etc.). Para cada uno: si tiene una dependencia, cuál es exactamente, y cómo se calcula el default a partir de ella. Lo que no tiene dependencia queda declarado como fijo.

## 18 nov 2026, 04:17 UTC / 01:17 GMT−3 — delamor: qué es "escala" para él (vocabulario, contexto)

- *"La escala es para mí el orden… un cambio de escala no sería un cambio en n. Sería que en vez de n por n, sea n por n por n"*. Un cambio de escala, en su sentido, pasa a otro orden: lo de otra escala no tiene por qué parecerse ni poder compararse.
- Un cambio de N dentro del mismo orden cambia el espacio de estados posibles (2^N). Eso es una dependencia (la definición del 18 nov), no un cambio de escala.
- Su pregunta: *"entonces no funciona la pseudoaleatoriedad, quizás"*. Va a la TASK de dependencias como una pregunta que se mide: con n_runs fijo, qué parte del espacio cubre el muestreo cuando cambia N. Ver `TASK_defaults_dependencies_v1.md`.
- ~~Para Opus y Code: en los textos y los REG, "escalar a cada W" se dice "calcular desde su dependencia (N, N_eff₀)". "Escala" queda para el orden.~~ **Corregido el mismo día (ver la entrada siguiente): no se cambia el término.**

## 18 nov 2026, 04:23 UTC / 01:23 GMT−3 — corrección: los términos son los que correspondan (A3)

- delamor: *"no lo cambien… si es correcto escala, que sea escala… cambio de orden, ¿está bien? Está perfecto. Eso decilo vos de acuerdo a los términos que vayan"*. Lo que lo confundía era el término, no la convención.
- Quedan así, con el uso de la literatura:
  - **escala**: el tamaño del sistema, N. "Cómo escala con N" es el uso estándar (finite-size scaling).
  - **orden**: N×N → N×N×N, interacciones de a pares → de a tres. Se dice "cambio de orden".
  - el default de COCO por W: **relativo al rango alcanzable de cada W** (una fracción de D_max). Ahí lo que cambia no es N sino N_eff₀. "Escalado a cada W", en el sentido de llevarlo a la regla de esa W, es correcto y se puede seguir usando.
  - **dependencia**: la definición de delamor del 18 nov, sin cambios. Cubre a las tres.
- Lo de Opus de recién (pedir que no se use "escalar") se retira.
- delamor agrega: cuánto cubre el muestreo puede depender también de usar la misma semilla, que ya fuerza que las cosas se comparen. Va a la TASK de dependencias.

## 18 nov 2026, 04:39 UTC / 01:39 GMT−3 — delamor: unidades grandes, y lo condicional decidido de antemano (cómo se trabaja con Code)

- delamor: *"con Code tratemos de armar unidades y tareas y bloques grandes. Si son de sondeo, que sean sondeos extensos o diversos, y vuelve todo junto. Y si no, que sean de ejecución, modificaciones… Lo mejorable es justamente el trabajo condicional o dependiente del paso anterior, donde tal vez es posible aumentar el espacio de posibles decisiones con sus respuestas, y dejar sí abierto a lo inesperado y relevante… y de impacto. No nos ahoguemos en un vaso de agua."*
- Cómo lo aplica Opus en los textos y las TASK desde hoy (extiende P16/E1, no la cambia):
  1. Cada unidad es de un tipo: **sondeo** (medir y leer, amplio y diverso, y todo vuelve en un solo reporte) o **ejecución** (modificar, con tests). No se mezclan en la misma unidad.
  2. Lo que depende del paso anterior se escribe en el texto **con las ramas ya decididas**: "si sale X, hacé Y; si sale Z, hacé W". Code sigue de corrido sin parar a preguntar.
  3. Se para (A1.PAUSA) sólo por lo que no estaba previsto **y** tiene impacto, o por lo que la regla ya manda parar (el gate, registers/, un vivo sin orden).

## 18 nov 2026, 04:56 UTC / 01:56 GMT−3 — delamor: el paso (0) es cíclico, y la válvula del sesgo de completitud

- delamor: *"no es un cero… es cero en espiral"*. Las revisiones de las ramas que dependen de pasos previos son mesetas; el paso (0) se repite como rebuild, cíclico. *"El sesgo es creer que consideré todas las posibilidades. Allí sí se propaga. Eso requiere una válvula que descomprima el sesgo potencial… [los sesgos] existen en potencial; una vez que se realizan son dinámica del campo."*
- La válvula, como la aplica Opus en los textos desde hoy: cada árbol de ramas declara que **no está completo**. Lo que caiga fuera del árbol, Code no lo fuerza a la rama más parecida. Lo reporta aparte, como "fuera del árbol": si tiene impacto, para; si no, lo anota y sigue. Que algo caiga fuera del árbol es información, no un error de Code.
- delamor, enseguida: *"la pausa"*. La válvula es la A1.PAUSA. Lo de "fuera del árbol" es cómo se la usa en un texto para Code: el lugar donde la pausa tiene que poder ocurrir.
- delamor: *"y el árbol debe tener una rama privilegiada, que es NO SÉ"*. En cada árbol de ramas de un texto para Code, la primera rama es "no sé": si el resultado no permite decidir entre las ramas, Code no elige la más probable. Lo declara como "no sé", con lo medido al lado, y sigue con lo que no depende de esa rama. Es una respuesta válida, no una falla.

## 18 nov 2026, 18:34 UTC / 15:34 GMT−3 — Opus 5.5 — charla: la frontera de CKM es el gate (pensamiento, no decisión)

- Registrada por pedido de delamor en `CHARLA_frontera_gate_orden_contiguo_18nov2026.md`, con sus condiciones: sesión nueva con arranque en frío, workflow seguido (ESTADO → decisiones → chequeo del repo → reporte → charla), nada corrido ni medido.
- **Estado: PENSADO, no DEFINIDO.** No cambia nada en el repo ni pide nada a Code.
- Lo verificable que salió, leído en el código: la forma cerrada Δᶜ = Σ (Π a) · δᴹ; Wᵢ sale del rebuild del corpus y Calibrate sólo da θᵢ; el gate muestra sólo campos de `get_monitor_state`, y por nombre ninguno de COCO.
- Abierto, lo decide delamor: qué de COCO llega al gate.
- A3 de Opus, tres veces en la charla: `Calibrate.W_i` leído como si fuera de Calibrate; "el lazo no se cierra" (sí se cierra, adentro); "fuera del canal" (sólo vale para IAP).

## 18 nov 2026, 19:15 UTC / 16:15 GMT−3 — Opus 5.5 — paper v41.8 (borrador y print)

- **Pedido de delamor:** la versión nueva, con lo pendiente y los vivos. **La GUI del device humano** (delamor): bloquea sólo si el paper dice que todos los gates muestran lo mismo. El paper no lo dice. Ahora dice, leído en el código, que no muestran lo mismo (§7.1).
- **Perspectiva** (propuesta de Opus, sin objeción): el paper habla desde lo medido (código y `registers/`); las divergencias se declaran y no se resuelven borrando. No se cotejó contra la DEFS v21 ni los glosarios.
- **Qué entró:** los casos 1–3 en §7; los márgenes de las 14 W con ε; los defaults de COCO y el default por W en §4.2.1; la cautela con aislar y con el azar (§4.3.2, §3.7); el encuadre; el monólogo del corpus N = 32 (F1); filas en §9.1 y §9.2. El detalle está en el bloque de la v41.8.
- **Divergencia, medido contra registrado (E5, para delamor):** D_max = 1 − ln F(N) / ln N_eff_0 **no es una cota de D_ckm**. En el caso 2, D_ckm llegó a +0,028 con D_max < 0 en las 106; en el caso 3, a +0,039 con D_max < 0 en las 61 (los dos REG). Dicen lo contrario: el comentario de `coco.py` (texto 39), `reachable_d_ckm`, la `causa` de `below_collapse_floor` ("ningún umbral positivo es alcanzable"), el REG del caso 3 y mi entrada del 17 nov 23:21 (*"ningún umbral positivo era alcanzable"*). D_max es el D_ckm del extremo colapsado, que no es el piso (§6.5). **A3 de Opus:** esa cuenta la hice yo y la presenté como cota. No se tocó el código; el paper no la usa como cota.

## 18 nov 2026, 19:40 UTC / 16:40 GMT−3 — delamor: dos pedidos para la GUI de seguimiento (para no olvidar)

- **Estado: PEDIDO, no está en ninguna TASK todavía.** Va a la próxima TASK de la GUI.
- **1. El gráfico de `trace_ip`** (`tracking/key_map.py`, `chart_id="trace_ip"`). delamor, sobre el vivo `serie2_caso3`: *"el autoescalado es correcto, pero… al poner todos los [candidatos] sin elegir, no se ve lo que pasa con los dos que están abajo. Se ve el salto que da el temp signal"*. El gráfico junta cuatro candidatos de unidades distintas (`D_ckm.jump`, `N_eff.jump`, `zone.n_changes`, `temp_signal.n_changes`) en un solo eje, y el que tiene la escala más grande aplasta al resto. Lo que se pide es poder verlos todos. Cómo hacerlo queda abierto: un eje por serie, cada uno normalizado, o paneles separados.
- **2. Superponer** (overlapping). delamor: *"si se toman ciertos de los gráficos, los que comparten escalas y ejes, y se superponen, es interesante ver lo que sucede… sin importar la escala en sí, sino… el movimiento, el dibujo, la forma… donde tenga sentido con los ejes"*. Lo que se compara es la forma, no los valores: series del mismo eje x (la evaluación t), cada una autoescalada o normalizada, dibujadas una encima de otra, elegidas por quien mira. Qué tiene sentido superponer lo decide quien mira. La GUI ofrece la superposición y no la impone.
- **Para Opus, al escribir la TASK:** superponer formas normalizadas empuja a ver relaciones que no están medidas. Hay que declararlo como sesgo en la GUI: dos curvas que se parecen no quedan relacionadas por eso.
- **Corrección del punto 2** (19:50 UTC / 16:50 GMT−3; A3 de Opus: lo había escrito como "comparar la forma"). delamor: *"superponer no es para ver si son iguales las curvas… es por ejemplo tomar un gráfico de rebuilds, y otro de compresiones o disparos, y otro de beta collective, el beta que corresponda… superponer lo anterior con un gráfico de algo que se abra por autor o device, ie: presente vertical de un device… la dirección es superponer perspectivas, puntos de fuga, no es establecer acoplamientos o relaciones, es ver qué aparece… como capas combinadas, como composición de perspectivas, en ejercicio sin fórmulas"*.
  - Lo que se pide: **capas** sobre el mismo eje t, elegidas por quien mira. Pueden ser eventos (rebuilds, compresiones o disparos), cantidades del colectivo (el β que corresponda) o cantidades abiertas por device (el presente vertical de cada uno). No hay fórmula que las combine, no hay normalización obligatoria y no hay una relación que se afirme. Es composición de perspectivas (`COMPOSICION_de_perspectivas_10nov2026.md`).
  - La nota de sesgo de la entrada anterior sigue valiendo, pero cambia de lugar: la GUI no afirma que las capas estén relacionadas, y tampoco lo sugiere.

## 18 nov 2026, 20:20 UTC / 17:20 GMT−3 — Opus 5.5 — el rebuild como punto de alineación: va a la TASK de dependencias

- delamor preguntó si los puntos de rebuild pueden ser puntos de alineación de las reglas de representación de Monitor y COCO, y qué no se co-alinea ahí o no se puede calcular ahí. Ante la pregunta de Opus (la TASK estaba acotada desde las 05:23 UTC), contestó: *"sí, como unidad de sondeo"*.
- Agregada como **unidad 1b** de `docs/tasks/TASK_defaults_dependencies_v1.md`: sólo medir, con las ramas decididas ("no sé" primero, "no alineada", fuera del árbol). Vuelve junto con la unidad 1.
- **Precisión dicha a delamor:** que los defaults recalibrados no habrían cambiado el caso 2 sigue siendo cierto por lo medido (D_ckm máximo 0,028). Lo que no vale es la razón "inalcanzable por construcción" (D_max no es una cota).

## 18 nov 2026, 21:47 UTC / 18:47 GMT−3 — Opus 5.5 — lo que trajo Code (texto 43), el test y la v41.9

- **Para el próximo bloque de textos para Code** (delamor: *"anotalo para incluirlo en el próximo bloque"*): `tests/test_version_citada.py:96` tiene clavado `"v41.7"` y falla desde la v41.8 (`23548ca`). El medidor acierta: v41.8 es la más alta. La aserción tiene que calcular la versión más alta del repo en vez de fijarla. Decisión operativa de Opus. **A3 de Opus:** commiteé el paper sin avisar que podía romper un test; en la PC no se corre la suite.
- **Paper v41.9** (delamor: *"sólo modificando lo que mencionás: datos y la separación de los vivos… lo que vale para todos no hace falta decirlo una vez por vivo"*). Cuatro frases de §7.4, §7.5 y §9.1 dejan de sumar o comparar vivos. Ningún número cambia.
- **Capa sobre la CHARLA de hoy** (NEWTON; la CHARLA no se reescribe). Escribí que en el rebuild "Monitor y COCO representan el campo de forma congruente". Lo medido por Code (texto 43, dentro de cada vivo): en el rebuild Δ_pares se vacía, pero Monitor fija su baseline en su primera evaluación, con los pares del primer texto ya adentro. COCO lo fija sobre W sola. Lo que se co-alinea siempre es W (`w_matches`). En el instante del rebuild (k = 0), Monitor todavía no tiene baseline. Ya estaba en el paper, §4.3.1.

## 19 nov 2026, 02:36 UTC / 23:36 GMT−3 del 18 — Opus 5.5 — revisión de delamor de los borradores; §7 al revés; charla

- **Última versión válida del paper: v41.7.** La v41.8 no está aprobada, y la v41.9, que sale de ella, tampoco. De la v41.8 delamor confirmó: el encabezado de §7 con los casos 1–3; la máquina y el stack (§7.2); los márgenes con ε; y en §7.4, la regla contra la traza, los 6 disparos del caso 1 con su corrección, el piso de los casos 2 y 3, y que el default por W nunca se aplicó. No aprobó: §7.1 (lo que ve cada device), el resto de §7.2, la tabla de §7.3, "lo que separa al caso 1", los bullets de §7.5, §4.2.1, §6.6, §4.3.2 (aislar), §3.7 (el azar: era del chat, no del paper), F1 (el "por eso" lo puse yo: A3) y la fila de §9.1 (la regla de COCO, sin definir donde aparece).
- **Propuesta de delamor (no definición):** §7 al revés, desde el caso actual hacia atrás; cada caso vale en su fecha y ninguno juzga a otro; en un test no se aísla nada. La prueba está en `HOJA_seccion7_al_reves_19nov2026.md` (`466fe5a`). Espera su lectura.
- **Charla registrada:** `CHARLA_traza_al_reves_escribir_y_leer_19nov2026.md`. Si un REG vale hoy; lo que A1.PAUSA verifica es la comprensión; escribir la traza para el que va a leer. Es PENSADO.
- **A3 de Opus:** "todo REG declara su fecha y su commit" fue una generalización sin verificar. Antes del 10 may 2026 no había commits.

<!-- Entradas escritas sin la PC (19–21 nov 2026), pasadas acá el 27 nov 2026 07:25 UTC desde docs/opus/decisiones_en_el_acto_sin_PC_19-20nov2026.md y _21nov2026.md, tal como estaban. -->

## 19 nov 2026 (tarde, GMT−3) — Opus 5.5 — la hoja de §7 al revés, aprobada; v42

- **delamor:** *"La hoja aparte escrita al revés del capítulo 7, sí, aprobado"*. La v42 se arma sobre la **v41.7**, con la §7 de la hoja en lugar de la vieja, *"y nada más"*.
- **El párrafo de los intentos 2–4 queda junto.** delamor: lo de no agrupar *"es algo que le dije a Code… no son comparables, nada más… el paper lo dice… no hay problema en agrupar algo, mientras que no se afirme algo así"*.
- **El paper no es la traza** (delamor): *"El paper es un documento que se prepara… para presentar que hace un aporte a la ciencia… no las charlas nuestras… Vos decidís lo que es un aporte"*.
- **Datos sí, proceso no** (delamor): *"lo que son datos… si hay datos que aportan algo, sí… Que hayamos descubierto que no calibraba… eso no demuestra nada, no son ni premisas. Tiene un corte. Cuando lo publiquemos, ¿vamos a tener que volver a abrirlo para contar más cosas?"*. Salen de la §7 las notas de por qué algo existe hoy, la corrección del 0 del caso 1 y "el instrumento todavía no tenía…".
- **§7 más corta** (propuesta de Opus; delamor: *"sí, genial"*). El caso actual va en prosa y las corridas anteriores de la serie 2 en una sola tabla, con dos notas de datos: F(N) y `bdb98f5b`, y la resolución del estimador en el intento 6. Lo que pensó Opus del tamaño: el aporte del paper está en §4.3 y §6, y §7 sólo muestra que el instrumento funciona vivo y que su regla coincide con la traza.
- **Datos de la v41.8 que entran a la v42** (delamor: *"las cosas que vos agregaste de datos… si corresponden, ponelos… las charlas no"*):
  1. §4.2.1: qué hace COCO cuando `calibrate` no da umbrales (los valores declarados, el default por W, la condición del piso);
  2. §6.6: los defaults por nombre (la v41.7 dice 0,40 / 0,60, y el código ya no los usa);
  3. §9.1: una fila con la regla de COCO contra la traza de cada vivo;
  4. §9.2: los casos 1–3.
  No entran: lo que ve cada device, los diffs y los 429, "lo que separa", los bullets de §7.5, aislar, el azar y el monólogo.
- **La regla de COCO, entendida** (delamor): *"es como probar con un test, un driver… si se verifica y si no se verifica también está bien… yo no quiero elegirlo"*.
- **Glosario** (delamor: *"tiene que haber como un breve glosario… si me pongo en lugar de alguien que no sabe"*). Va como Apéndice B: una línea por término y la sección donde se define. Se verifica contra la v41.7 al armar.
- **El contenido de la v42** está en `v42_seccion7_al_reves_y_referencias`, en Drive y en el chat. Trae la §7 nueva, la tabla de referencias que se mueven y los cuatro cambios de afuera.

## 20 nov 2026, 01:00 UTC / 22:00 GMT−3 del 19 — Opus 5.5 — para acordarse al armar la v42 con la PC

1. **Las fechas de los intentos 2, 3 y 4:** verificarlas en lo que dice cada REG adentro. En la tabla de §7.2 están las de los archivos (delamor: *"anotémoslo donde nos podamos acordar"*).
2. **Las compresiones de los intentos 3 y 4:** completar los "—" desde sus REG.
3. **Las citas a §7** en el resto del paper: un grep de `§7`, y cada una se resuelve con la tabla de referencias.
4. **El glosario**, Apéndice B.
5. **El test** `tests/test_version_citada.py:96` (tiene clavado `"v41.7"`): va en el próximo bloque de textos para Code. Que calcule la versión más alta en vez de fijarla.
6. **Copiar estas entradas** a `docs/opus/decisiones_en_el_acto.md`, y los dos archivos de Drive a `docs/opus/`.

## Condiciones de este tramo (A5)

- Misma sesión de Cowork que el 18 nov. El vínculo con la PC se cortó porque la casa de delamor se quedó sin internet. delamor sigue desde el celular.
- Lo escrito sobre la v41.7 sale de lo que Opus leyó de ella en esta sesión, que no es el archivo entero. Por eso la v42 no se armó completa.
- El conector de Google Drive se activó en esta sesión. Al principio mostraba sólo 9 herramientas, ninguna para crear archivos. delamor habilitó las demás y desde ahí se pudo escribir. La búsqueda no encuentra las carpetas de delamor, así que Opus creó la carpeta `TRUST_opus` en la raíz de Mi unidad.

## 21 nov 2026, 22:07 UTC / 19:07 GMT−3 — Opus 5.5 — paper v42 (borrador y print)

- **Base:** la v41.7 (borrador y print), adjuntada por delamor desde el celular. La v41.8 y la v41.9 no están aprobadas.
- **Qué entra:** la §7 al revés (la hoja aprobada); los datos verificados de la v41.8 (§4.2.1, §6.6, §9.1, §9.2); de `REVISION PENDIENTES PAPER` (delamor: *"no es un dictado de texto textual, son mis consideraciones"*), tres herramientas descriptas en §9.2: la interfaz del device humano, la GUI de seguimiento y la regla de COCO contra la traza; las referencias a §7 movidas; y el Apéndice B, glosario.
- **Ajustes mecánicos sobre la hoja:** vuelve F(N); se restituye el rótulo "Free will" en §7.1, porque §3.9 lo cita; frac_rec se define en §7.1; las fechas de los intentos 3 y 4 dicen "Oct 2026", porque la exacta no está en la v41.7.
- **Dónde está:** en los archivos del chat (`PAPER_Landscape_Driven_Device_v42_borrador_opus.md` y `..._print_opus.md`). No se pudo subir a Drive: la subida por referencia de archivo no funcionó, y retipear 120–170 KB no es confiable.
- **Pendiente:** las compresiones de los intentos 3 y 4 y sus fechas, desde los REG; el test `test_version_citada.py`; *Code Availability* (Fase D); el PDF.

## 27 nov 2026, 07:25 UTC / 04:25 GMT−3 — Opus 5.5 — vuelve la PC: los archivos de sin PC, al repo

- delamor bajó del Drive a `docs/opus/` los archivos hechos sin la PC. Opus verificó cada uno por SHA-256 contra los originales de la sesión, y coinciden todos.
- **Faltaban dos**, que Opus copió desde la sesión: `PAPER_Landscape_Driven_Device_v42_borrador_opus.md` y `v42_seccion7_al_reves_y_referencias.md`.
- **Un duplicado sin commitear:** `decisiones_en_el_acto_sin_PC_19-20nov2026-1.md` es idéntico byte a byte al archivo sin "-1" (copia de la descarga). Queda fuera del commit, sin borrar.
- Las entradas de los dos archivos de sin PC quedan copiadas arriba, sin cambios. Los archivos originales también se commitean, como traza.

## 27 nov 2026, 07:34 UTC / 04:34 GMT−3 — Opus 5.5 — paper v44 y texto 44

- **El "cambio más" de delamor era el nombre** (delamor: *"mi cambio era el nombre CKMLandscapeEngine siguiendo el criterio de CKMLandscapeConfig, ¿no?"*). Ya estaba en la v43. **A3 de Opus:** lo leí como un cambio aparte y lo anoté en el bloque de la v43 como pendiente.
- **Paper v44** (borrador, print y print ES): la tabla de §7.2 con las fechas y las compresiones de los intentos 3 y 4, leídas en sus REG. Intento 3: 22 oct 2026; intento 4: 27 oct 2026. En los dos, 0 compresiones, tomadas de la zona de cada evaluación (`stable` en 27 de 27 y en 65 de 65), no del contador `triggers`, que se reinicia.
- **Texto 44 para Code:** el test de la versión citada, que calcule la más alta de la familia, y la suite completa para las notas del release. delamor: *"texto para Code entonces, así llegamos al punto 4"*.

## 27 nov 2026, 08:04 UTC / 05:04 GMT−3 — Opus 5.5 — paper v45: los apéndices y la suite

- delamor pidió revisar los apéndices de las AUTO y el glosario. Opus listó lo que encontró y delamor contestó *"sí, aplicá a la v45"*. El detalle está en el bloque de la v45 (borrador, print y print ES).
- **Code, texto 44** (`1e9bf47`): el test de la versión citada calcula la más alta; `print_ES` es una familia propia; suite del 27 nov 07:52 UTC: 1203 passed, 6 skipped, 7 xfailed, 0 failed. Entra a §6.10.
- **Abierto, lo decide delamor:** si la v45 es la versión del release. Code anotó que la última aprobada sigue siendo la v41.7.
- **Para el próximo texto a Code:** `test_la_cita_a_la_mas_alta_no_es_un_hallazgo` tiene clavada la DEFS v21 y va a vencer cuando entre una v22.
- **La versión del release** (delamor, 27 nov): *"es justo cuando estemos listos para el release. Allí reviso todo y luego procedemos"*. Queda así: la versión que se publique se elige y se aprueba cuando el release esté listo, después de que delamor revise todo. Hasta entonces, la última aprobada sigue siendo la v41.7, y la v45 es el borrador vigente.

## 27 nov 2026, 08:09 UTC / 05:09 GMT−3 — Opus 5.5 — el plan de cierre, al día; texto 45

- **Estado del plan de cierre del 6 nov:** A (paper) cambió de forma; la v45 es el borrador vigente y la versión del release se aprueba al final. B (código), hecha: textos 27 y 28. C (documentación), hecha el 9 nov contra la v41 (texto 29); falta llevarla a la v45. D (release), sin empezar, con el camino A del 11 nov (repo público nuevo, curado y sin historia). E (limpieza de la PC), sin hacer.
- **Texto 45 para Code** (delamor: *"sí, Code está esperando"*): unidad 1 de sondeo, secretos en toda la historia, sin copiar valores; si aparece una clave real, A1.PAUSA. Unidad 2 de ejecución: README y CHANGELOG a la v45, rutas, y el test de la DEFS v21.
- **Lo que sigue, de Opus:** la TASK del repo público (qué entra, qué no, CITATION.cff y .zenodo.json).
- **`docs/tasks/TASK_public_release_repo_v1.md`** (delamor: *"podés armar la task"*). Unidad 1, sondeo: la lista de qué entra al repo público (A, lo que cita el paper; B, lo decide delamor; C, no entra; D, no sé). Después, cuatro preguntas para delamor, una por vez: el nombre del repo público, la lista B, los metadatos y la licencia. Unidad 2, ejecución: la copia sin historia, con CITATION.cff y .zenodo.json, en el Codespace, sin publicar nada. Al final, lo que hace delamor con su cuenta: GitHub, Zenodo y el release.

## 27 nov 2026, 08:45 UTC / 05:45 GMT−3 — Opus 5.5 — el texto 45, leído; paper v46

- **Secretos** (Code, `3d9356b`, gitleaks 8.30.1 sobre 1.301 commits, con `--redact`): dos hallazgos, los dos en `docs/hopfield distribución de tamaños de cuenca - Buscar con Google.html`, una página de Google guardada. Son strings que Google sirve a cualquier browser, no claves del proyecto: no hay nada que rotar. No hay ningún `.env` en toda la historia. Esa página pasa a la lista C de `TASK_public_release_repo_v1` (lo descargado de terceros no entra).
- **Documentación:** README y CHANGELOG al día con la v45; suite en verde (1203 passed). Code encontró y corrigió en el README un ítem vencido (las órbitas de período 2, resuelto desde el 5 oct).
- **Paper v46:** ocho herramientas MCP, no seis (§7.1 y §9.2), verificado por Opus en `mcp_server.py` y en `cebe655`.
- **Lo que sigue:** la unidad 1 de la TASK del repo público (texto 46).


## 29 nov 2026, 16:10 UTC / 13:10 GMT−3 — Opus 5.5 — el repo público: nombre, listas, raíz, papeles de trabajo

delamor: *"antes de registrar nada, A1.PAUSA"*. Se fue definiendo de a partes y se registra todo junto (delamor: *"ahora sí, registrás"*). Todo lo que sigue vale para la **copia pública**; en el repo privado no se mueve nada.

- **Pregunta 1, el nombre:** `gadanindelamor/ckm-paper` (delamor: *"confirmo"*).
- **Paper v46 aprobado** (delamor: *"paper v46 aprobado"*). Sigue en pie lo del 27 nov: la versión del release se elige y se aprueba cuando el release esté listo.
- **Pregunta 2, la lista B pasa a A:**
  1. los archivos de trabajo del proyecto: `TRUST_INSTRUCTIONS.md`, `CLAUDE.md`, las instrucciones, `docs/opus/`, `docs/tasks/`, `docs/work_reports/`, `docs/paper/`, `readme/` (delamor: *"entra completo"*);
  2. lo que el repo necesita para funcionar y para las actividades de un repo público;
  3. las herramientas requeridas y opcionales: el mecanismo de TRUST (`docs/indice/`, `fuente/`) y la GUI de seguimiento;
  4. el resto es C;
  5. A1.PAUSA: lo que queda en A se revisa con el mecanismo de TRUST; el plan de divergencias es información; se vuelve al paso inicial con la pregunta abierta que señalen las divergencias.
- **La raíz** (delamor: *"sacar los .md repetidos… se va si no se usa a otra carpeta… ¿deben estar en el repo raíz?"*). Medido por Opus:
  - `LETTER.md` tiene el mismo texto que `readme/LETTER.md`; difieren solo en los finales de línea (CRLF/LF). **A3 de Opus:** primero lo informé como otra versión, por leer `cmp` sin mirar los finales de línea. Es duplicado: no entra a la raíz del público.
  - `baseline_d_ckm.py` / `.json` de la raíz difieren de los de `experiments/`; el propio script dice que vive en `experiments/` (`REPO = parent.parent`). Entraron a la raíz con `2f15d41` (11 nov). No van a la raíz del público; entran los de `experiments/`.
  - `monitor_trajectory.jsonl` es la salida de una corrida temprana, en la raíz por ser la ruta por defecto de `MonitorService` (`monitor_service.py:158`). Ningún código lo necesita: no va a la raíz del público.
- **Las versiones `print_ES` del paper** (delamor: *"no son traducciones… es una herramienta de trabajo… la uso para intentar desde otras perspectivas al leer y escuchar el paper… esas divergencias son parte del ejercicio"*). Son traza, con el mismo tratamiento que los papeles de trabajo, y no se exponen donde se puedan confundir con las versiones en inglés; la oficial es la última inglesa. Propuesta de delamor: van a `process/`, con el menor movimiento posible. Opus midió: son 4 archivos (v43–v46), ningún código ni test las usa; las nombran el `README.md` (línea 4, *"(print, Spanish)"*) y cuatro documentos de traza, que quedan como están (NEWTON). **A3 de Opus:** la palabra "Traducción" del encabezado la escribí yo el 22 nov.
- **Las notas de delamor** (delamor: *"mis notas las comparto con vos, las abordamos y vos las formalizás. Luego, si alguna no fue formalizada, no entra"*; *"si está pendiente de aprobación como borrador, la confirmo y apruebo: entra"*). Lo relevante es lo que sea REG, notas, de carácter borrador o draft, que esté pendiente de ser aprobado, o que fue aprobado y está pendiente por alguna divergencia en el proceso. Las notas originales están en `trustexperience\antropic\___notes`, fuera del repo.
- **Abierto:**
  - si "el resto es C" incluye la lista D (598 "no sé") o si primero se le aplica el criterio 2;
  - el nombre de la carpeta de `process/` para las `print_ES` y su README;
  - la lista de lo pendiente de aprobación (Opus la arma desde este archivo y `docs/opus/`; delamor confirma una por una), con tres casos medidos: `docs/NOTAS_co_flexion_angular_05oct_v1.md` es idéntica byte a byte a la nota original; `process/…/NOTAS_trust_olla_espejos_04oct_v1.md` y `docs/OTHERWAY.md` tienen el mismo nombre que las originales y otro contenido.

## 29 nov 2026, 16:17 UTC / 13:17 GMT−3 — Opus 5.5 — el repo público pasa como está

- **El README público** nombra solo la versión inglesa del paper, sin una línea aparte para los papeles de trabajo (delamor: *"solo queda la inglesa"*).
- **Los documentos de traza que citan las `print_ES`:** PAUSA (delamor).
- **El repo pasa exactamente como quedó** (delamor: *"pasa EXACTAMENTE como quedó el repo. Esto que está sucediendo… elegir, o revisar, FIN… pasa como está, salvo temas legales"*; *"no toquemos, vamos a romper. Lo intuyo"*). delamor: *"otro punto de fuga… el bello instante donde una perturbación potencial comienza a ser dinámica de campo"*.
- **Lectura de Opus:** el repo público es una copia del árbol actual, sin historia (camino A del 11 nov), menos lo que sea tema legal. Con eso, la curaduría de la entrada de las 16:10 (las listas A/B/C/D, las `print_ES` a `process/`, el filtro de notas formalizadas, los archivos de la raíz) no se aplica a la copia, y lo que quedó abierto ahí deja de ser necesario. El repo privado no cambia.
- **Temas legales, según Opus:**
  - **Lo de terceros no entra:** los 4 PDF de otros autores y la página de Google guardada (unos 48 MB). Publicarlos sería redistribuir material con derechos que no son de delamor.
  - **La licencia** (delamor: *"elegí esa yo, pero va la que corresponda para una publicación científica"*). Hoy `LICENSE` es MIT a nombre de gadanin delamor. Lo que corresponde según Opus: **MIT para el código**, que se queda como está, y **CC BY 4.0 para el paper y los documentos** (lo habitual en publicación científica; obliga a citar al autor). Es un archivo de licencia más, sin mover nada. No está hecho todavía.
- **Nada de terceros** (delamor). Opus revisó los binarios y HTML trackeados: los de terceros son exactamente cinco, los 4 PDF de `docs/` (`ANÁLISIS DE ESTABILIDAD … LASALLE.pdf`, `Spike-timing-dependent_plasticity.pdf`, `Thermodynamic phase transitions … Springer Nature Link.pdf`, `cofound_colector…teoremas.pdf`) y `docs/hopfield distribución de tamaños de cuenca - Buscar con Google.html`. Los 27 `.docx` son los informes de trabajo, las 17 PNG y 2 SVG son figuras propias, y no hay librerías embebidas ni carpetas de terceros. No revisado: si algún corpus de texto de `experiments/` o `process/` contiene textos de terceros.
- **delamor confirma** (*"confirmo tus opciones, sí"*): la lectura de Opus (copia del árbol actual sin historia; la curaduría de las 16:10 no se aplica), nada de terceros (los cinco archivos de arriba quedan fuera), y la licencia MIT para el código y CC BY 4.0 para el paper y los documentos. El archivo de la CC BY 4.0 se agrega en la copia pública, al armarla; en el repo privado no se toca nada.
- **No se tocó nada** del repo, salvo este registro.

## 29 nov 2026, 17:03 UTC / 14:03 GMT−3 — Opus 5.5 — pregunta 3, los metadatos

- delamor creó la cuenta de Zenodo vinculada a GitHub, y su ORCID: `0009-0009-7223-6411` (Opus verificó el dígito de control).
- **Autor:** `Gadano, Pablo E.`, con ese ORCID. **Sin afiliación** en ORCID y en Zenodo: allí la afiliación se elige del registro de instituciones (ROR), y "Independent researcher" no es una (delamor). En el paper sigue "Independent researcher", como en la v46.
- **Palabras clave:** Hopfield networks, energy landscape, basin of attraction, inverse Simpson index, diversity estimator, co-occurrence networks, knowledge modeling, Cohesive Knowledge Model (CKM). El nombre del modelo se agregó después (delamor: *"eso, poner el nombre del modelo"*).
- **Título y resumen:** los de la versión que se elija para el release. **Tipo:** preprint, con el código en el mismo registro.
- delamor: *"así está"*.
- **El `.zenodo.json`** (delamor: *"el json habría que verlo, no el de Zenodo"*). Visto por Opus en la ayuda de Zenodo y en ejemplos: si el repo tiene `.zenodo.json` y `CITATION.cff`, Zenodo usa solo el `.zenodo.json`. En `creators`, `name` es lo único necesario; `orcid` y `affiliation` son opcionales, y `affiliation` ahí es texto libre, no ROR. El tipo por defecto de lo que archiva desde GitHub es software: para que sea preprint, el archivo tiene que decir `"upload_type": "publication"` y `"publication_type": "preprint"`. El campo `license` admite una sola licencia: cómo declarar MIT y CC BY 4.0 juntas queda por ver al armarlo.

## 29 nov 2026, 17:11 UTC / 14:11 GMT−3 — Opus 5.5 — los dos archivos de metadatos

- **Van los dos** (delamor: *"genial… registrar"*). El `.zenodo.json` es el que lee Zenodo, y hace falta porque `CITATION.cff` solo admite los tipos software y dataset: el preprint se declara en el `.zenodo.json`. El `CITATION.cff` es para GitHub: da el botón "Cite this repository"; Zenodo lo ignora cuando está el `.zenodo.json`.
- **Los dos dicen lo mismo:** autor, ORCID, título y palabras clave. Lo verifica Code al armar la copia (unidad 2).
- **No se usan** `grants` (no hay financiamiento) ni `communities` (se puede agregar después).
- **Orden:** primero el texto 47 (el mecanismo, sondeo); después la unidad 2 de la TASK del repo público (texto 48).

## 29 nov 2026, 17:18 UTC / 14:18 GMT−3 — Opus 5.5 — la licencia del registro; unidades autónomas

- **La licencia** (delamor: *"poné la licencia que corresponda… de acuerdo con tu propuesta"*): el registro de Zenodo dice **CC BY 4.0**, porque lo publicado es un preprint. En la copia pública quedan los dos archivos: `LICENSE` (MIT, el código) y `LICENSE-CC-BY-4.0` (el paper y los documentos). El README dice en una línea cuál cubre qué. `CITATION.cff` declara las dos.
- **Cómo se arman las unidades para Code** (delamor: *"armar unidades para Code de manera que, si llevan tiempo, puedan ser autónomas, con las opciones de decisión, así no mantenemos dos sesiones concurrentes, estando Opus o Code esperando, idle"*): cada texto lleva sus ramas decididas de antemano, con "no sé" primero, y Code sigue de una unidad a la siguiente sin volver a preguntar. Solo se detiene (A1.PAUSA) donde una rama lo dice; lo demás lo reporta y sigue.
- **El texto 48** junta el 47 (el mecanismo) y la unidad 2 de la TASK (la copia), en un solo texto autónomo. Lo que decide el 48 reemplaza a las listas A/B/C/D y al punto 4 de la unidad 2 de `TASK_public_release_repo_v1` ("arreglar las referencias rotas"): el repo pasa como está.

## 29 nov 2026, 17:51 UTC / 14:51 GMT−3 — Opus 5.5 — sin Codespace: la copia la hace Opus

- El Codespace quedó sin horas del mes (vuelven en unos dos días). delamor confirmó que el texto 48 lo hiciera Opus: la copia en la PC (operaciones de archivos, sin correr código del CKM) y, con su sí a los pasos 2 y 3, el mecanismo y la suite. La máquina virtual de la PC no tiene red ni pytest, y su Python 3.10 no tiene `tomllib`: corrieron en el espacio en la nube de Opus, no en la PC.
- **`ckm-paper` es un repo aparte** (delamor preguntó si commitea o pushea al HEAD de `ckm`): sin historia común, sin remote, al lado de `ckm`. Recibe destino cuando delamor cree `gadanindelamor/ckm-paper` en GitHub.
- Resultado en `docs/tasks/REPORT_public_release_copy_v1.md`; los reportes del mecanismo y la salida de la suite, en `process/copia_publica_29nov2026/`.

## 29 nov 2026, 20:37 UTC / 17:37 GMT−3 — Opus 5.5 — sin Codespace: el texto 48, por otro camino; cierre

- **El Codespace se quedó sin horas** (aviso de GitHub; delamor: *"faltan 2 días aprox."*). delamor confirmó que Opus hiciera las tres unidades del texto 48: la copia con operaciones de archivos en la máquina virtual de su PC; el mecanismo y la suite **en la nube de Anthropic, no en la PC** (delamor: *"sí, confirmo 2 y 3"*). Excepción de hoy a la regla de que el código corre sólo en el Codespace; la máquina virtual de la PC no tiene red ni pip, y tiene Python 3.10.
- **Resultado:** `docs/tasks/REPORT_public_release_copy_v1.md`. La copia `ckm___source\ckm-paper` (`42db0d0`, sin remote); el mecanismo sobre la copia (reportes en `docs/indice/`, 29 nov 17:42 y 17:43 UTC); la suite, incompleta por dependencias que no se pudieron instalar (log en `logs/`). Lo que falta queda para Code en el Codespace.
- delamor sobre `ckm-paper`: *"ahh, perfecto… es repo"*: no es un clon de `ckm`, no comparte historia ni HEAD, y no pushea a ningún lado hasta que delamor cree el repo en GitHub.
- **Estado al cortar:** `docs/opus/ESTADO_al_cortar_29nov2026.md`.
