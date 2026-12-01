# ESTADO — texto 26 (el vivo: serie2_caso0, intento 6, con el instrumento de los textos 24 y 25)

*Lo escribe Code (Opus 5) en el Codespace. Última escritura: 2026-11-06 05:30 UTC.*

Fuente: `docs/opus/TEXTO_PARA_CODE_26_REPO_CKM_caso0_intento6_vivo_instrumento_24_25_06nov2026.md`.
Orden de delamor en el chat, 6 nov: *"SI. .CONFIRMO, ejucutar el VIVO"*. Reportes en
`docs/tasks/BANDEJA_code.md`.

## Cerrado — los tres puntos

| punto | qué | commit |
|---|---|---|
| 1 — chequeo previo y preservación | suite 972 passed / 7 xfailed (979 recolectados); 8 commits de diferencia sobre `iap_chatroom/` y `services/`, todos de los textos 24 y 25; el caso y el driver sin cambios; muestreo 200/0/`uniform`/`plugin` en los tres casos y `regla_de_empate` en el panel; 7860 libre; la copia del intento 4 trackeada | `787198b`, `6bb0a08` |
| 2 — el vivo | `correr_caso0.sh` completo, exit 0, **1203,54 s**, 0 `429` y 0 errores fatales; log del driver con los dos nombres; el estado del intento 5 (10 `.bak_*`) y el del intento 6 (11 archivos) trackeados | `c64b7a7` |
| 3 — el registro | **`registers/REG_iap_serie2_caso0_intento6_v1.md`** + `experiments/registro_intento6.py` + su resultado y su cache | `27ab6c1` |
| reporte | BANDEJA, con lo no medido y tres divergencias mías | `1fe6e6b` |

**El REG nació en `registers/`, no como borrador**: delamor lo aprobó antes de escribirse (*"lo
apruebo ahora. pasa de borrador a registers"*, *"sin leerlo.. así de simple lo leo ya registrado"*).
Citado en su cabecera.

**A diferencia del intento 5, `experiments/_state_S2-C0/` ya no es lo único que tiene los datos:** la
copia está en `process/state_S2-C0_intento6_20261106T043301Z/`, trackeada, y es de ahí que lee el
instrumento del registro. El REG se reproduce sin ese directorio local.

## Espera

1. **Opus:** leer el REG y el reporte, y registrar lo que es del modelo.
2. **Nada de mi lado está bloqueado.** No dejé ninguna pregunta abierta nueva: **P22** (la orden del
   vivo) está respondida por delamor en el chat y ejecutada.

## Lo que quedó medido y nadie decidió

- **`calibrate_segment.json` no está en `ARCHIVOS_DE_ESTADO`** (`test_caso_serie2_caso0.py:452`). El
  `--reset` del próximo vivo **no lo va a preservar**, y el archivo va a quedar en el `state_dir`
  para la corrida siguiente — un segmento de calibraciones de otro intento. Declarado en el REG §6,
  fechado. **No lo toqué**: esa tupla es del caso.
- **Los contadores de la extracción no se persisten.** `_compute_calculos` y `_compute_reusos` viven
  en la instancia de `CorpusService` y mueren con el server, así que lo único del texto 26 que no se
  pudo medir es cuántas extracciones hizo cada rebuild. Es, además, lo único que la simulación del
  texto 24 **sí** podía ver, por correr en el mismo proceso. Si se quiere medir en un vivo, hay que
  persistirlos: es un cambio del instrumento.
- **La duración de cada evaluación de Monitor y de COCO, la de cada vuelta y la latencia por llamada
  no se registran** (buscado sobre los 11 archivos del estado). Lo que hay: el `duration_s` de cada
  calibración, el `ritmo_observado` de cada device, y los ticks.
- **Tres W distintas dieron la curva muestreada idéntica bit a bit**, porque las 200 muestras caen en
  el mismo vector de cuencas `[102, 97, 1]`. Está medido y explicado en el REG §3. Qué dice eso sobre
  la resolución del estimador a 200, no lo dice el REG.
- **El preflight corre dos veces** (el script y el caso): 8 llamadas, no 4. En el del caso, device_d
  tardó **30,963 s**, ~70 veces el segundo más lento, y es el device que después hizo 3 vueltas y se
  fue con `LEAVE`. Con lo registrado no se puede saber si una cosa tiene que ver con la otra.
- **`Σ Δ_r = 1348,0` con 0 aceptados y 120 expulsados**, invertido respecto del intento 5 (0,0 con
  745 aceptados y 0 expulsados). `D_ckm` cerró en **−0,3888**, `TOO_COLD`.

## Corregido antes de registrar

Una pasada de verificación del REG contra los archivos encontró tres números míos mal, y los tres
están corregidos en el texto que quedó registrado: los commits de diferencia (16 → **8**; los 16
incluían `experiments/`), el diffstat de `services/` (+1.247/−59 → **+1.180/−59**; el 1.247 incluye
`ckm_monitor.py`) y las latencias del preflight (había tomado las del stdout del script en vez de las
del log, y con eso se me había perdido el 30,963 de device_d).

**Los 16 commits también están mal en la entrada `ARRANQUE` del 6 nov**, que ya estaba pusheada. No
se reescribe: queda corregido en el reporte del texto 26.
