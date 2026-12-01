# Texto para Code — 26 — repo ckm — el vivo: serie2_caso0, intento 6, con el instrumento de los textos 24 y 25 — 6 nov 2026 (Opus 5.5)

*Si delamor te pega este texto, eso es su orden explícita para el vivo (delamor, 6 nov: "todo listo p el vivo. allá vamos"). Reemplaza al texto de IAP que estaba previsto: lo que de él hace falta antes del vivo (preservar los estados) va acá; lo demás del texto 19 (cases/, el state_dir propio, la regla amarrete, los 11 archivos) no frena el vivo y queda para después.*

```
Code: orden de delamor. El vivo de serie2_caso0, intento 6. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase y el push los hacés vos.
- Este texto es UNA unidad: (1) chequeo previo y preservación, (2) el vivo,
  (3) el registro, de corrido, sin esperar a delamor ni a Opus. Sólo hay
  A1.PAUSA antes del vivo si algo del chequeo falla, y al final.
- En este texto no se espera modificar código. Si hace falta, A1.PAUSA.
- Leé primero docs/opus/decisiones_en_el_acto.md, 5 y 6 nov.

Para qué corre, declarado (va al REG): probar en vivo, con devices reales,
lo que los textos 24 y 25 cambiaron en el instrumento y que sólo se probó
en la suite y en la simulación acotada: Simpson al lado del plug-in, el
segmento de calibrate persistido y leído por Monitor como contexto, el
rebuild que no repite la extracción, el presente vertical medido y la
regla de empate con ε. Es una prueba del instrumento, no un hallazgo sobre
el campo. Sin predecir el resultado: separe o no separe, se registra. No
se ajusta ningún número para que algo pase.

(1) Chequeo previo y preservación. Si algo falla: A1.PAUSA, reportalo y no
corras el vivo.
- La suite completa en serie, en verde, en HEAD. Anotá cuántos tests se
  recolectan.
- Las diferencias con el intento 5: git log y git diff entre el
  repo_commit del intento 5 (en su log, experiments/
  serie2_caso0_intento5_log.json) y HEAD, sobre iap_chatroom/, services/ y
  el driver del caso. Listalas. Las que se esperan son las de los textos 24
  y 25. DURATION 1200, la consigna, las ventanas, los cuatro modelos y sus
  techos tienen que ser los del intento 5. Si cambió algo del caso que no
  sea del instrumento, A1.PAUSA.
- El muestreo, leído del estado: sampling_for(c) para "monitor", "coco" y
  "calibrate" da n_runs = 200, seed = 0, declared_by = None y propios = [];
  sampling_mode "uniform"; estimador_n_eff "plugin"; regla_de_empate con ε
  en el panel. Si algo no da, A1.PAUSA. n_runs = 200 es el default por
  cómputo (delamor, 4 nov), y Simpson va al lado.
- Preservar antes de cualquier --reset (decidido por Opus el 6 nov, con el
  precedente de los 69 .bak_* de process/ trackeados):
  a. la copia del intento 4 a la que ancla P18
     (process/corpus_state.json.bak_1793150043_serie2_caso0): git add.
     Hoy existe sólo en tu Codespace;
  b. experiments/_state_S2-C0/ (el intento 5): listalo; el --reset del
     script lo mueve a process/ con timestamp. Después del --reset, git add
     de lo que quedó en process/ de ese movimiento, y decí qué archivos son.
  Que la suite siga en verde con el caso "vivo" de P18 corriendo sobre la
  copia trackeada.
- Que no haya server en el 7860. No corras --check: hace --reset (P17) y
  gasta 4 llamadas.

(2) El vivo:
- ./iap_chatroom/correr_caso0.sh, sin --check: el script ya hace el
  --reset, el arranque del server, el corpus en 0 y el --preflight.
- Dura unos 20 minutos más el cierre. En background, con la salida a un
  archivo; esperá el final sin intervenir.
- Si el preflight falla con 429 en un device: si el retryDelay es de 3600 s
  o menos, esperá ese tiempo una sola vez y volvé a correr una sola vez. Si
  vuelve a fallar, o el error es otro: A1.PAUSA. No cambies modelos.
- Al terminar, y antes de cualquier otra cosa: el log del driver a
  experiments/serie2_caso0_intento6_log.json (el original con timestamp
  queda), y una copia de experiments/_state_S2-C0/ a
  process/state_S2-C0_intento6_<UTC>/, trackeada, con el mismo criterio que
  (1): lo que el REG mide tiene que poder reproducirse.

(3) El registro:
- REG borrador en docs/REG_borrador_serie2_caso0_intento6.md, con la
  estructura del REG del intento 5 y una tabla intento 4 / intento 5 /
  intento 6. Pasa a registers/ sólo con el OK de delamor.
- Lo mismo que pidió el texto 21 para el intento 5 (calibraciones, N_eff0
  y margen exactos de cada W calibrada con N ≤ 21, el Threshold de COCO,
  la torsión, los defaults, por device), más lo nuevo, sin interpretar:
  - por evaluación de Monitor y de COCO: N_eff plug-in y Simpson, del
    mismo muestreo, y la causa cuando Simpson está ausente;
  - el segmento de calibrate: cuántas entradas, por w_sha, y si Monitor lo
    leyó como contexto (usado_para_regular tiene que ser False);
  - el rebuild: cuántas extracciones hizo cada uno;
  - el presente vertical por evaluación: N_eff_vertical, D_vertical, y
    usado_para_regular (False);
  - ε por W calibrada (epsilon_empate_de), y que el paso del código
    coincida con el exacto en esas W (la enumeración del texto 25);
  - los tiempos, de la máquina declarada (nproc, modelo de CPU): duración
    de cada evaluación de Monitor y de COCO, y de cada calibración, contra
    el tick (1 s) y el poll_interval (2 s). Es lo que la simulación del
    texto 24 no pudo medir: con devices, red y server;
  - la plomería, como plomería: errores de devices, timeouts, 429, con
    línea de código y de log. Sin arreglar nada.
- Commiteá el log del driver (los dos nombres) y las copias de (1) y (2).

NO: cambiar el margen, la grilla, el patrón, el estimador, el n_runs ni
ningún default; declarar un valor de muestreo propio; correr --check
después del vivo; lo del texto 19 que no está acá.

Reporte en docs/tasks/BANDEJA_code.md (sin veredicto global), commits
nombrando archivos, pull --rebase y push. A1.PAUSA.
```
