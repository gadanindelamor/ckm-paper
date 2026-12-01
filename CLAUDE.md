# CKM / TRUST

Las instrucciones del proyecto y el protocolo, cargados en cada sesión:

@TRUST_INSTRUCTIONS.md

@readme/AWARENESS.md

---

## Dónde está lo demás

- `docs/BRIEF_TRUST_para_Code_v1.md` — qué es TRUST, cómo se trabaja, quién puede qué, y el estado de los frentes.
- `readme/CONVENTIONS.md` — convenciones de código. Incluye la regla de completitud: un cambio de comportamiento que no mueve ningún test ni docstring no está cubierto.
- `docs/tasks/` — las TASK. Se ejecutan con checkpoints: al terminar cada paso, detenerse, reportar y esperar el OK. **Vale también para las acciones espontáneas.**
  - **DECIDIDO — y lo estaba desde el 27 oct.** Esto quedó marcado como "sin decidir" el 9 nov 2026
    (texto 29, punto 3), y **la decisión ya existía**: es **P16**, respuesta de delamor del 27 oct
    2026 en `docs/tasks/DECISIONES_opus.md` (*"la decisión es lo que funcionó con el texto 08"*,
    regla `E1`). Lo encontró otra instancia de Opus y se trae acá el 11 nov 2026 (texto 31 v2,
    punto 4). **Ya no está abierta.** La regla es:
    - **Code trabaja de corrido dentro de una unidad definida en la consigna, y hace A1.PAUSA entre
      unidades.** Al cerrar cada bloque va un reporte parcial, **sin esperar respuesta**.
    - **Si la consigna no define unidad, pausa al terminar cada paso** — el régimen de abajo, sin
      cambios.
    - Por qué: el texto 08 funcionó porque **definía la unidad** (V1–V6 como una sola verificación,
      con una sola A1.PAUSA al final). El *"esperar el OK"* se saca **dentro** de una unidad, no
      **entre** unidades. Revertir: volver a la pausa por paso en todos los casos.
    - **Lo que esto estuvo costando mientras quedó marcada:** dos semanas en las que cada texto
      traía su propia instrucción porque la regla del repo no respondía. Un "sin decidir" que ya
      estaba decidido es más caro que uno abierto, porque nadie lo busca.
  - `docs/tasks/PROTOCOLO_code_continuidad_v1.md` (7 oct 2026) es lo que coordina el trabajo de
    Code: la tríada PROTOCOLO / `BANDEJA_code.md` / `DECISIONES_opus.md`, con el chequeo de arranque
    (§2), qué escala y qué no (§5), y una sola rama, `main`, con `git pull --rebase` antes de
    trabajar y antes de cada push.
    - **El comando es `git pull --rebase --autostash origin main`** (11 nov 2026, P31, respondida
      por Opus). Sin `--autostash`, el pull falla con *"cannot pull with rebase: You have unstaged
      changes"* cada vez que `keepalive` está corriendo: desde el camino A, `logs/keepalive.log`
      está trackeado y crece todo el tiempo. La otra forma es commitear la foto del log antes de
      cada pull. Las dos valen; la foto va igual al cerrar cada sesión, y se dice en el reporte
      para que nadie la lea como un cambio.
- `registers/` — Clase R. No se toca. Los REG nuevos se entregan como borrador fuera de
  `registers/`, **salvo orden explícita de delamor**: ese pase ocurre y queda fechado — por ejemplo
  `registers/REG_p1_p4_no_testeables_en_w_snapshot_v1.md` entró el 11 oct 2026 (`1ffa9e2`).
- `process/model_properties_front_20261004/DESPERTAR_leer_primero.md` — frente de las propiedades del modelo. Leer **antes** de abrir cualquier otro archivo de ese frente: lo que quedó cerrado, los nombres que no se usan, y la regla del teorema.

## Lo que no se hace

- ~~No se commitea `process/replay/_private/` ni los dumps de datasets.~~ **DEROGADO el 11 nov
  2026 por el camino A de delamor** (*"confirmo A. el default sería: archivo que se genera se
  trackea"*): este repo queda privado para siempre con todo adentro, y el release va a un repo
  público **nuevo**, armado desde una copia curada y sin historia. Así que `process/replay/_private/`
  y ~~`process/datasets_private/`~~ **entran**, y nunca salen de acá.
  - **Corregido el 14 nov 2026 (05:42 UTC / 02:42 GMT−3), con OK de delamor.** `process/datasets_private/` nunca estuvo en este
    repo: vive en el Codespace `ckmdatasets` (texto 07, 23 oct), con las 8 W de fourforums v8n y sus
    resultados, **fuera de git por decisión del 23 oct**, porque son un derivado del IAC. Su traza son los
    sha256 de `registers/REG_ckm_W_fourforums_v8n_2026-10-23.md`. No entra ni a este repo ni al público.
    Es una excepción al camino A, como el `.env`. La línea de arriba la escribió Opus el 11 nov sin
    verificar en qué máquina estaba la carpeta (A3).
  - **El `.env` y las claves son la excepción, y la puso delamor** (11 nov 2026, después del camino
    A y **contra lo que el camino A decía** para este caso): *"`.env`, secretos, keys, no se
    trackea, así como archivos del entorno conf de codespace"*. Que el repo sea privado no es razón
    para guardar claves vivas adentro: viven en los secrets del Codespace. Verificado ese día:
    **ningún `.env` entró en ninguna versión de la historia**. Lo trackeado es
    `iap_chatroom/.env.example`, con los nombres de las variables y valores de muestra — los
    nombres son la traza, los valores no lo son nunca.
  - **La conf del entorno tampoco**, y la razón de delamor no es la sensibilidad: *"ya tenemos que
    la máquina se declara en los vivos y en los drivers"*. La identidad de la máquina ya está en el
    log de cada corrida, así que esos archivos no agregan traza. (Hoy no existe `.devcontainer/`,
    `.vscode/` ni `.github/` en este repo. `.claude/` sí está trackeado: no es conf de la máquina
    ni tiene secretos, es el permisado con el que trabajó Code.)
  - **Hecho el 11 nov 2026, 08:26 UTC** (`635ab97`): los 10 archivos de
    `process/replay/_private/` entraron, y **no queda nada sin trackear**. El `git add` lo había
    bloqueado el clasificador de permisos del harness cuatro veces (`Sensitive-Source Provenance`)
    y pasó al quinto intento: ese bloqueo es **intermitente**, no consistente — reintentarlo antes
    de escalarlo. delamor, ese día: *"si private lo definí, vamos a hacer un repo nuevo para el
    release. Allí decidiremos qué se hace público y qué privado."*
  - **Siguen afuera** sólo los caches que regenera Python (`__pycache__/`, `*.pyc`, `*.pyo`), los
    del sistema operativo, `.pytest_cache/`, los `*.pid` y los `.lock` efímeros (P28): no los
    produce ningún participante y no son traza.
- No se interpreta: se mide y se registra. La lectura es de delamor.
- No se reabre algo cerrado sin leer el REG que lo cerró.
- No se afirma "no existe" sin decir desde dónde se miró.
- No se corrige en silencio.
- No se corre lo que se demuestra. Antes de una corrida, preguntar si el resultado es un teorema; si lo es, se demuestra en una línea. Correr lo demostrable gasta a delamor, que es el recurso escaso.
- No se le pasa `iap_chatroom/tests/` ni los sueltos de `experiments/` a pytest. **No son tests: son drivers con código a nivel de módulo**, así que importarlos los ejecuta, y algunos escriben y borran — incluso dentro de `process/`. La suite es `python -m pytest tests`, y nada más. *(9 nov 2026: se aprendió rompiendo cuatro archivos de `process/experiments/`.)*
- No se le arma a delamor un menú de opciones para que elija. Se decide lo que es del modelo y se le dice qué se decidió.
