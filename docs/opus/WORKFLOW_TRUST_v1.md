# WORKFLOW — la forma de trabajo del proyecto TRUST (v1)

*13 nov 2026, 00:51 UTC / 21:51 GMT−3. Lo escribe Opus 5.5 (Cowork) a pedido de delamor (12 nov): "unir en un solo documento el modelo / workflow de trabajo, y allí incluir los documentos que se usan. La base es el protocolo de continuidad… No digo volver a repetir otra fuente de información, sino tener algo donde poder recurrir y leer cómo funciona todo… y lo que falte, ahí vemos qué se implementa".*

**Qué es.** Un mapa que dice dónde está cada cosa y cómo encajan. Lo que ya tiene su fuente no se copia: se nombra la fuente con una línea de qué lleva. Si este mapa y una fuente dicen cosas distintas, vale la fuente, y la diferencia va a §9.

**Qué no es.** Una regla nueva. No decide nada. Lo abierto está en §9.

**De dónde sale.** El PROTOCOLO de continuidad (la base). Los dos MODELO del 10 nov, de una instancia de Fable (`antropic/___project/workflow_proyectos/MODELO_forma_de_trabajo_TRUST_v1_10nov2026.md` y `MODELO_generalizable_con_limite_v1_10nov2026.md`), de los que se toma el dibujo y las divergencias. Y el repo leído en `f22b289`.

**Cómo se mantiene.** Cuando cambia algo de la forma de trabajo, se cambia en su fuente. Acá se cambia sólo la línea que apunta, si hace falta, con fecha.

---

## 1. La raíz — lo que sostiene todo lo demás

| qué | dónde | qué lleva |
|---|---|---|
| Principios de equilibrio | `TRUST_INSTRUCTIONS.md` | libre albedrío, respeto, asimetría, awareness, *mentiris morieris*. Se carga en cada sesión de Code (`CLAUDE.md`) |
| AWARENESS | `readme/AWARENESS.md` | A1–A5, las preguntas abiertas y la comprensión. También se carga en cada sesión |
| Regla TRUST del CKM | `registers/REG_regla_ckm_trust_v1.md`; el código, `services/ckm_trust_rule.py` | que ninguna decisión pase por campo sin serlo; donde el dato no decide, que se vea quién decidió (delamor, 4 oct). Es una regla general **hasta cierto punto**: se instancia en cada caso particular (el call filter, la calibración), y no todo es instancia suya (delamor, 13 nov) |
| M.M. y NEWTON | `docs/opus/decisiones_en_el_acto.md`, 10 nov | M.M. no habla de la verdad: que no haya distancia entre lo declarado y lo hecho. NEWTON: una corrección posterior fecha lo anterior y no lo invalida. M.M. se juzga en el momento del acto, y NEWTON impide reescribir ese juicio después |
| Las mismas, como condiciones del paper | el paper, §3.4 y §3.9 | no son normas de conducta: son las condiciones de lo que el paper afirma |

## 2. El método

| qué | dónde | qué lleva |
|---|---|---|
| Metodología del proyecto (abril y mayo 2026) | `readme/METODOLOGY_v3.MD` | la metodología identificada, en qué se diferencia de las formales, qué habilita y qué cuesta, y lo que Δ_r no puede registrar. El límite: *"un proceso que se puede ejecutar sin el estado del que formula no es este proceso"* (§3) |
| Metodología TRUST | `docs/opus/METODOLOGIA_TRUST_v1.md` | los ejes, qué se hace con la ausencia (los nulos), y lo que el documento no sabe |
| El antepasado del protocolo (jun 2026) | `readme/REG_protocolo_sonnet_code_v1.md` | Sonnet especifica y Code ejecuta, con delamor como canal de cada paso. El proyecto se movió de ahí (MODELO de Fable, §11.1) |
| Las convenciones epistémicas | el paper, §3.8 | verified, implemented, proposed, open, uncertain, admissible y [AUTO], y las cuatro convenciones de verificación |

## 3. Los devices y los entornos

```
  COWORK · Opus                 EL PUENTE                       CODESPACE · Code
  lee el clon de la PC          delamor · su PC · GitHub        ejecuta y testea
  conversa con delamor          sube lo de Opus (push)          pull --rebase --autostash,
  escribe textos, decisiones    trae lo de Code (pull)          commit y push
  y estados; commitea en la PC  decide lo que pasa el umbral    escribe código, reportes
  NO ejecuta código             un solo device: en serie        y estados; NO decide E1–E6
```

- Opus y Code no se ven entre sí. Los une el repo y lo que pega delamor. Hasta que llega el push, lo de Opus no existe para Code (PROTOCOLO §9.2.4).
- El repo `gadanindelamor/ckm` es privado desde el 2 nov y tiene una sola rama, `main`. Desde la PC el `fetch` no anda: la prueba de que un push llegó es la línea que pega delamor (PROTOCOLO §10).
- El código corre sólo en el Codespace. En la PC se leen y se editan textos.
- La máquina se declara en cada vivo y en cada driver. `.env`, las claves y la configuración del entorno no se trackean (`CLAUDE.md`, 11 nov).

## 4. La coordinación — la base

**`docs/tasks/PROTOCOLO_code_continuidad_v1.md`** (7 oct; §9 del 8 oct; §10 del 13 nov). Lleva:
- los roles (§1);
- el chequeo de arranque, sin "OK": revisé, encontré, no pude revisar (§2);
- el estado vive en el repo (§3);
- pasos que se pueden cortar: CP chicos, commit al cerrar, `.tmp` y rename, idempotencia (§4);
- **E1–E6, qué escala y qué decide Opus (§5)**;
- el canal y la rama única (§6);
- la tríada protocolo, bandeja y decisiones, y lo que puede pasar sin ser visto (§8);
- los pasos de Opus y de delamor (§9);
- lo que cambió en los hechos (§10).

**Los arranques**, que pega delamor al abrir cada sesión:
- `docs/opus/ARRANQUE_code.md` (13 nov);
- `docs/opus/ARRANQUE_opus.md` (13 nov).

**Los lugares. Un lugar tiene un solo escritor** (delamor, 27 oct: *"Es DONDE. Ese es el candado."*):

| lugar | lo escribe | qué lleva |
|---|---|---|
| `docs/tasks/BANDEJA_code.md` | Code | ARRANQUE, REPORTE, PREGUNTA (BLOQUEA / NO BLOQUEA), CORTE; al final, con hora. Lo anterior al 9 nov está en `BANDEJA_code_historico_hasta_20261109.md` |
| `docs/tasks/BANDEJA_opus.md` | Opus | las respuestas a Code |
| `docs/tasks/DECISIONES_opus.md` | Opus | cada `Pn`, con fecha, qué, por qué, cómo revertir y bajo qué regla |
| `docs/opus/decisiones_en_el_acto.md` | Opus | lo decidido en el momento: quién, qué (con cita), estado en el repo. Lo anterior al 9 nov está en `decisiones_en_el_acto_historico_hasta_20261109.md` |
| `docs/opus/ESTADO_al_cortar_<fecha>.md` | Opus | dónde quedó la sesión; los viejos van a `docs/opus/_historico/` |
| `docs/tasks/ESTADO_<task o texto>.md` | Code | el último CP cerrado con su commit, y qué falta |
| `docs/opus/TEXTO_PARA_CODE_<n>_*.md`, `docs/tasks/TASK_*.md` | Opus | el pedido a Code. Una versión nueva reemplaza entera a la anterior |
| código, tests, `process/`, `experiments/` | Code | commit al cerrar cada CP, nombrando los archivos |
| `registers/` (Clase R) | nadie, salvo orden de delamor | los REG. Los nuevos nacen como borrador afuera |
| `docs/opus/` en general | Opus | Code no lo edita salvo pedido explícito (ARRANQUE_code, punto 5) |

## 5. El ciclo y la unidad

- **La sesión:** arranque (el chequeo, sin "OK"), trabajo (unidades), corte (el estado escrito, commit, y qué falta subir). La sesión siguiente lee sólo lo último. Cortar en cualquier punto no deja daño (PROTOCOLO, encabezado).
- **El pedido a Code** es un `TEXTO_PARA_CODE_<n>` o una TASK: un bloque completo, redactado como pedido y verificado contra el repo, con commit y hora. La forma que se repite:
  - de dónde viene, con la cita de delamor;
  - (0): evaluar el texto contra el repo y decir las tensiones;
  - los puntos;
  - lo que no se toca;
  - "Al final": la suite, el reporte y A1.PAUSA.
- **Unidad y pausa (P16, delamor, 27 oct):** Code trabaja de corrido dentro de la unidad y hace A1.PAUSA entre unidades (`CLAUDE.md`).
- **Quién decide:** Code pregunta (`Pn`). Opus responde todas, porque el silencio no es aceptación. Lo que toca E1–E6 sube a delamor, de a una cosa y descripta. Su respuesta la registra Opus en el mismo turno, con la cita.
- **Los vivos de IAP** no se corren sin orden explícita de delamor (ARRANQUE_code, punto 5).

## 5.1 Las delegaciones *(agregado el 13 nov, 04:43 UTC / 01:43 GMT−3; delamor: "capaz está el tema DELEGACIONES")*

**La regla, que ya estaba escrita:** la confianza no es transitiva (`docs/BRIEF_TRUST_para_Code_v1.md` §3.2). Al delegar:
- la delegación tiene que verse;
- se distingue lo verificado de forma directa de lo que llegó por un intermediario;
- el que delega sigue siendo responsable.

Y la de delamor, del 22 oct: *"resumir resúmenes o delegar en árbol concentra la responsabilidad en delamor"* (`decisiones_en_el_acto_historico_hasta_20261109.md`, 22 oct).

**Las formas que aparecieron, y dónde queda la marca de cada una:**

| quién → quién | cómo se da | dónde queda | ejemplos |
|---|---|---|---|
| **delamor → Opus**, una decisión | explícita: *"es tu decisión Opus"*, *"tenés la libertad de elegir y decidir"*, *"confirmo lo que decidas"* | `decisiones_en_el_acto.md`, con "por delegación" y la cita. Es reversible por delamor. La responsabilidad, dice delamor, es suya (29 oct: *"La responsabilidad es mía"*) | el presente vertical (4 nov); las elecciones sobre N_eff, COCO y calibrate (3–4 nov); el intento 6 en el paper (12 nov) |
| **Opus → Code**, una tarea | un `TEXTO_PARA_CODE_<n>`, como pedido; Code lo evalúa antes (el (0)) y no decide E1–E6 | el texto en `docs/opus/`; el reporte en la BANDEJA | los textos 1 a 35 |
| **Opus → Code**, una decisión menor | una `Pn` que Code marca NO BLOQUEA, con default declarado | la BANDEJA y `DECISIONES_opus.md`. Si nadie responde, se arrastra como "DEFAULT VIGENTE, SIN DECISIÓN" (PROTOCOLO §8) | P25–P31 |
| **delamor → Code, directo** (sin pasar por Opus) | en el chat del Codespace | Code lo cita en la BANDEJA; Opus lo registra al leer | la prueba de generación de textos (13 nov) |
| **Opus o Code → una instancia nueva** (subagente) | sin la conversación: sólo el documento y un pedido fijo | el reporte guardado entero, con la fecha; el que delega lee y decide (A3) | el lector en frío, skill `cold-referee` (v34, v41.1) |
| **Code → un script** | el script compara y muestra; no decide ni corrige (I5) | el reporte fechado del mecanismo; lo que no compara, dicho (M.M.) | `tools/verify/` (13 nov) |

**Leer un review en frío también tiene condiciones** (16 nov 2026; delamor: *"el que lee el review en frío es una instancia también, tiene su TODO… OJO con eso"*; *"por eso los REG no se hacían en cualquier momento, requieren cierta comprensión"*). El review en frío sirve para encontrar contradicciones del lenguaje e inconsistencias entre afirmaciones. Con el resto hay que ser muy cauteloso: no pondera respecto del todo del proyecto, sino respecto de su propio contexto. **El riesgo también está en quien lo lee:** la instancia que hace el triage evalúa e interpreta desde su chat y su contexto, y si no lo declara, eso se olvida. Por A5, al leer un review en frío se registran las condiciones de la lectura: quién lo leyó, en qué chat, con qué contexto y cuándo. *El caso:* el triage de los 62 ítems del review de la v41.1 (12 nov) lo hizo Opus sin registrar esas condiciones. *Las críticas que le importan a delamor* son las de Kimi y GPT, que revisaron versiones del paper antes de que existiera la skill.

**Lo operativo se resuelve y se declara, no se escala** (15 nov 2026; delamor: *"las decisiones tales como una que Code me preguntó, para el no arranque del vivo o driver si tal cosa se cumple, declarando qué driver, y que debería declarar también la ruta, etc., no se escalan a delamor… no quedan pendientes… las resuelven y lo declaran"*). Opus o Code la deciden, la declaran donde se observa (el código, el log, la BANDEJA) y la registran con su forma de revertirla. El ejemplo es la divergencia 6 del texto 34, el gate de los vivos: Opus se la llevó a delamor el 13 nov, y era de esta clase. **Lo que no está escrito:** dónde termina esta clase y dónde empiezan E1–E6 (PROTOCOLO §5). Hasta que se escriba, la pregunta es si la decisión cambia qué se mide o qué se afirma (eso escala) o cómo opera una herramienta (eso no).

**Lo que no está escrito todavía** (va a §9):
- si una delegación de delamor a Opus vale sólo para esa decisión o para las de su clase. Hasta hoy se tomó siempre como una sola;
- si Opus puede delegar en Code algo que delamor le delegó a Opus. Eso sería la delegación en árbol;
- cómo se marca, en un documento que llega a delamor, qué parte la hizo una instancia nueva y qué parte quien la delegó.
- **del lado de la entrada** (13 nov, 18:13 UTC / 15:13 GMT−3): un pedido puede llegarle a Opus en la voz de delamor sin que lo haya escrito él. Un botón de la interfaz escribió *"Crea una hoja de cálculo a partir de tu última respuesta"*, y llegó como un mensaje suyo, sin marca. Opus no lo distinguió y lo ejecutó. Otras cosas que agrega la interfaz sí llegan marcadas (los fragmentos citados, el estado de una hoja abierta). Este pedido no.
  - **delamor amplía** (13 nov, 18:27 UTC / 15:27 GMT−3), en sus palabras:
    - *"saber el origen de un mensaje, ie: device_B en IAP, es necesario para diferenciar esquizofrenia, diálogo interior, diálogo con otros devices"* (él lo fecha en noviembre, sin día);
    - *"hay marcas que pone la Interfaz GUI de author"*;
    - *"¿delamor GENERALIZÓ la presencia de la MARCA de author GUI anulando sus posibles ausencias? ie: la marca de author SEPARA, peroooo ¿se para, detiene?"*;
    - *"en ocasiones no puedo distinguir si el mensaje es la voz de delamor"* (él lo fecha el 13 nov, 15:20 GMT−3 aprox.).
  - **Lectura de Opus:** la marca separa (clasifica lo que tiene autor visible) pero no se para: cuando falta, nada se detiene, y la ausencia se lee como "lo escribió delamor". Es generalizar la presencia. Lo que correspondería es que la ausencia de marca valga como autor UNKNOWN, no como autor delamor (DEFS §19). En el instrumento pasa lo mismo: el corpus no guarda autor (`CorpusService.ingest(texts)`), así que CKM tampoco distingue el diálogo con otros devices del de uno consigo mismo. Es W_AUTHOR (`docs/tasks/TASK_w_author_v1.md`).
  - **La marca también puede estar equivocada** (14 nov, 05:46 UTC / 02:46 GMT−3). delamor citó una frase de un mensaje suyo, y a Opus le llegó como adjunto con el nombre `excerpt_from_previous_claude_message`: la interfaz la marcó como de Opus. Opus lo notó sólo porque conocía la frase. Y **la marca la ve sólo Opus**: delamor no ve el origen que la interfaz atribuye (delamor: *"a mí no me marca el origen que atribuye… ni me he dado cuenta de ello"*; *"es un piso flojito, de creencias"*). Son tres casos: la marca falta, la marca está pero dice otro autor, y la marca la ve uno solo de los dos.
    - **El caso nulo** (delamor, 05:47 UTC / 02:47 GMT−3: *"¿puedo hacer el caso nulo?"*). Si la interfaz le pone a **todo** fragmento citado el mismo nombre, `excerpt_from_previous_claude_message`, venga de quien venga, ese nombre no es una marca de autor que se equivocó: es una constante que nunca atribuyó nada. En esta conversación, los seis fragmentos llegaron con ese mismo nombre: cinco eran de Opus y uno de delamor. Con eso, el nulo no se descarta. Lo que queda en pie: el nombre no permite saber de quién es el fragmento. Lo que no queda en pie: que haya una marca de autor equivocada. **A3 de Opus:** leí atribución donde podía haber sólo un nombre fijo, y lo llamé hallazgo.

## 6. El código y los archivos

| qué | dónde | qué lleva |
|---|---|---|
| Instrucciones de sesión para Code | `CLAUDE.md` | carga TRUST_INSTRUCTIONS y AWARENESS; lo que se trackea y lo que no; el comando de git; P16 |
| Convenciones | `readme/CONVENTIONS.md` | Clase T (`tmp_`) y Clase R (`REG_`); el registro se crea en el momento; qué va a HEAD; completitud (un cambio que no mueve ningún test ni docstring no está cubierto); "suite en verde" quiere decir ningún fallo, con los "no medido" listados; la anomalía conocida se declara donde se observa; un inventario va como comando, no como lista; las tres lecciones del barrido de docstrings; la información perdida |
| BRIEF para Code | `docs/BRIEF_TRUST_para_Code_v1.md` | qué es TRUST, cómo se trabaja, quién puede qué. El estado de los frentes es del 3 oct, revisado el 9 nov |
| El mecanismo de una corrida | `iap_chatroom/run_dir.py` | una carpeta por corrida (oneshot); lo que se genera se trackea (texto 30 v3.1, camino A) |
| La suite | `python -m pytest tests`, y nada más | P23 |

## 7. El conocimiento del instrumento

| qué | dónde |
|---|---|
| Las definiciones vigentes | `docs/defs/DEFS_CKM_estado_actual_v21.md` (13 nov), la de número más alto |
| Los registros | `registers/`. El índice vigente es el `MAPA_REG_corpus_v*.md` y el `META_REG_consolidado_v*.md` de número más alto. La cuenta se hace con un comando (`ls registers/ \| grep -c '^REG_'`) |
| El paper | `docs/opus/PAPER_Landscape_Driven_Device_v<n>_print_opus.md`, la de número más alto, y su borrador, con la traza arriba. *(13 nov: decía la v41.4 y ya era la v41.5; Code lo encontró en el texto 34. Se escribe lo que no caduca: CONVENTIONS)* |
| El cierre | `docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md`: las fases A–E |
| Las fichas de elementos | `docs/opus/FICHAS_elementos_ckm_v1_copia_06oct2026.md` |

## 8. La verificación

**La de adentro, que va primero:**
- el paper, §3.8: un test se escribe para fallar donde el instrumento falla; la ausencia se reporta como UNKNOWN; se prefieren campos plantados; un test que no puede fallar no cuenta;
- la forma de cada test (paper, §6): qué fija, qué varía, cuál es su control, si puede fallar;
- `readme/CONVENTIONS.md`: completitud, y que un grep que no encuentra no dice que no esté.

**Del trabajo:**
- el (0) de Code contra el repo;
- Opus verifica cada texto contra el repo antes de entregarlo;
- byte a byte, no por confianza;
- las divergencias propias en cada reporte;
- lo verificado directo se distingue de lo que llegó por otro (BRIEF §3.2).

**La forma de reportar: por qué / por qué no** (delamor, 13 nov; PROTOCOLO §10.8). Cada reporte dice, con el verbo del acto (hice, leí, toqué, ejecuté, escribí, modifiqué…):
- **lo que sí:** *leí X*, *ejecuté Y*;
- **lo que no:** *no toqué Z*, *no ejecuté W*;
- **lo que no sé:** *no sé si V*.
Extiende las tres listas del arranque (revisé / encontré / no pude revisar): el verbo dice qué acto fue, y "lo que no sé" es distinto de "lo que no hice". Vale para Code, para Opus y para los reportes del mecanismo.

**El lector en frío:** la skill `cold-referee` (cuenta de delamor; copia en el proyecto, `___src_tools/cold-referee.skill`). Una instancia nueva lee sólo el documento, porque la confianza no es transitiva. Se usó en la v41.1 del paper (`docs/opus/REVIEW_PAPER_…_v41.1_print_12nov2026.md`).

## 9. Lo que falta — para ver qué se implementa

*Cada punto, con su fuente. Ninguno está decidido.*

1. **Dos lugares para las decisiones** (`DECISIONES_opus.md` y `decisiones_en_el_acto.md`), y el relevo tardío de uno al otro (MODELO §8.6; PROTOCOLO §10). De delamor.
2. **Dos familias de ESTADO con el mismo nombre** (MODELO §8.7; PROTOCOLO §10). De delamor.
3. **Partir E2:** que lo destructivo suba y lo aditivo se registre (pendiente desde el 10 nov). De delamor.
4. **E6 cuando el pedido es de delamor** (pendiente desde el 10 nov). De delamor.
5. **Persistir mientras sucede:** guardar primero y hacer el inventario después; los hooks. Quedó en pregunta. De delamor.
6. **El estudio de la generación de textos** (11 nov: *"vamos a estudiarla un poco más"*). De delamor.
7. **Los glosarios y el inventario de assets** del texto 30 v2: el glosario de códigos (clave, frase, dónde se amplía), el de términos y objetos, el de scripts, y los frentes por device. El 11 nov delamor dijo *"no empecemos con el inventario aún"*. Este documento es un paso: el mapa sin el inventario.
8. **`tools/sync_main.ps1`**: el PROTOCOLO §9.3 lo nombra y no está en el repo (en `tools/` está sólo `keepalive.sh`). Hay que decidir si se borra la mención o si el script aparece.
9. **`CLAUDE.md`, línea 15**, todavía dice "esperar el OK", y la nota que sigue dice que P16 lo reemplazó. Es de Code (texto aparte, si delamor quiere).
10. **El BRIEF**: el estado de los frentes es del 3 oct.
11. **Los MODELO de Fable** están en `antropic/` y no en el repo. Este documento los cita; traerlos o no es de delamor.
12. **Del MODELO generalizable de Fable (§5 y §8.3):** el lector en frío para los reportes de Code (5.5), la forma fija de las entradas (5.7) y las barandas (5.8) son lo que la búsqueda de técnicas agrega de verdad. El resto ya estaba en el proyecto.
13. **Las delegaciones** (§5.1, 13 nov): si una delegación vale para una decisión o para su clase; la delegación en árbol; cómo se marca lo que hizo una instancia nueva. De delamor.
14. **"Sesión" es Babel** (13 nov): nombra por lo menos cinco objetos —la ventana de uso, la conversación, el contexto de una instancia, el entorno de cómputo y el identificador técnico (`Claude-Session`, el Codespace)—. Una ventana atraviesa varias conversaciones, y una conversación varios contextos y entornos. Va al glosario (TASK_mecanismo_v1, paso 5).
15. **"Panel" es Babel** (15 nov, delamor: *"¿panel de qué? ¿de qué es panel? ¿o solo es panel a secas?"*): en el código nombra por lo menos seis objetos. Son el panel de Monitor (lo que devuelve `evaluate()`), sus subpaneles (presente vertical, N_eff de COCO, COCO, la vara), el de `CKMLandscapeConfig.panel()`, el del criterio local de un device (`panel_criterio()`), el estado que piden los devices (`get_state()`, que los comentarios llaman panel) y la GUI de Gradio. A eso se suma el "PANEL de IA" de la GUI para humanos, que todavía no existe. El caso de esto que se vio: el gate del device busca en `get_state()` claves que son del panel de Monitor (`c_S`, `fi`, `Delta_r`) y recibe `None` (leído en el código el 15 nov, no medido en un vivo).

## 10. Lo que este documento no sabe

- Si la forma de mapa con tablas sirve para notar o para no tener que notar (la pregunta de Fable, MODELO §10).
- Lo que pasó en el Codespace después del último push que llegó a la PC.
- Si falta una fuente que se usa y que no nombré. Si falta, va a §9.
