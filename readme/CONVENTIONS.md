# CONVENTIONS.md — Gestion de Archivos CKM

*Mayo 2026 — ultima revision: 9 nov 2026 (texto 29, punto 3). El encabezado decia
"actualizado Jul 2026" y el archivo tenia secciones de sep y nov: la fecha del encabezado se
quedo atras de su propio contenido.*

---

## Problema que esto resuelve

Se perdio informacion de corpus por no registrar outputs experimentales
en el proyecto. Esta convencion previene perdida futura.

---

## Dos clases de archivos

### Clase T — Temporal

Scripts de trabajo, previews, dumps intermedios. Se pueden regenerar.
No requieren respaldo.

Prefijo: tmp_

Ciclo de vida: descartar al cierre de sesion.

---

### Clase R — Registro definitivo

Pares elicitados verificados, resultados experimentales, comparaciones
confirmadas, protocolos operativos. No se regeneran — son la evidencia.

Prefijo: REG_
Formato: REG_[tipo]_[dominio]_[version].md
Extension: siempre .md

---

## Metodo de registro

**Los tres pasos de abajo son de mayo 2026 y describen un flujo que ya no es el que corre**
(revisado el 9 nov 2026, texto 29 punto 3). Decian ser "el unico metodo confiable" y eran los del
chat de un proyecto Claude: crear el REG en los outputs de la sesion, descargarlo, y subirlo a mano.

**Como se hace hoy:** el REG se escribe en el repo, en el Codespace, y se sube con un commit y un
push. No hay descarga ni subida a mano. Lo que **sigue valiendo** de esa epoca son las dos reglas
que no dependen del medio, y por eso quedan:

- **Crear en el momento de la extraccion, no al cierre de sesion.**
- **Mantener los REG pequenos** — solo lo verificado, sin reconstrucciones.

Y una regla del medio de hoy, en lugar de la del copy-paste: **`registers/` es Clase R y los REG
nuevos se entregan como borrador fuera de `registers/`, salvo orden explicita de delamor.** Un
ejemplo de ese pase esta fechado: `REG_p1_p4_no_testeables_en_w_snapshot_v1.md` entro a
`registers/` el 11 oct 2026 con el OK de delamor (`1ffa9e2`).

*El flujo viejo (los tres pasos, y "no usar copy-paste del chat al proyecto" por la corrupcion
Unicode) queda escrito aca como traza de por que la regla existe, no como instruccion.*

---

## Cuando crear un REG

- Al completar una extraccion de pares verificados
- Al confirmar una comparacion C6c
- Al cerrar un experimento con resultados nuevos

No crear REG de reconstrucciones desde memoria — validez limitada.

---

## Repo git — que va y que no va a HEAD

### Va a HEAD (git add / commit / push)
- services/        — codigo de servicios
- experiments/     — scripts y resultados JSON (los dumps de datasets, no)
- tests/           — suites de tests
- registers/       — REG_*.md, Clase R
- docs/*.md        — informes en formato markdown
- process/         — datos de proceso, **menos `process/replay/_private/` y los dumps**
                     (lo dice CLAUDE.md; esta linea decia "process/" sin excepciones)

### NO va a HEAD
- docs/*.docx      — corpus de informes de trabajo
                     Razon: binarios grandes, regenerables desde fuente
                     Viven en el filesystem local — Claude Code los lee ahi
                     **Verificado el 9 nov 2026: ninguno trackeado.**
- *.log            — cualquier log. Esta en `.gitignore` (linea 69).
- logs/            — logs de ejecucion. **El directorio NO esta en `.gitignore`**, solo el patron
                     `*.log`, y eso no alcanza para lo que ya entro.

**Lo que esta regla NO cumple hoy, medido el 9 nov 2026 (texto 29 punto 3):** hay **tres `.log`
trackeados** — `logs/find_965_v3.log`, `logs/run_v8g.log` y
`process/experiments/explore_tables.log`. Entraron antes de que existiera el patron, y
**`.gitignore` no destrackea lo que ya esta en el indice**: solo evita que entre lo nuevo. Sacarlos
es una decision (toca el indice), no una correccion de esta pagina, y queda declarada, no hecha.

Regla: si .gitignore lo rechaza, no usar -f para forzarlo.
Los .docx son corpus, no codigo. No pertenecen al repo.

---

## Cambios de comportamiento — completitud, no solo regresion

*Sep 2026 — gadanin.delamor + Claude Code (Opus 5)*

"N tests pasan sin cambios" verifica **correccion hacia atras**: lo que antes
andaba sigue andando. No verifica **completitud**: que lo que cambio este
observado por algun test o descrito por algun docstring.

Regla: en todo cambio de comportamiento, preguntar
**¿que test deberia haber cambiado con esto? ¿que docstring?**
Si ninguno se mueve, lo cambiado no esta cubierto — se declara como hueco y
se agrega el test que lo observa antes de dar el cambio por verificado.

Aplica igual a docstrings: se revisan el del modulo y los de las funciones
tocadas, no solo las lineas editadas.

Por que (2026-09-18):
- `5aa3504` cambio todas las W del proyecto y `7bf485b` cambio σ_prompt en
  todo panel; la suite siguio pasando sin cambios. Nadie observaba W ni σ.
- NodeExtractor —el servicio que decide que existe— tenia 6 tests de forma;
  ninguno habria detectado la re-extraccion por texto ni la busqueda por
  substring, activas desde hacia meses.
- El docstring de modulo de monitor_service seguia diciendo "rechazos…
  relax expulso" despues de cinco cambios en el dia.

La rama que no recibe atencion no falla: queda. Crece la funcionalidad,
el alcance del codigo, y la suite y los docstrings siguen describiendo la
version anterior.

### "La suite en verde" quiere decir ningun fallo — y los "no medido" se listan

*11 nov 2026 — texto 31 v2, punto 4. Decision de Opus confirmada por delamor.*

**Verde = cero fallos.** Un test que no se corrio **no es un test que paso**:
es una medicion que no se hizo. Los dos se reportan, y por separado:

    recolectados · pasaron · fallaron · NO MEDIDOS (con el motivo de cada uno)

**Un "no medido" nunca se esconde.** Se reporta con su motivo escrito y
fechado, en el docstring del test y en el mensaje del `skip`, y se lista en el
reporte de la suite. `pytest -rs` los imprime con su motivo; sin esa bandera un
skip es una `s` muda, y una `s` muda es una medicion que desaparecio.

**Por que esto es una convencion y no una excepcion** (P23): el 9 nov 2026 se
piso el corpus de 40 textos que media
`tests/test_seleccionar_contra_la_relajacion.py`, y seis tests pasaron a
fallar. **Fallar decia algo falso** —que `_seleccionar` esta mal—, cuando lo
que faltaba era el **insumo**. Es la convencion del paper §3.8: la ausencia de
medicion se reporta como UNKNOWN, **nunca con un valor de la escala**. Un
fallo y un no-medido son dos cosas distintas, y mezclarlas pierde las dos.

**La condicion de un "no medido" se escribe sobre lo que falta, no sobre su
sintoma.** La guarda de esos seis tests miraba si el archivo existia; el 9 nov
el archivo existia **con otro contenido**, asi que la guarda no vio nada.
Desde el 11 nov la condicion es *"no es el corpus que se midio"*
(`len(texts) != 40`), y la mide `tests/test_corpus_medido_no_medido.py` con un
control positivo y una mutacion.

---

## Una anomalia conocida se declara donde se observa

*6 nov 2026 — gadanin.delamor + Claude Opus 5.5 (Cowork) + Claude Opus 5 (Code)*

**Una anomalia conocida se declara donde se observa (docstring, mensaje del
assert, log), fechada, no solo en la BANDEJA.**

Dos fechas, y las dos van: **desde cuando se conoce** la anomalia, y **cuando
se escribio** la declaracion.

Por que: la BANDEJA la lee quien la busca. El que se topa con la anomalia
—un test intermitente, un valor raro en un panel— la ve en el lugar donde
falla, y si ahi no dice nada tiene que **adivinar si es una alarma**. Esa duda
se instala en el proximo que mire, y volver a medir lo ya medido gasta el
recurso escaso.

Es la misma regla que la hora en cada ESTADO: la condicion va pegada a lo que
se ve, no en un indice aparte.

El caso que la origino: `tests/test_oda_continuo.py::test_una_decision_por_
vuelta_aunque_entren_varios_mensajes` fallaba 1 de 3 en la suite completa y
pasaba aislado. Se supo el 4 nov 2026 y quedo solo en la BANDEJA. La ventana
era del test —dos vueltas dentro de `duration = 0,04 s`—, no de la propiedad,
y eso recien se leyo el 5 nov. Hoy esta declarado en el docstring del test y
en el mensaje de su assert, con las dos fechas.

---

## Inventario REG — **no se lleva a mano**

*Revisado el 9 nov 2026 (texto 29 punto 3).* Aca habia una tabla de **seis** archivos con estado
"en proyecto". Medido hoy: **`registers/` tiene 130 archivos, 118 de ellos `REG_*`**, y de los
cinco que la tabla nombraba, **tres no estan en el repo**
(`IAC_extraccion_oposicion.md`, `REG_pairs_createdbate_guncontrol_v1.md`,
`PROTOCOLO_ELICITACION_v2.md`) — eran del proyecto Claude, que es lo que "en proyecto" queria
decir, y no del repositorio.

**Un inventario copiado a mano envejece sin avisar: queda escrito el comando, no la lista.**

```bash
ls registers/ | wc -l          # cuantos archivos hay
ls registers/ | grep -c '^REG_'  # cuantos son REG
```

Los indices que si se mantienen son los `MAPA_REG_corpus_v*.md` y los `META_REG_consolidado_v*.md`
de `registers/`: el de version mas alta es el vigente.

---

## Lo que no caduca y lo que caduca — las dos lecciones del barrido de docstrings

*9 nov 2026 — de la revision de docstrings contra codigo del texto 28 (reporte de Code en
`docs/tasks/BANDEJA_code.md`, 7 nov 2026; tabla completa en
`docs/REVISION_docstrings_texto28.md`). **Son reglas del repo, no del texto.** Salieron de leer 229
docstrings contra el codigo y encontrar 60 divergencias, en las que **no se movio ni un test**.*

### 1. Una afirmacion atada a un instante, escrita sin su instante, se vuelve falsa en silencio

La que lleva fecha envejece **a la vista**. La que no, **cambia de valor de verdad sin que nada
avise**, y nada en la suite la obliga a seguir siendo cierta.

**Lo que no caduca, en lugar de lo que si:**

| en vez de | escribir |
|---|---|
| el numero (`n_runs = 1000`) | **la constante** (`ckm_landscape_config.N_RUNS_DEFAULT`) |
| la linea (`coco.py:94-96`) | **la funcion o el nombre** (`COCO.observe`, `REGLA_DE_EMPATE`) |
| el estado de ese dia (*"no se modifico — confirmado con git status"*) | **la propiedad verificable**, o la afirmacion **con su fecha** |

Medido: de las **seis** citas de la forma `archivo.py:NN` que habia en los ocho drivers del §6.9,
**las seis** apuntaban a otra cosa el dia que se las leyo. No es una tendencia: es lo que pasa.

### 2. Un grep que no encuentra no dice que no este: dice que no esta escrito asi

Antes del comando, nombrar **que concepto** se busca y **bajo que otros nombres** puede estar.

- La misma afirmacion —*"las dos W_eff no se unifican"*— estaba en **cuatro** lugares; el barrido
  por la **formula** encontro uno. Los otros aparecieron buscando la **frase**.
- Y al revés: `max_tokens = <numero>` en `groq_provider` dio **0**, y el fix **estaba** — el valor
  sale de `techo_de_salida(self.model)`.

### 3. Un rango o un valor sacado del principio de la tabla no es el rango

*Agregada el 9 nov 2026, del cierre de los bloques (C) y (D) del mismo barrido.*

**Los extremos citados pueden existir y no ser los extremos.** Tres casos, el mismo gesto:

- **"13 %–22 %"** (de los estados que el float64 mandaba a otro sucesor): el rango real sobre las
  14 W es **5,1 %–21,5 %**. El 22 % era el maximo; el 13,4 % era **la tercera fila**. Once de las
  catorce estaban por debajo.
- **"denominador 12"**: `q` toma **once valores entre 9 y 29** sobre esas mismas 14 W. El 12 era la
  primera fila.
- **El ancla `AMP=0 -> A0=2`** de `calibrate_W_mixta`: el script midio **3** y lo dejo escrito en su
  propia salida (`match: false`), y el docstring siguio listandola como verificada.

Regla: **un rango se mide sobre la poblacion entera, o se declara sobre que subconjunto se midio.**

## Nombres en inglés — la regla de siempre

*Escrita el 15 nov 2026 (19:50 UTC / 16:50 GMT−3) por Opus 5.5, a pedido de delamor ("anota, registra y toca"). La regla se había dicho muchas veces: en los chats (por ejemplo el 20 oct: "CKM todavía no es bilingüe") y en textos para Code (texto 28, 9 nov: "Nombres nuevos en inglés"). Pero quedaba dentro de una tarea, y lo que no está acá no llega a la instancia siguiente. El 14 nov entraron `fuente/`, `mecanismo/`, `correr.py` y `verificar_*.py`, en castellano, sin que nadie lo viera.*

**Los nombres nuevos van en inglés:** archivos, carpetas, módulos, funciones, clases, variables, claves de diccionarios y de JSON, columnas, placeholders, y todo texto que lea un modelo (prompts, plantillas, marcadores como `UNKNOWN`).

- **Por qué (delamor):** lo bilingüe aumenta la complejidad de forma polinomial y sin necesidad. De maneras que no se sospechan, vuelve incierto el supuesto determinismo, y nadie se toma la molestia de preguntar qué pasa si. Un caso concreto: el mecanismo compara por igualdad de string, así que un objeto con un nombre en cada idioma son dos objetos para el instrumento.
- **Por qué no (delamor):** el castellano refleja condiciones inherentes al proyecto. Está en las variables, en los textos y en la forma de los mensajes de delamor. Y hay un costo de refactoring y de consistencia.
- **Lo que la regla no toca:** el contenido. Los textos del corpus, los nodos que se extraen, los mensajes de delamor, los `.md` y los docstrings siguen en el idioma en que se escriben.
- **Lo que ya existe no se renombra en silencio.** Un renombre es una TASK, con sus rutas medidas (el mecanismo encuentra las citas que se rompen). La traza fechada no se reescribe: el nombre viejo queda con su fecha (el par nombre–fecha, DEFS §N).
- **No cambiar también es una decisión, y se evalúa con la misma firmeza** (delamor, 15 nov: *"que no se detengan a pensar en por qué y qué impacto tiene NO cambiarlos al inglés, al menos con la misma firmeza con que evalúan el impacto de refactoring, regresión, etc."*). Cuando un nombre en castellano aparece en algo que se toca, el reporte pesa los dos lados: lo que cuesta cambiarlo (rutas, tests, citas) y lo que cuesta dejarlo (otro nombre para el mismo objeto, otra igualdad de string que no se cumple). El costo de no cambiar no deja diff, y por eso no se ve.
- **Una carpeta en inglés con archivos en castellano adentro** (`verify/verificar_*.py`) es el caso más chico de lo que la regla evita.

---

## Informacion perdida — registro para no repetir

- pairs_neg.json CKM dominio: perdido. No reconstruir desde memoria.
- Datos crudos extraccion IAC sesiones anteriores: perdidos.
- Leccion: el REG se crea en el momento de la extraccion.
