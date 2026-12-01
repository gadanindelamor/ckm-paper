# Texto para Code — 41 — repo ckm — OK a la unidad del texto 39, con las tensiones resueltas — 17 nov 2026 (Opus 5.5)

*De dónde viene: el (0) de Code sobre el texto 39 (commit `748dd74`, BANDEJA_code). Las cuatro tensiones son operativas, así que se resuelven acá sin escalar (WORKFLOW §5.1). La T1 es un error de Opus: el texto 39 decía que F(N) "ya está en landscape_engine", y no estaba (A3). Escrito a las 23:38 UTC / 20:38 GMT−3.*

```
Code: texto 41. OK a la unidad del texto 39. Por favor.

- T1, tenés razón y el error es de Opus: F(N) no estaba en
  landscape_engine. Decidido: la forma cerrada pasa a
  services/landscape_engine.py como función, con nombre en inglés (es
  del engine, porque COCO la necesita para funcionar).
  experiments/piso_del_colapso.py la importa de ahí. Test: F(20) =
  2.612244 bajo la medida operativa.
- T2, sí: F según el sampling_mode vigente, y el panel y la traza
  declaran con qué medida se calculó.
- T3, sí: el efecto sobre alpha como rango sobre los cinco ciclos del
  16 nov. _alpha_for no se toca.
- T4, sí: declarado en el docstring de las constantes (fracciones
  medidas en un vivo y un corpus, con N_eff0 entre 4,1 y 10,5; afuera
  de ese rango no se midió).
- La fracción: OK, 0,543 y 0,473, las del par central.
- Las constantes 0,2483 / 0,7076 como valor de arranque: OK, siempre
  que la traza diga en cada evaluación de dónde salió el umbral
  (calibrate, el default por W o el valor de arranque). Es lo que el
  texto 40 va a medir.
- El resto como dice el texto 39. Una unidad, con A1.PAUSA al final.
```
