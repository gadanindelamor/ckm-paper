# Texto para Code — 40 — repo ckm — el vivo serie2_caso3, para ver si todo quedó arreglado — 17 nov 2026 (Opus 5.5)

*De dónde viene:*
- *delamor, 17 nov: *"y vamos a hacer un vivo más, para ver si está todo fixeado"*.*
- *Va **después** del texto 39. Verifica en un vivo lo que se cambió desde `serie2_caso2`: los defaults de COCO (primero fijos, ahora escalados a cada W), la condición del piso, el costo de `basin_distance` medido una de cada cinco, y la verificación de los disparos de COCO como comando.*
- *Nombre: `serie2_caso3`. Los artefactos van a decir `caso0` / `S2-C0`, como en los dos anteriores.*
- *Escrito a las 23:33 UTC / 20:33 GMT−3.*

```
Code: texto 40. El vivo serie2_caso3, para ver si todo quedó arreglado.
Por favor. Va después del texto 39.

- En el Codespace, el git pull --rebase --autostash y el push los hacés
  vos. Nada de git mientras el vivo corre.
- Leé docs/tasks/BANDEJA_opus.md antes de arrancar.

0. Las dos GUI, como en el texto 38 v2: la del device humano en el 7860,
   ruta /ui/, y la de seguimiento en el 7861. Que no choquen. Pasale a
   delamor las dos URLs en la BANDEJA antes de disparar.
1. El mismo caso y los mismos cuatro devices que serie2_caso2 (D con
   allam-2-7b). La línea del campo del device sin cambios. Ninguna
   intervención durante el vivo. El gate corre: si frena, no lo
   atravieses, reportá y A1.PAUSA.
2. --check (4 llamadas) y después el vivo. La GUI de seguimiento en modo
   en vivo mientras corre.
3. Al terminar, lo que este vivo tiene que mostrar, medido:
   - de dónde salieron los umbrales en cada evaluación (calibrate, o el
     default escalado a la W) y si eran alcanzables;
   - si apareció la condición del piso (N_eff₀ ≤ F(N)), y en cuántas
     evaluaciones;
   - la regla de disparo de COCO contra la traza, con
     tools/measure/measure_coco_firing_rule.py;
   - el costo de las métricas, con basin_distance una de cada cinco,
     contra el 54% de serie2_caso2;
   - la exportación estática de la GUI en docs/tasks/;
   - el registro como borrador, con el commit, el diff desde serie2_caso2
     (5287d24), el stack y los modelos. El stack no es nuestro.
4. "Todo arreglado" es lo que delamor quiere ver. No lo afirmes: decí
   qué se verificó, qué no y qué no se pudo, con su medición.
- El reporte va a la BANDEJA con lo que sí, lo que no y lo que no sé.
  Commits nombrando archivos, sin la línea Claude-Session.
```
