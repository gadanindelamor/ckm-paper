# Texto para Code — 34 — repo ckm — relevar, los listados y el mecanismo (lo que quedó del texto 30 v2) — 13 nov 2026 (Opus 5.5)

*De dónde viene:*
- *El texto 30 v2 (10 nov) tenía cuatro puntos. El 11 nov delamor reordenó: primero trackear y el oneshot (texto 30 v3.1, cerrado), y lo demás en espera: *"no empecemos con el inventario aún… esa tarea de generación de textos, para docstrings, .md, etc., vamos a estudiarla un poco más"*.*
- *13 nov, delamor: *"ahora que tenemos el modelo workflow TRUST, podemos finalizar la espera"*. Y sobre la pasada de W en el paper: *"esperar a ver qué sucede con esta automatización del workflow… esta como pseudo config, de donde se pueden extraer todas las definiciones y generar textos… no para que esté completo… hay que terminar el paper"*.*
- *Este texto es lo que quedó del 30 v2: el (1), el (2) y el (4). El (3), trackear, ya está hecho (camino A).*
- *Verificado por Opus contra el repo de la PC en `9ad4317`, a las 01:25 UTC / 22:25 GMT−3.*

```
Code: texto 34. Lo que quedó del texto 30 v2: relevar los assets, los
primeros borradores de los listados, y el diseño del mecanismo. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase --autostash y el push los hacés vos.
- Leé docs/tasks/BANDEJA_opus.md antes de arrancar.
- Leé docs/opus/WORKFLOW_TRUST_v1.md: es el mapa de la forma de trabajo
  (13 nov), y su §9 es la lista de lo que falta. Leé también
  docs/opus/ASSETS_opus_v1.md: es el (1) del lado de Opus.
- Primero (0): evaluá el texto contra el repo y reportá las tensiones. Si
  alguna cambia lo que se pide, A1.PAUSA ahí.
- (1), (2) y (3) son una unidad, con reporte parcial al cerrar cada uno,
  y A1.PAUSA al final del (3). Se diseña y se arman borradores: construir
  el mecanismo va en un texto siguiente, después de mirar el diseño y su
  costo.
- No se toca el código del instrumento, ni registers/, ni el paper, ni
  las DEFS. No se corre ningún vivo. A pytest no se le pasa nada que no
  sea tests/.
- Lo que hagas va a archivos nuevos. Nada se borra.
- Las horas, de date -u, en UTC y GMT−3. Commits nombrando los
  archivos; sin la línea Claude-Session.

UNA CONDICIÓN NUEVA, de delamor (12 nov, sobre el WORKFLOW): "No digo
volver a repetir otra fuente de información, sino tener algo donde poder
recurrir". Vale para los listados: cada fila nombra su fuente y dice lo
mínimo para encontrarla. No copia el contenido de la fuente. Si un
listado empieza a repetir las DEFS o un REG, es señal de que esa fila
tiene que salir de la fuente (generada), no escribirse a mano.

(1) RELEVAR los assets que usás para trabajar. Es el (1) del texto 30
v2, entero; leelo ahí. Por cada uno: qué es, dónde vive (en el repo,
sólo en el Codespace o sólo en la sesión), qué hace, desde cuándo, si se
reusó y si es generalizable. Scripts, skills, plugins, .claude/, las
líneas de bash y git, y los mecanismos que ya existen en el repo
(preservar_estado(), iap_chatroom/run_dir.py, el guardia de
tests/conftest.py, testpaths, correr_caso0.sh, keepalive.sh). Los
scripts que sirvan y no estén guardados se guardan (por ejemplo en
tools/verify/), con docstring. Guardarlos es aditivo.
- Del lado de Opus ya está: docs/opus/ASSETS_opus_v1.md. Si ves ahí algo
  que el mecanismo debería absorber (las líneas de commit y de locks, la
  edición con assert), decilo.

(2) LOS LISTADOS, como primeros borradores declarados. Es el (2) del
texto 30 v2: leelo ahí. Lo que cambió desde el 10 nov:
- Frentes: las fuentes son las mismas, más el §9 del WORKFLOW (doce
  puntos), el ESTADO_al_cortar más nuevo y los ítems del review de la
  v41.1 que quedaron para delamor. Abandonar un frente es de delamor (E6):
  proponés, no abandonás.
- Glosario de códigos: igual que en el 30 v2.
- Glosario de términos y objetos: la base es ahora la DEFS v21
  (docs/defs/DEFS_CKM_estado_actual_v21.md), §OP y §N con sus bloques
  v21. El glosario no repite la DEFS: por objeto, una frase, dónde se
  define (DEFS y sección; código y función), su estado y desde cuándo.
  Incluí las variantes de un mismo nombre: hay "W" sueltas que nombran
  objetos distintos (W, W_eff, W_λ, W_Monitor, W_COCO, W_calibrate, la W
  de cada rebuild por su w_sha), y lo mismo con Δ_r (Δ_r_pares,
  Δ_r_compresiones, Δ_r_torsion). delamor: "está al borde de BABEL, es
  como decir W". Lo que se busca: que el glosario sirva después para
  sustituir cada W suelta del paper por la que corresponda, sin otro
  review.
- Glosario de scripts de Python: igual que en el 30 v2. Va con P29 (los
  drivers vigentes de experiments/; DECISIONES_opus.md, 11 nov): marcá
  cuáles cita el paper (§6.9) y cuáles escriben con ruta fija.

(3) CONTRASTAR Y EL MECANISMO FINAL. Es el (4) del texto 30 v2, entero:
leelo ahí. Lo que cambió:
- La "generación de textos" que delamor dejó para estudiar es este punto:
  la fuente única, como una pseudo config, de la que se extraen las
  definiciones y se generan las partes fácticas de los textos (listas,
  conteos, rutas, el CHANGELOG, los listados del (2), y quizás las tablas
  de lugares del WORKFLOW). Diseñala con eso en vista, y decí qué partes
  del WORKFLOW, las DEFS, el README y los docstrings podrían salir de
  ella y cuáles no (lo que dice qué hace algo y por qué queda a mano).
- Agregá a la lista de comparaciones las que aparecieron desde el 10 nov:
  · el paper contra el código en lo que el paper cita como verificable
    (en la v41.5, §3.5 citaba _rejected_pairs, que dejó de ser lo que
    entra a Δ_r el 8 oct);
  · una ruta citada en un .md contra git ls-files (el criterio de cierre
    de la Fase C).
- Contemplá la Fase D: el mecanismo también tendría que poder correr
  sobre el repo público nuevo, antes del tag (el mapa afirmación →
  comando, y la prueba en frío desde un clon limpio). Diseñalo, no lo
  construyas.

Al final:
- La suite completa, en serie (python -m pytest tests): cuántos se
  recolectan, y los "no medido" con su motivo.
- El REPORTE en la BANDEJA: lo hecho por punto, con commits; dónde quedó
  cada archivo; qué scripts guardaste; lo que no pudiste relevar, y por
  qué; tus divergencias.
- A1.PAUSA.

Si no alcanza la sesión, cortá al cerrar un punto, con el reporte
parcial hecho y el lugar exacto donde quedaste.
```
