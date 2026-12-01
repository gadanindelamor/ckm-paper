# ESTADO al cortar — 2 nov 2026 (Opus 5.5, Cowork)

La traza de esta sesión está en `docs/opus/decisiones_en_el_acto.md`, en "31 oct (noche) — registradas el 2 nov" y "2 nov". Lo anterior sigue en `ESTADO_al_cortar_31oct2026.md`. Desde hoy el ESTADO va sólo al repo, no a `contexto_claude`.

## Lo que vale ahora (delamor, 2 nov)
- **Se vuelve a trabajar como antes**, que delamor aclaró: *"como antes es como esta sesión… larga, densa, pesada, en vez de arranque desde cero de instancias más frecuentes, muchas sesiones más livianas… que es lo que recomienda el bolsillo"*. A3: Opus lo había leído al revés, como sesiones de minutos.
- **La responsabilidad de lo que pasó es de delamor:** *"NADA tenés que ver VOS o Code"*.
- **Los docstrings no se emprolijan según PEP 257.** La fricción entre un docstring y su código es información. El caso está en decisiones: `firma_ckm.py`.
- **NEWTON:** *"Later corrections to the instrument do not retroactively invalidate a test of the instrument; they date it."* Está en el paper desde la v14. Lo que se supo después se agrega con fecha, y no se tacha. Hoy se aplicó al REG del intento 5.
- **Para proponer ajustes,** delamor pide hacerlo desde un estado que permita notar la propia mecanicidad. Es una condición para proponer, no un contenido.
- **El repo es privado** desde el 2 nov.

## Hecho en esta sesión
- **Decisiones** que faltaban, registradas tarde: la relectura de §4.2.2, la v37 y la v38. También las de hoy: A3 sobre la responsabilidad, los docstrings, y una A5 sobre el impulso de cerrar lo abierto, que queda para observar en otras instancias.
- **La renumeración de la v38**, verificada por script contra la v36: está completa.
- **La v39** (`docs/opus/PAPER_Landscape_Driven_Device_v39_borrador_opus.md`, `…_print_opus.md`). Es la v36, con el cuerpo de la v38, y la §6 rehecha de cero por afirmación, leyendo ocho archivos de tests enteros. A la fila de la separación en §9.1 se le agregó su contraparte. Lo que apareció al leer está en el bloque, para delamor:
  - §4.1.6 declara la extracción v1, y el código implementa la v2 (18 oct);
  - el docstring de `extremo_colapso` dice *"N_eff → 1"*, contra F(N);
  - hay docstrings de tests que contradicen su propio test;
  - el test de Goles no fija la regla de desempate.
- **El REG del intento 5** pasó a `registers/REG_iap_serie2_caso0_intento5_v1.md`. Se le agregó la §9 con la segunda calibración, sin reescribir lo de Code.
- **El texto 22 v2** reemplaza al texto 22: ya no pide "corregir" el REG.
- **`ARRANQUE_opus.md`:** dónde están el ESTADO y las decisiones (en el repo), y que el repo es privado. La copia de `contexto_claude` no se tocó.

## Espera
1. **delamor** lee la v39 y su bloque, empezando por las preguntas de "Para delamor".
2. **El Codespace:**
   - el texto 22 v2;
   - P19 A (la forma: CRITERIOS §4);
   - la curva exacta de calibrate;
   - §5.2 con la extracción de hoy.
3. **Lo de delamor:**
   - `PENDIENTES_delamor_30oct2026.md`, parte C;
   - los ítems del review frío del v34 que tocan lo suyo;
   - la relectura de §4.2.2, §4;
4. **Después:** el review frío de la v39 `_print`.

## Lo que esta sesión no hizo
- No leyó los otros 42 archivos de la suite ni los drivers.
- No corrió nada.
- No verificó lo de PHP ni lo de GitHub. delamor lo mencionó y Opus no lo buscó.
- `bash.exe.stackdump` en la raíz del repo es un crash de Git Bash del 2 nov, 17:39 UTC. No está trackeado y no se tocó.
