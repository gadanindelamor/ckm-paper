# Texto para Code — 22 (v2) — repo ckm — el REG del intento 5: lo que corrió y lo que usó un COCO; y el relevo de P13, P14, P17 y P18 — 2 nov 2026 (Opus 5.5)

*Reemplaza entero al texto 22 del 30 oct (`TEXTO_PARA_CODE_22_REPO_CKM_REG_intento5_la_segunda_calibracion_y_relevo_P13_P18_30oct2026.md`), que queda como traza y no se corre. **Por qué cambia (A3, Opus):** el texto 22 pedía "corregir" el REG del intento 5. El REG no está equivocado: registró lo que veía su fuente, las calibraciones que algún COCO usó. Por la regla de NEWTON (*"Later corrections to the instrument do not retroactively invalidate a test of the instrument; they date it"*), lo que se supo después se agrega con fecha y no se tacha. Opus ya lo agregó (§9 del REG), y el REG pasó a `registers/` con el OK de delamor (2 nov). El punto 2 queda igual que en el texto 22.*

```
Code: dos puntos, sin tocar services/ ni iap_chatroom/. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase y el push los hacés vos.
- Este texto es UNA unidad: los dos puntos de corrido, sin esperar a
  delamor ni a Opus. Si uno encuentra una tensión, anotala en la BANDEJA y
  seguí con el otro. A1.PAUSA sólo al final.
- Regla de .py: al acceder, el docstring Y el código completo antes de
  concluir. Después de modificar, el docstring propio coherente con lo que
  el código hace, y grep de los nombres tocados en el resto del repo.
- Los docstrings de otros archivos NO se emprolijan (delamor, 2 nov:
  "solucionar los docstrings para que cumplan PEP sólo taparía más la
  sutileza"). Si uno no dice lo que su código hace, anotalo en la
  BANDEJA, sin tocarlo.
- Defaults como siempre: n_runs = 200, seed = 0, uniforme, leídos de la
  Config. Sin interpretación.
- Commits nombrando archivos, uno por punto, SIN la línea
  "Claude-Session:" (delamor, 30 oct). La coautoría queda.

1. El intento 5: lo que corrió y lo que usó un COCO.
   El REG ya está en registers/REG_iap_serie2_caso0_intento5_v1.md. Su §9
   (Opus, 2 nov) dice que el panel final del log
   (experiments/serie2_caso0_intento5_log.json,
   canal.monitor_state.punto_calibrate) trae una segunda calibración, la
   de 6c16bb08: "calibrado", 0,252986 / 0,700804, margen +0,505971,
   applied_to "el COCO del proximo ciclo", que no nació.
   a) Verificá eso en el log. Decí si el registro de la Config queda
      persistido en algún archivo del state_dir (cuál), y si la segunda
      calibración está ahí. Si sólo está en el panel final del log, decilo
      así.
   b) En experiments/registro_intento5.py, AGREGÁ una segunda lectura: las
      calibraciones que corrieron (del registro de la Config, o del panel
      final si es el único lugar), al lado de las que usó un COCO, que ya
      lee. No saques ni cambies la lectura que ya está. La salida nueva va
      a un archivo nuevo (experiments/registro_intento5_resultado_v2.json):
      el resultado del 29 oct lo cita el REG y no se pisa.
   c) El REG NO se reescribe. Si a) o b) agregan algo que la §9 no dice,
      va como §10, con fecha y fuente. Si contradicen la §9, decilo en la
      BANDEJA y en la §10, sin tachar la §9.

2. El relevo de P13, P14, P17 y P18 a docs/tasks/DECISIONES_opus.md. En
   tu arranque del 29 oct figuran "sin decisión", porque no tienen entrada
   ahí. Están decididas en docs/opus/decisiones_en_el_acto.md; por favor,
   una entrada por pregunta, con la cita y la línea:
   - P13: resuelta el 27 oct (l.387; BANDEJA, 03:30 UTC, 092368f);
   - P14: punto 3 (l.401, texto 16) y puntos 1 y 2 (l.448: "ídem 4. sigue
     esa lógica"); la implementación de 1 y 2 es del texto 19;
   - P17: opción B (l.446): --check no hace --reset y usa su propio
     directorio, experiments/_check_<UTC>/; se implementa con el texto 19;
   - P18: el caso vivo se ancla a la copia preservada en process/ (l.424);
     se implementa con el texto 17.
   Si al leerlas encontrás que alguna no dice lo que acá resumo, anotalo y
   relevá lo que dice la fuente.

NO: tocar services/ ni iap_chatroom/; implementar P17, P18 o los textos 17
y 19; P19 (decidida por delamor el 30 oct, A y B: la forma de A espera su
propio texto); el vivo; reescribir el REG del intento 5.

Al cerrar: la suite completa, en serie. Reporte en
docs/tasks/BANDEJA_code.md, sin veredicto global. Pull --rebase y push.
A1.PAUSA.
```
