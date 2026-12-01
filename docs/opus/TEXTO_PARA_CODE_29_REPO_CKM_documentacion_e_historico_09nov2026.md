# Texto para Code — 29 — repo ckm — la documentación y el histórico — 9 nov 2026 (Opus 5.5)

*Fase C del plan de cierre (`docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md`). Pedido de delamor (9 nov: "escribes el texto 29 para code así terminamos el 28 y arrancamos el 29"). Verificado por Opus contra el repo de la PC en `f9aa2e2`, a las 20:24 UTC / 17:24 GMT−3 del 9 nov. Sin vivo.*

*Corrige el plan en tres puntos:*
- *el CHANGELOG sale de `git log` desde el 8 oct, no de "los textos 13 a 28" (hay textos 03–28 y textos sin número antes);*
- *la DEFS v21 no va en este texto: la escribe Opus;*
- *`decisiones_en_el_acto.md` también se parte, y eso lo hace Opus, no Code.*

```
Code: texto 29. La documentación al día con la v41 y el histórico ordenado.
Por favor.

Antes, por favor: terminá el texto 28 (los 6 archivos chicos de (B), (C) y
(D)) y su REPORTE final en la BANDEJA, con A1.PAUSA. El 29 arranca cuando
el 28 está cerrado. Si delamor te pega los dos juntos, es esa misma orden:
primero el 28 hasta el final, después el 29.

Cómo, por favor:
- En el Codespace, el git pull --rebase y el push los hacés vos.
- Primero (0): evaluá el texto contra el repo y reportá en la BANDEJA las
  tensiones. Si alguna cambia lo que se pide, A1.PAUSA ahí. Si no, seguí.
- (1) a (5) son una unidad, de corrido, con reporte parcial al cerrar cada
  punto y A1.PAUSA al final. El (6), el movimiento del histórico, va
  último, porque mueve archivos que otros textos nombran.
- Las horas, interpoladas de date -u, en UTC y GMT−3.
- Commits nombrando los archivos uno por uno; los mensajes largos por
  archivo. Sin la línea Claude-Session. Para mover, git mv (no se borra
  nada).
- No se toca el código, ni process/, ni registers/, ni el paper. No se
  corre ningún vivo.
- Las dos lecciones del texto 28 valen para todo lo que escribas: nada atado
  a un instante sin su instante (la constante y no el número, la función y
  no la línea), y un grep que no encuentra no dice que no esté.

Qué es un .md "vivo" en este texto: README.md, CLAUDE.md,
TRUST_INSTRUCTIONS.md, CHANGELOG.md (sólo lo nuevo), readme/*.md,
docs/BRIEF_TRUST_para_Code_v1.md, la DEFS más nueva, el PLAN de cierre y
el ESTADO más nuevo de docs/opus/. Lo demás es traza (registers/,
process/, docs/paper/, los REG, las REVISION, los textos para Code
anteriores, la BANDEJA histórica): no se reescribe, aunque nombre rutas
que ya no existen.

(1) README.md, al día con la v41. Es del 26 oct. Que diga:
- qué es CKM, en una línea, sin interpretación;
- cómo se corre la suite: python -m pytest tests, en serie;
- dónde están los drivers de §6.9 de la v41 (los ocho de experiments/),
  los REG (registers/) y las condiciones congeladas
  (process/condiciones_paper_freeze_20261015/);
- qué no se redistribuye (el IAC 2.0) y cómo se obtiene: hoy ya está en la
  línea "Data.", y queda;
- el trabajo abierto, declarado: lo que resta del texto 19 (cases/, el
  state_dir propio, la regla amarrete, la lista única de archivos) y lo
  que quedó afuera en el plan de cierre (la comparación con basin
  stability/entropy, el preflight doble, la verificación del código contra
  la matemática en general);
- la sección "Under verification (26 Oct 2026)": se actualiza a lo que hoy
  está bajo verificación, con fecha, o sale si no queda nada.
El README describe el repo como va a quedar en el tag, no como estaba.

(2) CHANGELOG.md. Su última entrada es del 8 oct. Se agrega una sección del
8 oct a hoy, armada desde git log --since=2026-10-08 (el primer commit del
rango es 0372bf7), agrupada por texto para Code (numerados y sin número;
los textos están en docs/opus/ y docs/opus/textos_para_code/), una línea
por texto: qué cambió en el código o en el instrumento, con el commit
principal. Los commits que son sólo docs de Opus o de la BANDEJA no van,
salvo los que cambian una regla (CONVENTIONS, la regla de empate). Lo
anterior al 8 oct no se toca.

(3) Que no contradigan al código de hoy: CLAUDE.md, TRUST_INSTRUCTIONS.md,
docs/BRIEF_TRUST_para_Code_v1.md (del 12 oct) y readme/CONVENTIONS.md.
- Por cada afirmación que ya no vale: se corrige con su fecha, o se marca
  con fecha si corregirla es decidir algo del modelo (eso es A1.PAUSA para
  esa afirmación, y seguís).
- En CONVENTIONS, una sección nueva con las dos lecciones del texto 28,
  fechada y con la fuente (el reporte del 7 nov). Son reglas del repo,
  no del texto.
- La regla de checkpoints de CLAUDE.md ("al terminar cada paso, detenerse,
  reportar y esperar el OK") convive desde el 27 oct con "Code trabaja de
  corrido dentro de una unidad definida por la consigna, con A1.PAUSA entre
  unidades". Si la ves contradictoria, A1.PAUSA para ese punto: es de
  delamor.

(4) readme/THEORY.md, EXPERIMENTS.md y API_SPEC.md son de mayo a agosto
(último commit, 1 ago). No se reescriben: son traza de la teoría de
entonces. A cada uno, arriba de todo, una nota fechada: de cuándo es, que
lo vigente está en el README, en la v41 y en la DEFS más nueva, y dos o
tres ejemplos medibles de lo que cambió desde entonces (por ejemplo,
THEORY dice "COCO: Not yet implemented" y "Four Verified Predictions").
Verificalos antes de escribirlos.

(5) La comprobación de rutas: en cada .md vivo, toda ruta del repo que se
nombre tiene que existir (contra git ls-files). Las que no existan, se
corrigen o se declaran. Reportá cuántas rutas había, cuántas estaban rotas
y cuáles.

(6) El histórico, último y con git mv:
- docs/opus/: las versiones del paper anteriores a la v41 (borrador y
  print) y los ESTADO_al_cortar_* anteriores al más nuevo van a
  docs/opus/_historico/. Lo que no es paper ni ESTADO se queda donde está.
- docs/tasks/BANDEJA_code.md pasa entera a
  docs/tasks/BANDEJA_code_historico_hasta_<AAAAMMDD>.md, y la BANDEJA
  arranca de nuevo con un encabezado que dice dónde está la anterior y
  desde cuándo.
- decisiones_en_el_acto.md NO lo movés: lo parte Opus en la PC, después de
  tu push.
- docs/paper/ queda como está: ya es carpeta histórica.
- Después de mover, repetí la comprobación del (5) sobre los .md vivos: el
  movimiento no puede dejar rutas rotas en ellos.
- Avisá en la BANDEJA nueva, como primera entrada, el commit del
  movimiento. Hasta que delamor pullee ese commit, Opus no escribe en la
  BANDEJA.

tests/run_tests.sh y tools/ (sync_main.ps1, keepalive.sh) siguen fuera del
repo y fuera del release. Verificá que sigan sin trackear y decí si alguno
está en un .gitignore o en .git/info/exclude.

Al final:
- La suite completa, en serie, en verde, con cuántos tests se recolectan
  (contra los 994 del 7 nov). Este texto no toca código, así que no
  debería moverse; si se mueve, decí por qué.
- El REPORTE en la BANDEJA: lo hecho por punto, con commits; las
  afirmaciones corregidas en (3) y las que quedaron en A1.PAUSA; las rutas
  del (5) antes y después del (6); las divergencias tuyas; lo que no
  hiciste, y por qué.
- A1.PAUSA.

Fuera de este texto, y anotado: el registro de intermitentes del texto 28
(47 de los 51 tests de test_oda_continuo.py con ventanas de 120 ms o
menos). Se trata antes de la corrida de la suite para el release (Fase D),
no acá.
```
