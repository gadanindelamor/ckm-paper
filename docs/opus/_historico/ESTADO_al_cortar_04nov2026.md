# ESTADO al cortar — 4 nov 2026 (Opus 5.5, Cowork)

La sesión sigue la del 3 nov: ver `ESTADO_al_cortar_03nov2026.md`. La traza de hoy está en `docs/opus/decisiones_en_el_acto.md`, en "4 nov".

## Lo que vale ahora
- **Las elecciones de Opus sobre N_eff, COCO y calibrate, aceptadas por delamor.** Están en el Claude Doc "Elecciones de Opus: COCO, Simpson y calibrate — 3 nov 2026" (https://claude.ai/artifact/GYD6MWxatmJ5F3Q7U4yz9n) y en decisiones:
  - las dos fórmulas en el engine;
  - sigue el plug-in, con Simpson al lado;
  - el criterio del máximo, no;
  - la grilla de λ se queda;
  - contra qué medir W, abierto.
- **D_máx = 1 − ln 2 / ln N_eff₀**, si κ ≤ 2/3. Con eso, en las 14 W COCO no tenía espacio para llegar a 0,40.
- **Lo que agregó delamor:**
  - generaliza la matemática, no las 16 W;
  - los umbrales dependen de N de forma transitiva: con N impar, F(N) = 2 es el piso;
  - la calibración es del paisaje, no sólo de COCO;
  - los tiempos son de una máquina.
- **calibrate se define por lo que hace, no por quién lo consume.** El sesgo de destino está escrito en los nombres (`D_CKM_THRESHOLD`, `applied_to`, "la vara de COCO"). No se cambió nada.
- **delamor ya no pega el output del push:** alcanza con decir "pusheé". Opus lo verifica con `git status` en la misma carpeta, porque `origin/main` se actualiza ahí.

## Espera
1. **Para Code**, cuando haya Codespace, un texto que todavía no está escrito, en este orden:
   - (a) D_máx y κ exactos de las 16 W;
   - (b) la enumeración bajo la medida de referencia, el M1 de Kimi;
   - (c) el d exacto por punto de la grilla;
   - las dos fórmulas de N_eff en el engine.

   Además, lo que ya esperaba: el texto 22 v2 y P19 A.
2. **delamor:** contra qué medir W; si lo que mide calibrate se le da a Monitor como contexto; si el criterio sigue llamándose "separa"; la verificación en dos pasos de GitHub.
3. Lo demás del ESTADO del 3 nov sigue igual.

## Actualización al cierre del 4 nov (noche)
- **Code corrió el texto 22 v2 (completo), el 23 (completo) y el 24 (parcial).** Los reportes están en la BANDEJA, el 4 nov, a las 22:19, 22:42 y 22:55 UTC. Lo principal está en `decisiones_en_el_acto.md`, 4 nov:
  - el registro de calibrate no se persiste;
  - las W de §4.3.1 no están congeladas;
  - la curva exacta: el colapso no es el mínimo en ninguna W;
  - 10 de las 16 W están sobre su piso (A3 de Opus: no eran 12).
- **El texto 24 quedó cortado en el punto 2 (d)** por el límite de uso de 5 horas. Están hechos el 1 (`se_para`) y el 2 (a, b, c): `basin_counts`, `n_eff_simpson` y `estimador_n_eff`. Falta el 2 (d) y los puntos 3 a 6. El estado de Code está en `docs/tasks/ESTADO_texto24_se_para_simpson_segmento_vertical.md`.
- **Para pensar antes de seguir** (delamor: *"lo que llegue desde Code es info, no para darle más textos sin parar, pensar y diseñar"*): con n chico, la inversa de Simpson se pasa hacia arriba (`[2,2]` da 3,0, cuando lo real es 2), y el plug-in se queda corto. Importa para el presente vertical, donde n es la cantidad de textos.
