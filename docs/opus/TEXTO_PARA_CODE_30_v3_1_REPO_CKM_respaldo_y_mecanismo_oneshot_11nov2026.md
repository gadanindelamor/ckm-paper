# Texto para Code — 30 v3.1 — repo ckm — el respaldo y el mecanismo oneshot — 11 nov 2026 (Opus 5.5)

*Reemplaza entero al texto 30 v1, al v2 y al v3. Si delamor te pegó alguno, vale éste. Es el v3 con el cambio del camino A integrado en el punto (1) (delamor, 11 nov: "confirmo A. el default sería: archivo que se genera se trackea"; nota en `docs/tasks/BANDEJA_opus.md`, 11 nov). Integrado por Opus a las 03:18 UTC / 00:18 GMT−3. El relevamiento de assets, los listados y el diseño del mecanismo de generación de textos (v1 y v2) NO van ahora: delamor quiere estudiarlos más, y primero hay que cerrar el paper.*

*Pedido de delamor (11 nov): "primero trackear todos los archivos del repo. Luego commit y push. En el repo local pull, y ya tenemos backup. Luego verificar el mecanismo ONESHOT para que antes verifique que no exista la carpeta destino, el state dir, que se va a crear y no pisar, y después, cuando termina, hace copia de lo generado a process. Lo mismo para logs, archivos generados, etc. Test suite debe usar el mecanismo … y no empecemos con el inventario aún". El orden sale de la conversación del 10 nov: primero la persistencia, después lo demás.*

*Verificado por Opus contra el repo de la PC en `3a0bb1e`, a las 03:03 UTC / 00:03 GMT−3.*

```
Code: texto 30 v3.1 (reemplaza al v1, al v2 y al v3). Primero el respaldo de todo,
después el mecanismo oneshot que impide pisar. Sin inventario. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase y el push los hacés vos.
- Leé docs/tasks/BANDEJA_opus.md: Opus te escribe ahí; vos, en
  docs/tasks/BANDEJA_code.md.
- Primero (0): evaluá el texto contra el repo y reportá las tensiones. Si
  alguna cambia lo que se pide, A1.PAUSA ahí.
- (1) va solo, con su A1.PAUSA al final: después de tu push, delamor hace
  pull en su PC, y eso es el respaldo. (2) arranca cuando delamor confirma
  el pull.
- No se corre ningún vivo. NO se le pasa a pytest nada que no sea tests/
  (P23).
- Las horas, interpoladas de date -u, en UTC y GMT−3. Commits nombrando
  los archivos o los directorios; los mensajes largos, por archivo. Sin la
  línea Claude-Session.
- Nada se borra. Ningún archivo se mueve en este texto, salvo lo que el
  (2) copie a process/.

(1) TRACKEAR TODO, y el respaldo.
- Todo lo que en el Codespace está sin trackear y no está ignorado se
  trackea: los state_dir (experiments/_state_*), las salidas de los
  drivers, los estados de process/ (incluidos los cuatro armstrong de
  process/experiments/ tal como están hoy, con 100 textos: van declarados
  en el commit como "pisados el 9 nov por pytest, P23"), los JSON y JSONL,
  las figuras, tests/run_tests.sh.
- Antes de agregar, listá en la BANDEJA:
  · cuántos archivos y cuánto pesan, por directorio;
  · los que pesan más de 50 MB (GitHub avisa desde 50 MB y rechaza desde
    100 MB): ésos NO se agregan. A1.PAUSA para cada uno, con su tamaño y
    qué es;
  · los ignorados, con la regla del .gitignore que los ignora.
- El default, decidido por delamor (camino A, 11 nov): este repo queda
  privado para siempre, con todo commiteado; el release del paper va a un
  repo público nuevo, armado desde una copia curada y sin historia. Por
  eso TODO archivo que generan los participantes se trackea, también lo
  privado:
  · entran process/datasets_private/, process/replay/_private/,
    .claude/, los *.log y los tmp_*. Ajustá el .gitignore para que deje
    de ignorarlos, con un comentario fechado que diga por qué;
  · .env entra también. Si GitHub lo rechaza en el push por protección de
    secretos, no lo fuerces: A1.PAUSA, y decí qué te contestó. En el
    reporte, qué claves están ahí, por nombre de variable y sin el valor:
    lo ideal es que vivan sólo en los secrets del Codespace;
  · siguen afuera sólo los caches que regenera Python (__pycache__/,
    *.pyc, *.pyo) y los del sistema operativo (.DS_Store, Thumbs.db): no
    los produce ningún participante y no son traza.
- Commits por directorio, nombrándolos. Después, push.
- tools/keepalive.sh ya está trackeado y queda: que no vaya al repo
  público nuevo se decide en la Fase D.
- REPORTE en la BANDEJA con los commits, los tamaños y lo que quedó afuera
  y por qué. A1.PAUSA: delamor hace pull en su PC y confirma. Ese pull es
  el respaldo.

(2) EL MECANISMO ONESHOT: no pisar nunca, y copiar a process/ al
terminar. Arranca cuando delamor confirmó el pull del (1).

Lo que tiene que cumplir toda corrida que escribe (un vivo, un driver, un
test que escribe a disco):
  a) ANTES: la carpeta de destino (el state_dir de la corrida) NO existe.
     Se crea nueva. Si existe, la corrida no arranca: dice cuál es y para.
     No se pisa, no se limpia, no se reusa.
  b) DURANTE: escribe sólo ahí adentro.
  c) DESPUÉS: copia lo generado (estado, logs, salidas) a process/, con
     fecha y nombre de corrida. Copia, no mueve: el state_dir queda como
     estaba.
  d) Logs y archivos generados fuera del state_dir siguen la misma regla.

Por favor:
- Verificá contra el código qué cumple hoy y qué no, con la lista de
  quién escribe a disco: preservar_estado()
  (iap_chatroom/tests/test_caso_serie2_caso0.py), run_store
  (iap_chatroom/run_store.py, set_state_dir), correr_caso0.sh, los drivers
  de experiments/ que escriben, y la suite (tests/, con tests/conftest.py).
  Ojo: preservar_estado() hoy MUEVE el estado viejo a process/ antes de
  correr (y la corrida reusa el mismo directorio); lo que se pide es la
  otra punta (carpeta nueva siempre, y copia al terminar). Decí la
  diferencia y si conviene conservar las dos.
- Implementalo en UN solo lugar (un helper común, nombre en inglés, con
  docstring y sus defaults declarados), y hacé que lo usen el caso vivo, los
  drivers vigentes de experiments/ que escriben, y la suite.
- La suite: ningún test escribe fuera de un directorio propio de la
  corrida. Si un test escribe en el repo (fuera de tmp_path o de un
  state_dir nuevo), pasa a usar el mecanismo. Si hay tests que leen
  archivos sin trackear, después del (1) ya están trackeados: decí cuáles
  son.
- Los drivers viejos de iap_chatroom/tests/ (los armstrong, que escriben
  con ruta fija al importarse) son traza: NO se modifican. Listalos, y si
  creés que necesitan una guarda para no volver a pisar nada, A1.PAUSA
  para ese punto, con tu propuesta.
- Tests del mecanismo, con control positivo: una corrida con la carpeta de
  destino ya existente tiene que negarse a arrancar; una corrida que
  termina tiene que dejar su copia en process/ con el contenido idéntico
  (sha256). Y una mutación: si se saca la guarda del (a), el test tiene
  que fallar.
- Después de tocar código: docstrings y grep de los nombres tocados en el
  resto del repo, como siempre.

Al final:
- La suite completa, en serie (python -m pytest tests), con cuántos tests
  se recolectan (994 el 9 nov). P23: después del (1) los cuatro armstrong
  están trackeados con 100 textos, así que los 6 tests de
  tests/test_seleccionar_contra_la_relajacion.py van a seguir fallando
  hasta que delamor decida P23. Si aparece otro fallo, nombralo, sin pasar
  la salida por tail.
- El REPORTE en la BANDEJA: lo hecho por punto, con commits; qué cumple y
  qué no; dónde quedó el helper; lo que no hiciste, y por qué.
- A1.PAUSA.

NO van en este texto: el inventario de assets, los listados (frentes,
códigos, objetos, scripts), los hooks para persistir las acciones y el
mecanismo de generación de textos. Delamor quiere estudiarlos más.
```
