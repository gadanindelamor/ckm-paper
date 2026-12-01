# Texto para Code — 39 — repo ckm — los defaults de COCO escalados a cada W, y el piso declarado — 17 nov 2026 (Opus 5.5)

*De dónde viene:*
- *delamor, 12 nov: *"los defaults 40 - 60 de umbrales se cambian a algo en la escala matemática posible al menos"* (`decisiones_en_el_acto.md`, 12 nov). Decidido (E3): una fracción del espacio hasta el piso, calculada para cada W. La forma la propone Code.*
- *17 nov: Code fijó los defaults en el par central del 16 nov (0,2483 / 0,7076), por pedido de delamor. Pero un default fijo deja de ser alcanzable con N_eff₀ < 3,587, y en el vivo `serie2_caso2` N_eff₀ ≈ 2 dejó D_max negativo en las 106 evaluaciones (`registers/REG_iap_serie2_caso2_v1.md`).*
- *Va **antes** del texto 40, que es el vivo que lo verifica.*
- *Escrito a las 23:33 UTC / 20:33 GMT−3.*

```
Code: texto 39. Los defaults de COCO escalados a cada W, y el piso
declarado. Por favor. Va antes del texto 40.

- En el Codespace, el git pull --rebase --autostash y el push los hacés
  vos.
- Leé docs/tasks/BANDEJA_opus.md, registers/REG_iap_serie2_caso2_v1.md
  (§2.2 y §4) y docs/opus/decisiones_en_el_acto.md (12 y 17 nov).
- (0) primero: evaluá el texto contra el repo y reportá las tensiones.
- Una unidad, con A1.PAUSA al final.

1. El default escalado a cada W (decidido por delamor el 12 nov, E3).
   Rige sólo cuando calibrate no da umbrales; si calibrate da, rige
   calibrate, como hoy.
   - D_max(W) = 1 − ln F(N) / ln N_eff₀, con F(N) el piso del colapso
     bajo la medida operativa (ya está en landscape_engine: importalo,
     no lo reescribas).
   - El piso de frac_rec es F(N) / N_eff₀.
   - El default es una fracción de ese espacio: el umbral de D entre 0
     y D_max, y el de FR entre el piso y 1. La fracción la proponés vos,
     declarada. Partí de lo medido: el cociente umbral / D_max de las
     calibraciones del 16 nov (los cinco pares de
     registers/REG_iap_serie2_caso2_v1.md §4, cada uno con el N_eff₀ de
     su ciclo). Que el par central del 16 nov quede reproducido.
2. Cuando N_eff₀ ≤ F(N), es decir D_max ≤ 0: COCO no puede actuar en
   esa W con ningún umbral. No inventes un umbral: declaralo como
   condición, como D.5, en el panel, en la traza y en la GUI de
   seguimiento (por ejemplo below_collapse_floor: True, con N_eff₀ y
   F(N) al lado). Es medición que reporta.
3. Un efecto que hay que medir y declarar, no cambiar: _alpha_for
   normaliza D_ckm sobre [umbral, 1], así que un umbral por W cambia
   cuánto comprime COCO. Medilo y reportalo. No toques _alpha_for: eso
   es de delamor.
4. Tests: el default queda dentro del rango alcanzable de cada W; la
   condición del piso aparece cuando corresponde; la ruta calibrada no
   cambia; el par central del 16 nov se reproduce. La suite completa en
   serie, y el mecanismo corrido.
- No se toca la línea del campo del device, ni el gate, ni calibrate.
  Nombres nuevos en inglés. Nada al paper.
- El reporte va a la BANDEJA con lo que sí, lo que no y lo que no sé.
  Commits nombrando archivos, sin la línea Claude-Session.
```
