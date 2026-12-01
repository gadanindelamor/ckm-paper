# Estado al cortar — 18 nov 2026, tarde (Opus 5.5, Cowork)

*Sesión nueva, con arranque en frío, de 17:38 a 19:48 UTC (14:38 a 16:48 GMT−3). Reemplaza como "lo más nuevo" al ESTADO de la mañana del mismo día (`ESTADO_al_cortar_18nov2026.md`), que queda vigente en lo que éste no toca.*

## Hecho
- **Charla registrada:** `CHARLA_frontera_gate_orden_contiguo_18nov2026.md`. Las fórmulas por ciclo de rebuild (Δᶜ = Σ (Π a) · δᴹ; Wᵢ sale del rebuild del corpus, y Calibrate sólo da θᵢ); el gate como frontera de la representación de CKM; el orden contiguo. Es PENSADO, no DEFINIDO.
- **Paper v41.8** (borrador y print), `23548ca`: casos 1–3, márgenes con ε, defaults de COCO, la cautela con aislar y con el azar, el encuadre, el monólogo de N = 32. La GUI humana no bloquea: el paper dice que los gates no muestran lo mismo.
- **Dos pedidos de delamor para la GUI de seguimiento** (decisiones, 19:40 y 19:50 UTC): que trace_ip sea legible, y superponer capas de perspectivas (no comparar curvas).
- **TASK de dependencias:** se le agregó la unidad 1b, el rebuild como punto de alineación (`a4f0fe5`). Texto para Code: **43** (`296d1bc`), unidades 1 y 1b juntas, de sondeo.

## Lo que espera
- **Code:** el texto 43. delamor se lo pega.
- **delamor:** lee el borrador del paper v41.8.
- **delamor decide:** qué hacer con la divergencia de D_max (abajo).

## Lo raro
- **D_max no es una cota de D_ckm** (E5): en los casos 2 y 3, D_ckm fue positivo con D_max negativo. Dicen lo contrario el comentario de `coco.py` (texto 39), la `causa` de `below_collapse_floor`, el REG del caso 3 y la entrada de Opus del 17 nov. A3 de Opus: esa cuenta la hice yo. El código no se tocó.
- **Lo que sigue vigente de la mañana:** `BANDEJA_opus.md` sin tocar desde el 17 nov. Las respuestas a los reportes de Code están en otros archivos.
