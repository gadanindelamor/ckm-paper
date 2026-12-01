# Texto para Code — 30 v2 — repo ckm — el mecanismo: relevar, glosarios, contrastar, final — 10 nov 2026 (Opus 5.5)

*Reemplaza entero al texto 30 (v1, `ca94d31`). Si delamor ya te pegó el v1, vale éste.*

*Pedido de delamor (10 nov):*
- *"relevar los assets a nivel scripts/skills/artifacts/plugins y las líneas de comando bash/git … contrastar contra / completar / unificar los assets con el mecanismo propuesto … mecanismo FINAL";*
- *y después: "abandonar un frente… listado de frentes sujetos a abandono, pendientes, bloqueados, por device · glosario de códigos: clave, frase, dónde se amplía · glosario de términos, de objetos, tales como la ficha de objetos o módulos ya existentes abandonados, fórmulas, OP, analytics de las DEFS · glosario de scripts de python · trackear archivos generados".*

*Origen: la conversación del 10 nov (`docs/opus/decisiones_en_el_acto.md`). Verificado por Opus contra el repo de la PC en `ca94d31`, a las 04:35 UTC / 01:35 GMT−3. Va antes de la Fase D.*

```
Code: texto 30 v2 (reemplaza al v1). El mecanismo que vuelve mecánico lo
que en los textos 27 a 29 se hizo a mano, que muestra las divergencias en
vez de esperar a que alguien las busque, y que genera los listados que hoy
no existen. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase y el push los hacés vos.
- Leé docs/tasks/BANDEJA_opus.md: desde el 9 nov Opus te escribe ahí, y
  vos seguís escribiendo en docs/tasks/BANDEJA_code.md.
- Primero (0): evaluá el texto contra el repo y reportá las tensiones. Si
  alguna cambia lo que se pide, A1.PAUSA ahí.
- (1) a (4) son una unidad, con reporte parcial al cerrar cada uno, y
  A1.PAUSA al final del (4). El mecanismo lo pidió delamor: está abierto.
  En este texto se diseña entero y se arman los primeros borradores de los
  listados. Construir el mecanismo va en el texto siguiente, después de un
  checkpoint para mirar el diseño y su costo.
- No se toca código, ni process/, ni registers/, ni el paper. No se corre
  ningún vivo. NO se le pasa a pytest nada que no sea tests/
  (iap_chatroom/tests/ y experiments/ tienen drivers que escriben al
  importarse: P23).
- Las horas, interpoladas de date -u, en UTC y GMT−3. Commits nombrando
  los archivos; los mensajes largos, por archivo. Sin la línea
  Claude-Session.
- El diseño va a docs/tasks/MECANISMO_texto30.md. Los listados, cada uno
  en su archivo, en un lugar que propongas (por ejemplo docs/indice/).

EL MECANISMO PROPUESTO (Opus y delamor, 10 nov). Es el punto de partida,
no una orden: el (3) lo contrasta y el (4) lo corrige.
- Una sola fuente. Algo como una config del proyecto, unívoca y
  estricta, que declara qué existe, dónde está, de qué commit es y qué
  afirma: los archivos de estado, los drivers, los defaults, los REG, las
  versiones, los tests, los frentes, los códigos. De ahí se genera lo
  fáctico de los docs: listas, conteos, rutas, CHANGELOG y los listados
  del (2). Lo generado no diverge, porque no lo escribe nadie.
- Comparaciones que muestran y se detienen. El mecanismo no resuelve una
  divergencia: la muestra y para. Es la invariante I5 de la regla TRUST
  ("el paso 3 no se automatiza; su equivalente mecánico es detenerse").
  Ejemplos que ya aparecieron a mano:
  · un docstring dice "devuelve None" y el código nunca lo devuelve;
  · una lista escrita contra la lista real (ARCHIVOS_DE_ESTADO contra lo
    que el canal escribe);
  · una ruta o una función citada que no existe;
  · una cita por línea vencida;
  · un número que el paper cita contra el JSON del que sale;
  · un test que lee un archivo sin trackear.
- A mano, lo que dice qué hace algo y por qué. Ahí el desfase entre lo
  escrito y el código es la señal, y lo revisa alguien.
- El mecanismo es un instrumento, y se le hace lo mismo:
  · un ancla: divergencias plantadas a propósito (control positivo), y la
    prueba de que las encuentra;
  · M.M.: declara qué compara y qué no. Lo que no compara no está
    verificado, aunque el reporte salga limpio. (M.M. no habla de la
    verdad: pide que no haya distancia entre lo declarado y lo hecho.)
  · NEWTON: cada reporte es un juicio fechado, en un commit. Una
    divergencia encontrada después no vuelve mentira al reporte anterior:
    lo fecha. Los reportes se agregan; no se reescriben.
- Nada se borra. Ninguna corrida puede escribir sobre un estado existente
  sin preservarlo antes (mover a process/ con fecha, como hace
  preservar_estado() en el caso vivo). P23 pasó porque los drivers
  armstrong no lo hacían.
- Lo que se revisa periódicamente es sólo el mecanismo: qué compara, qué
  genera, si sigue mirando lo que importa.

(1) RELEVAR los assets que usás para trabajar. Por cada uno: qué es,
dónde vive (en el repo, sólo en el Codespace, o sólo en la sesión), qué
hace, desde cuándo, si se reusó y si es generalizable.
- Scripts: los que escribiste para verificar en los textos 27 a 29 (el
  chequeo de los None contra los return, el verificador de rutas con sus
  falsos positivos, la comparación sha256 del histórico, las mutaciones
  de control, el conteo de defs y clases, los de los JSON de §6.9, y los
  que no nombro). Si no están guardados, decilo, y reconstruí los que se
  puedan desde lo que dicen tus reportes de la BANDEJA, declarado así.
- Skills, plugins y artifacts que tengas disponibles en el Codespace, y
  lo que haya en .claude/ (en el Codespace; en la PC de delamor hay un
  .claude/settings.json sin trackear).
- Las líneas de comando: las de bash y git que usás siempre (el arranque,
  el pull --rebase, la suite en serie, git log anclado al commit, git mv,
  git check-ignore, date -u interpolado…). De dónde salen, si están
  escritas en algún lado (protocolo, CLAUDE.md, CONVENTIONS) y cuáles no.
- Los mecanismos que ya existen en el repo y son parte de esto:
  preservar_estado(), run_store, testpaths = ["tests"] en pyproject.toml,
  tests/conftest.py, iap_chatroom/correr_caso0.sh, tools/keepalive.sh.
- Los scripts que sirvan y no estén guardados se guardan ya, en un lugar
  que propongas (por ejemplo tools/verify/), con docstring: qué compara,
  desde cuándo, de qué texto salió, si es reutilizable o de una sola vez.
  Guardarlos es aditivo: no necesita OK.

(2) LOS LISTADOS QUE HOY NO EXISTEN. Primeros borradores, armados desde
el repo y declarados como borradores. Cada fila dice de qué fuente sale,
para que después los genere la fuente única.
- Frentes. Cada frente abierto, pendiente o bloqueado: qué es, en una
  frase; su estado; de quién depende (delamor, Opus, Code, un device de
  IAP); desde cuándo; dónde está escrito. Y aparte, los candidatos a
  abandono: los que llevan tiempo sin movimiento o quedaron sin razón.
  Proponés, no abandonás: abandonar un frente lo decide delamor (E6).
  Fuentes: el PLAN de cierre, el ESTADO más nuevo de docs/opus/, los
  ESTADO_* de docs/tasks/, DECISIONES_opus.md, las PENDIENTES de
  docs/opus/ y las TASK de docs/tasks/.
- Glosario de códigos. Clave · frase corta · dónde se amplía (archivo y
  sección o función, no línea). Las familias que aparecen: P (preguntas y
  predicciones: ojo, son dos cosas con la misma letra), E1–E6, A1–A5,
  AUTO-n, CPn, I1–I5, R01–R17, F, D, C, los textos para Code por número,
  las TASK, los REG. Si una clave significa dos cosas, va con las dos y se
  marca.
- Glosario de términos y objetos. Cada objeto del modelo y del
  instrumento (W, W_eff, Δ_r y sus partes, N_eff, D_ckm, la regla de
  empate y ε, Monitor, COCO, calibrate, el segmento, el presente vertical,
  la Config, el gatekeeper, Firma_CKM, …): qué es, en una frase; su
  fórmula si la tiene; dónde se define (DEFS y sección, código y
  función); su estado (vivo, renombrado, archivado, abandonado) y desde
  cuándo. Incluí los módulos y objetos abandonados o archivados
  (FabricationService en process/, analytics.py que sólo vive offline,
  CKMGraph, …). Dos bases:
  · la grilla de objetos de la DEFS v20, sección "OP. Analytics global
    del instrumento" (docs/defs/DEFS_CKM_estado_actual_v20.md), y el
    borrador de grilla para la v21 en el §10 de
    docs/opus/REVISION_DEFS_v20_OP_N_neel_salamanca_criterios_30oct2026.md;
  · las FICHAS del 6 oct (docs/opus/FICHAS_elementos_ckm_v1_copia_06oct2026.md):
    una ficha por elemento (a quién sirve, origen, definición, qué hace,
    régimen, ubicación, si el nombre dice lo que hace). Se abandonaron
    después del 7 oct; su plantilla puede servir de forma para el
    glosario. Decí si sirve o por qué no.
- Glosario de scripts de Python. Los .py del repo (hoy: 54 en
  experiments/, 61 en tests/, 34 en iap_chatroom/tests/, 67 en process/,
  más services/ e iap_chatroom/): qué hace, en una frase; si es servicio,
  driver, test, copia o traza; si escribe y dónde (con ruta fija o por
  state_dir); si corre desde el repo; si alguien lo importa. Los que
  escriben al importarse van marcados (son los de P23). Si no alcanza la
  sesión, priorizá los que escriben y los que el paper cita.

(3) TRACKEAR LOS ARCHIVOS GENERADOS. El inventario de lo que las
corridas generan (estados, salidas JSON y JSONL de drivers, logs, figuras):
- qué está trackeado y qué no;
- qué tests o drivers leen archivos sin trackear (el patrón de P23), y qué
  pasa si faltan o cambian;
- qué escribe sobre un archivo existente sin preservarlo antes;
- tu propuesta: qué se trackea, qué se preserva con fecha, qué se declara
  como no reproducible. Nada se borra; para sacar algo del índice, eso es
  de la Fase D y de delamor.
Lo que sea trackear un archivo nuevo es aditivo: proponelo, y si es un
estado que un test lee y está intacto, trackealo ya, declarado.

(4) CONTRASTAR Y EL MECANISMO FINAL.
- Contrastar, completar, unificar: el relevamiento (1), los listados (2)
  y el inventario (3) contra el mecanismo propuesto. Qué partes ya
  existen como asset, cuáles a medias, cuáles faltan; qué asset no encaja
  (o le falta al mecanismo); qué está repetido (unificar) o hace dos cosas
  (separar); qué comandos de bash/git deberían ser parte del mecanismo y
  dejar de vivir en la memoria de cada sesión; el balance de las
  referencias por línea (generarlas en la corrida, que no cuesta
  mantenimiento, o un nombre de función).
- El mecanismo final, diseñado entero y sin construir:
  · la fuente única: qué declara, en qué formato, dónde vive, quién la
    escribe, y qué se genera de ella (incluidos los listados del (2));
  · la lista de comparaciones, cada una con: qué compara, contra qué,
    cuándo corre, qué hace cuando encuentra (mostrar y detenerse) y su
    divergencia plantada;
  · qué queda a mano, y por qué;
  · cómo se garantiza que ninguna corrida pise un estado sin preservarlo;
  · cuándo corre (antes de cada push, antes de un vivo, antes del tag) y
    quién lo corre;
  · qué no compara (M.M.), dicho explícitamente;
  · cómo se fecha cada reporte (NEWTON) y dónde se guardan;
  · el costo: cuánto tarda, qué rompe si falla, cómo se revisa;
  · qué cambia en el protocolo, en CLAUDE.md y en CONVENTIONS si se
    adopta;
  · un plan de construcción por pasos chicos, cada uno con su criterio de
    cierre verificable.

Al final:
- La suite completa, en serie (python -m pytest tests), con cuántos tests
  se recolectan (994 el 9 nov). P23 sigue abierta: se esperan los 6 fallos
  de tests/test_seleccionar_contra_la_relajacion.py. Si aparece otro,
  nombralo (sin pasar la salida por tail): va al registro de
  intermitentes.
- El REPORTE en la BANDEJA: lo hecho por punto, con commits; dónde quedó
  cada archivo; qué scripts guardaste y qué archivos trackeaste; lo que no
  pudiste relevar, y por qué; las divergencias tuyas.
- A1.PAUSA.

Si no alcanza la sesión, cortá al cerrar un punto, con el reporte parcial
hecho y el lugar exacto donde quedaste.
```
