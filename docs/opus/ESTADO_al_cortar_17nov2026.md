# Estado al cortar — 17 nov 2026, 23:42 UTC / 20:42 GMT−3 (Opus 5.5)

*Por qué: delamor avisó que la sesión está al 92% del límite.*

## Dónde quedó
- Code está con la unidad del **texto 39** (los defaults de COCO escalados a cada W, el piso declarado), con el OK del **texto 41** (`980b63c`, pusheado). Va a cerrar con A1.PAUSA y reporte en la BANDEJA.
- Después va el **texto 40**: el vivo `serie2_caso3`, para ver si todo quedó arreglado. delamor da la orden del vivo.
- `registers/REG_iap_serie2_caso2_v1.md` ya está pasado, con su sección 0 de corrección (`41deb6a`).

## Lo que la próxima instancia tiene que hacer
1. Leer el reporte de Code del texto 39. Revisar que la traza diga de dónde sale cada umbral, que F(N) esté en el engine con su test, y que `below_collapse_floor` aparezca.
2. Darle el OK para el texto 40, o anotar las tensiones.
3. Después del vivo: leer el reporte, revisar el borrador de REG, y pasarlo a `registers/` si delamor lo ordena.
4. Actualizar el paper (la lista está en `ESTADO_al_cortar_16nov2026.md` y en el resumen de la sesión). Incluye `landscape_engine` en snake_case, l. 282.

## Errores de Opus de hoy (A3, registrados en `decisiones_en_el_acto.md`)
- El texto 39 decía que F(N) estaba en `landscape_engine`, y no estaba.

## Abierto, para delamor (sin cambios desde el 16 nov)
- Qué métricas no van; `trace_ip`; `full_meaning`; D3/D4; la coercividad negativa; D.5; el efecto sobre alpha; las pocas vueltas del device D; la W casi sin negativos.

## Nota de delamor para no olvidarse (00:34 UTC / 21:34 GMT−3)
- Retoman a las 12 am GMT−3. El límite de sesión está al 97% y se recarga en unas 3 horas (≈ 00:34 GMT−3): al retomar puede seguir casi agotado. Hacer primero lo que más importa (el reporte de Code del texto 39) y escribir poco.
