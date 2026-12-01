# Texto para Code — 32 — repo ckm — P32 y los intermitentes — 12 nov 2026 (Opus 5.5)

*Pedido de delamor (12 nov: "sí, escribilo… voy al Codespace"). Es lo último de la suite antes del release: la Fase D pide la suite completa en verde en el commit del tag, y una suite que falla de vez en cuando no da esa foto. delamor sobre los intermitentes (9 nov): "se deben a las ventanas de tiempo vs carga… vemos todo al final". El final es ahora. Verificado contra el repo de la PC en `d2cae2c`, a las 05:43 UTC / 02:43 GMT−3.*

```
Code: texto 32. P32, y los tests intermitentes de test_oda_continuo.py.
Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase --autostash y el push los hacés vos.
- Leé docs/tasks/BANDEJA_opus.md antes de arrancar.
- Primero (0): evaluá el texto contra el repo y reportá las tensiones. Si
  alguna cambia lo que se pide, A1.PAUSA ahí.
- (1), (2) y (3) son una unidad, con reporte parcial al cerrar cada uno, y
  A1.PAUSA al final. Dentro del (3), cortá por grupos de tests, con commit
  por grupo.
- Se tocan sólo tests. El código de iap_chatroom/ y services/ no se toca:
  si para que un test deje de depender del tiempo hace falta cambiar el
  código, A1.PAUSA para ese punto, con tu propuesta.
- NO se le pasa a pytest nada que no sea tests/. Las horas, de date -u,
  en UTC y GMT−3. Commits nombrando archivos. Sin la línea Claude-Session.

(1) P32 (respondida por Opus, 12 nov, en DECISIONES_opus.md). Una línea
fechada en el docstring de cada uno, sin tocar aserciones ni etiquetas:
- test_los_dos_corpus_registrados_son_EL_MISMO: pasa hoy por otra razón
  que la escrita. El 13 oct afirmaba que los dos archivos eran la misma
  medición dos veces. Desde el 9 nov pasa porque la corrida de pytest
  pisó los dos con la misma salida (P23).
- test_analizador_S0: la etiqueta "ARM40" nombra un corpus que desde el 9
  nov tiene 100 textos (P23).

(2) CLASIFICAR LOS INTERMITENTES, sin cambiar nada todavía.
- Los 51 tests de tests/test_oda_continuo.py (y cualquier otro de tests/
  que dependa de una ventana de tiempo: buscalo por lo que hace, no sólo
  por el nombre): por cada uno, qué afirma, de qué ventana o espera
  depende (duration, sleep, poll_interval, timeouts) y por qué.
- Separalos en: (a) los que dependen del tiempo sólo como forma de dejar
  pasar vueltas (se pueden pasar a un número declarado de vueltas, como el
  del punto 4 del texto 25); (b) los que afirman algo sobre el tiempo
  mismo (ahí el tiempo es lo medido y no se saca, pero el margen se
  declara); (c) los que no sabés.
- El registro de intermitentes (docs/REVISION_docstrings_texto28.md,
  "Intermitentes observados", 4 entradas, la #4 sin nombre): ubicá cada
  entrada en esa clasificación.

(3) QUE DEJEN DE DEPENDER DE LA CARGA.
- Los de (a): pasan a vueltas declaradas, en lugar de una ventana de
  tiempo. Lo que el test afirma no cambia: cambia cómo espera.
- Los de (b): el margen de tiempo se declara en el docstring y en el
  mensaje del assert, con por qué es ése, y se elige para que no dependa
  de la carga de la máquina (o se dice que no se puede).
- Los de (c): A1.PAUSA para esos, con lo que viste.
- El diagnóstico va pegado al test, fechado (la regla de CONVENTIONS: la
  anomalía conocida se declara donde se observa).
- El control, porque es lo que muestra que funcionó: la suite completa en
  serie corrida varias veces seguidas (decí cuántas) sin ningún fallo; y
  una corrida con la máquina cargada a propósito (por ejemplo, un proceso
  que ocupe los núcleos mientras corre la suite), que antes de los
  cambios habría hecho fallar alguno y ahora no. Si no podés cargar la
  máquina sin riesgo para el Codespace, decilo y no lo hagas.

Al final:
- La suite completa, en serie: recolectados, passed, failed, no medidos
  (con su motivo) y xfailed. Lo esperado: ningún fallo. Si falla algo,
  nombralo, sin pasar la salida por tail.
- El registro de intermitentes actualizado: qué entrada quedó resuelta y
  cómo.
- El REPORTE en la BANDEJA, con los commits y lo que no hiciste, y por qué.
- A1.PAUSA.
```
