# Texto para Code — 30 — repo ckm — el mecanismo: relevar, contrastar, final — 10 nov 2026 (Opus 5.5)

*Pedido de delamor (10 nov): "relevar los assets a nivel scripts/skills/artifacts/plugins y las líneas de comando bash/git … contrastar contra / completar / unificar los assets con el mecanismo propuesto … mecanismo FINAL". Origen: la conversación del 10 nov sobre P23, los rebuilds de la documentación y M.M. con NEWTON (`docs/opus/decisiones_en_el_acto.md`, 10 nov). Verificado por Opus contra el repo de la PC en `3fa26b4`, a las 04:15 UTC / 01:15 GMT−3. Va antes de la Fase D: la corrida del mecanismo es la foto de que, en el commit del tag, lo que los docs afirman y lo que el código hace coinciden en lo comparable.*

```
Code: texto 30. El mecanismo que vuelve mecánico lo que en los textos 27 a
29 se hizo a mano, y que muestra las divergencias en vez de esperar a que
alguien las busque. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase y el push los hacés vos.
- Leé docs/tasks/BANDEJA_opus.md: desde el 9 nov Opus te escribe ahí, y
  vos seguís escribiendo en docs/tasks/BANDEJA_code.md.
- Primero (0): evaluá el texto contra el repo y reportá las tensiones. Si
  alguna cambia lo que se pide, A1.PAUSA ahí.
- (1), (2) y (3) son una unidad, con reporte parcial al cerrar cada uno, y
  A1.PAUSA al final del (3). En este texto NO se construye el mecanismo:
  se diseña entero. Construirlo es el texto que sigue, con el OK de
  delamor (abre una TASK: E6).
- No se toca código, ni process/, ni registers/, ni el paper. No se
  corre ningún vivo. NO se le pasa a pytest nada que no sea tests/
  (iap_chatroom/tests/ y experiments/ tienen drivers que escriben al
  importarse: P23).
- Las horas, interpoladas de date -u, en UTC y GMT−3. Commits nombrando
  los archivos; mensajes largos por archivo. Sin la línea Claude-Session.
- Todo lo que escribas va a docs/tasks/MECANISMO_texto30.md (un archivo,
  una sección por punto). Los scripts que encuentres y sirvan, se guardan:
  ver (1).

EL MECANISMO PROPUESTO (Opus y delamor, 10 nov). Es el punto de partida,
no una orden: el (2) lo contrasta y el (3) lo corrige.
- Una sola fuente. Algo como una config del proyecto, unívoca y
  estricta, que declara qué existe, dónde está, de qué commit es y qué
  afirma: los archivos de estado, los drivers, los defaults, los REG, las
  versiones, los tests. De ahí se genera lo fáctico de los docs (listas,
  conteos, rutas, CHANGELOG). Lo generado no diverge, porque no lo escribe
  nadie.
- Comparaciones que muestran y se detienen. El mecanismo no resuelve una
  divergencia: la muestra y para. Es la invariante I5 de la regla TRUST
  ("el paso 3 no se automatiza; su equivalente mecánico es detenerse").
  Ejemplos que ya aparecieron a mano: un docstring dice "devuelve None" y
  el código nunca lo devuelve; una lista escrita contra la lista real
  (ARCHIVOS_DE_ESTADO contra lo que el canal escribe); una ruta o una
  función citada que no existe; una cita por línea vencida; un número que
  el paper cita contra el JSON del que sale.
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
  de control, el conteo de defs/clases, los de los JSON de §6.9, y los que
  no nombro). Si no están guardados, decilo, y reconstruí los que se
  puedan desde lo que dicen tus reportes de la BANDEJA, declarado así.
- Skills, plugins y artifacts que tengas disponibles en el Codespace, y
  lo que haya en .claude/ (en el Codespace y en el repo).
- Las líneas de comando: las de bash y git que usás siempre (el arranque,
  el pull --rebase, la suite en serie, git log anclado al commit, git mv,
  git check-ignore, date -u interpolado…). De dónde salen, si están
  escritas en algún lado (protocolo, CLAUDE.md, CONVENTIONS) y cuáles no.
- Los mecanismos que ya existen en el repo y hacen parte de esto:
  preservar_estado(), run_store, testpaths = ["tests"] en pyproject.toml,
  tests/conftest.py, iap_chatroom/correr_caso0.sh, tools/keepalive.sh.
- Los scripts que sirvan y no estén guardados se guardan ya, en un lugar
  que propongas (por ejemplo tools/verify/), con docstring: qué compara,
  desde cuándo, de qué texto salió, si es reutilizable o de una sola vez.
  Guardarlos es aditivo: no necesita OK.

(2) CONTRASTAR, COMPLETAR, UNIFICAR. El relevamiento contra el mecanismo
propuesto:
- qué partes del mecanismo ya existen como asset (y dónde), cuáles
  existen a medias, cuáles faltan;
- qué assets no encajan en ninguna parte del mecanismo (o le faltan al
  mecanismo propuesto);
- dónde hay dos assets que hacen lo mismo (unificar), o uno que hace dos
  cosas (separar);
- qué comandos de bash/git deberían ser parte del mecanismo en lugar de
  vivir en la memoria de cada sesión;
- el balance de las referencias por línea: cuándo conviene generarlas en
  la corrida (no cuestan mantenimiento) y cuándo un nombre de función.

(3) EL MECANISMO FINAL, diseñado entero, sin construir:
- la fuente única: qué declara, en qué formato, dónde vive, quién la
  escribe y qué se genera de ella;
- la lista de comparaciones, cada una con: qué compara, contra qué,
  cuándo corre, qué hace cuando encuentra (mostrar y detenerse), y su
  divergencia plantada;
- qué queda a mano, y por qué;
- cómo se garantiza que ninguna corrida pise un estado sin preservarlo;
- cuándo corre (antes de cada push, antes de un vivo, antes del tag) y
  quién lo corre;
- qué no compara (M.M.), dicho explícitamente;
- cómo se fecha cada reporte (NEWTON) y dónde se guardan;
- el costo: cuánto tarda, qué rompe si falla, cómo se revisa;
- qué cambia en el protocolo, en CLAUDE.md y en CONVENTIONS si se adopta;
- un plan de construcción por pasos chicos, cada uno con su criterio de
  cierre verificable, para el texto que sigue.

Al final:
- La suite completa, en serie (python -m pytest tests), con cuántos tests
  se recolectan (994 el 9 nov). Este texto no toca código; P23 sigue
  abierta, así que se esperan los mismos 6 fallos de
  tests/test_seleccionar_contra_la_relajacion.py. Si aparece otro, nombralo
  (sin pasar la salida por tail): va al registro de intermitentes.
- El REPORTE en la BANDEJA: lo hecho por punto, con commits; el archivo
  docs/tasks/MECANISMO_texto30.md; qué scripts guardaste y dónde; lo que
  no pudiste relevar, y por qué; las divergencias tuyas.
- A1.PAUSA.
```
