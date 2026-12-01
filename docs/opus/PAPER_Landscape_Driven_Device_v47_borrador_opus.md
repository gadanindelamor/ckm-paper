# The Cohesive Knowledge Model: A Convergent Basin-Mass Diversity Estimator for Hopfield Landscapes over Co-occurrence Fields
> **v47 BORRADOR — Code (Opus 5), 1 dic 2026 (08:23 UTC / 05:23 GMT−3), sobre la v46. Este bloque se retira antes de publicar.**
>
> **De dónde sale:** el texto 49 de Opus (CP8). delamor publicó el release `v1.0.0` de `gadanindelamor/ckm-paper` el 1 dic a las 07:35:12 UTC, sobre el commit `36cab7b`, y Zenodo emitió el DOI 7 segundos después. La v46 está aprobada y es la del release: **no se reescribe** (NEWTON), y el cambio va en esta versión nueva.
>
> **Qué cambia respecto de la v46 — sólo el DOI y el nombre del repo, nada más:**
> - **Code Availability:** el repo pasa de `gadanindelamor/ckm` (privado) a `gadanindelamor/ckm-paper` (el público), y se suma el **concept DOI 10.5281/zenodo.24709991**, que resuelve siempre a la última versión. No se cita el DOI de la versión (`…24709992`, v1.0.0), que caducaría con el próximo release.
> - **Primary Sources — Project Documents, *Working Reports v2–v31*:** `Repository: gadanindelamor/ckm` pasa a `gadanindelamor/ckm-paper`. Los 26 informes están en el repo público, en `docs/work_reports/`.
>
> **Lo que declaro y no toco** (está fuera de lo que el texto 49 habilita):
> - La entrada de *Working Reports* sigue diciendo **"Unpublished"** mientras apunta a un repo público. Cambiar eso es cambiar lo que el paper afirma, no el DOI. Queda para delamor.
> - *Code Availability* dice que el resultado de la suite **queda registrado en las notas del release**. Las notas del `v1.0.0` son una sola línea (*"First public release: paper v46 and the CKM instrument."*) y **no traen la suite**. La frase se vuelve verdadera si las notas del `v1.0.1` la traen: Code le dejó a delamor el texto para copiar, en la BANDEJA.
>
> **Pendiente:** el de la v46, sin cambios.
>
> **v46 BORRADOR — Opus 5.5, 27 nov 2026 (08:45 UTC / 05:45 GMT−3), sobre la v45. Este bloque se retira antes de publicar.**
>
> **De dónde sale:** el texto 45 de Code (`3d9356b`) encontró que el paper dice seis herramientas MCP y que son ocho. Opus lo verificó en `iap_chatroom/mcp_server.py`: hay ocho `@mcp.tool`, también en `cebe655`, el commit del caso actual. `get_clock` y `get_clock_log` existen desde el 9 oct (`6151120`).
>
> **Qué cambia respecto de la v45:**
> - **§7.1:** "six tools" pasa a "eight tools", y la lista suma `get_clock` y `get_clock_log`.
> - **§9.2:** "6 tools" pasa a "8 tools".
> - El dato venía de la v41.7: el paper afirmaba algo que el código no hace.
>
> **Pendiente:** el de la v45, sin cambios.
>
> **v45 BORRADOR — Opus 5.5, 27 nov 2026 (08:04 UTC / 05:04 GMT−3), sobre la v44. Este bloque se retira antes de publicar.**
>
> **De dónde sale:** delamor pidió revisar los apéndices de las AUTO y el glosario; Opus listó lo que encontró y delamor confirmó: *"sí, aplicá a la v45"*. Además entran los números de la suite del texto 44 (Code, `1e9bf47`).
>
> **Qué cambia respecto de la v44:**
> - **Apéndice A, la introducción:** decía que cada entrada se cita en el texto, y hoy el cuerpo cita sólo seis (AUTO-3, 4, 5, 6, 10 y 14). Ahora dice que algunas se citan y las otras quedan como traza, y que los números de sección de cada entrada son los de la versión en que se escribió.
> - **AUTO-9:** se agrega una nota fechada con el margen exacto con ε (−0.065339, §7.2). La nota del 12 nov, con el valor anterior a ε, queda como estaba. El orden de las entradas (AUTO-6 antes que AUTO-5) no se toca, porque es traza.
> - **Apéndice B:** "Device" ya no le atribuye el loop ODA a un humano; "Separates" distingue la condición muestreada de su contraparte exacta F(N), como §6.5; CKMLandscapeConfig suma `scale`, como §4.2.3; entran siete términos que el paper usa: W_pos / W_mixta, Δ, c(S), σ_prompt, `n_runs` / `seed`, D_CKM_THRESHOLD / FRAC_REC_MIN y Firma_CKM.
> - **§6.10:** la corrida de la suite del 27 nov (1216 recolectados, 1203 passed, 6 skipped, 7 xfail, 0 fallas; Python 3.12.1, pytest 9.1.1, numpy 2.4.6, 2 CPUs). La del 6 nov queda, fechada.
>
> **Pendiente:** si la v45 es la versión del release (delamor); *Code Availability* con el repo público, su tag y su DOI; el PDF; el test que va a vencer con una DEFS v22 (`test_la_cita_a_la_mas_alta_no_es_un_hallazgo`, próximo texto para Code).
>
> **v44 BORRADOR — Opus 5.5, 27 nov 2026 (07:34 UTC / 04:34 GMT−3), sobre la v43. Este bloque se retira antes de publicar.**
>
> **De dónde sale:** los pendientes de la v42, ahora con el repo a mano. Leído en `registers/REG_iap_serie2_caso0_intento3_v1.md` y `…intento4_v1.md`.
>
> **Qué cambia respecto de la v43** (dos celdas de la tabla de §7.2 por fila):
> - **Intento 3:** fecha **22 Oct 2026** (el REG: "Fecha: 2026-10-22"; pasó a `registers/` el 23 oct) y **0** compresiones.
> - **Intento 4:** fecha **27 Oct 2026** (el REG: "Fecha: 2026-10-27") y **0** compresiones.
> - Las compresiones no salen del contador `triggers`, que vuelve a 0 en cada renacimiento de COCO (lo que pasó con el caso 1). Salen de la zona de cada evaluación, que los REG dan completa: `stable` en 27 de 27 (intento 3) y en 65 de 65 (intento 4). Una evaluación `stable` no comprime.
>
> **Aclaración (A3 de Opus):** el "cambio más" de delamor que anoté en el bloque de la v43 era el mismo nombre, CKMLandscapeEngine, que ya está en la v43. No hay otro cambio pendiente de él.
>
> **Pendiente:** el test `tests/test_version_citada.py` (texto 44 para Code); *Code Availability* con el repo público, su tag y su DOI; el PDF.
>
> **v43 BORRADOR — Opus 5.5, 22 nov 2026 (17:00 UTC / 14:00 GMT−3), sobre la v42. Este bloque se retira antes de publicar.**
>
> **El pedido** (delamor, 22 nov): *"solo corregirle el nombre… a Landscape Engine, cuando se describe la arquitectura… lo mismo, formato… que config… CKMLandascapeEngine, similar a Config"*. Se escribe **CKMLandscapeEngine**, con la misma forma que CKMLandscapeConfig. La "a" de más en "Landascape" se leyó como error de tipeo.
>
> **Qué cambia respecto de la v42:**
> - **§4.2.3:** la viñeta del engine dice **CKMLandscapeEngine**, al lado de CKMLandscapeConfig. La ruta del archivo (`services/landscape_engine.py`) no cambia, porque es el nombre del archivo en el repo.
> - **Apéndice B:** la fila del glosario lleva el mismo nombre, para que coincida con §4.2.3.
> - Las otras cuatro apariciones de `landscape_engine` son rutas de archivo (§4.1.2, §4.1.5, §4.2.3 en los β, §4.3.1) y quedan como están.
>
> **Pendiente:** lo de la v42, sin cambios. delamor hizo un cambio más por su cuenta ("una cosita más… yo lo hice"), que todavía no pudo compartir desde el celular; entra en la versión siguiente.
>
> **v42 BORRADOR — Opus 5.5, 21 nov 2026 (22:07 UTC / 19:07 GMT−3), sobre la v41.7. Este bloque se retira antes de publicar.**
>
> **El pedido** (delamor, 19–21 nov): la v42 parte de la **v41.7**, que es la última válida. La v41.8 y la v41.9 no están aprobadas, y sus razones quedaron en el chat y en `decisiones_en_el_acto_sin_PC_19-20nov2026.md`. La v42 lleva *"la hoja aparte escrita al revés del capítulo 7… aprobado"*, los datos verificados de la v41.8 (*"si corresponden, ponelos… las charlas no"*) y lo que tiene sentido de su archivo `REVISION PENDIENTES PAPER` (*"no es un dictado de texto textual, son mis consideraciones"*). Criterio: *"el paper es un documento que se prepara… para presentar que hace un aporte a la ciencia"*; datos sí, proceso no.
>
> **Cómo se hizo:** sin la PC (casa de delamor sin internet), sobre la copia de la v41.7 que delamor adjuntó desde el celular (borrador y print). Un script aplicó cada cambio y exigió que cada frase reemplazada apareciera una sola vez.
>
> **Qué cambia respecto de la v41.7:**
> - **§7, reescrita al revés** (la hoja aprobada): 7.1 el caso actual (`serie2_caso3`); 7.2 las corridas anteriores de la serie 2, en una tabla, más dos notas de datos (F(N) y `bdb98f5b`; la resolución del estimador en el intento 6); 7.3 la serie 1, con su tabla y el caso 0.12; 7.4 lo que la serie no establece, en un párrafo. Salen las "variables incontroladas", el encuadre de la serie 1, las notas de proceso, la nota de antecedentes del ODA y la §7.6, que queda como fila del caso 0.15. Ajustes mecánicos sobre la hoja: (a) la forma cerrada de F(N) vuelve al párrafo de los intentos 2–4, porque §4.1.5, §4.3.1 y §6.5 la citan; (b) se restituye el rótulo **Free will** en §7.1, porque §3.9 lo cita; (c) frac_rec se define en §7.1, porque sólo estaba en la §7.4 vieja; (d) para las fechas de los intentos 3 y 4 la tabla dice "Oct 2026", porque la fecha exacta no está en la v41.7 (la del intento 2, 21 oct, sí está en la traza).
> - **§4.2.1:** qué hace COCO cuando `calibrate` no da umbrales: los valores declarados con su origen, el default por W y la condición del piso. Verificado en `services/coco.py` y `services/monitor_service.py` el 18 nov.
> - **§6.6:** los defaults se nombran (`D_CKM_THRESHOLD`, `FRAC_REC_MIN`), porque el 0,40 / 0,60 de la v41.7 ya no es lo que usa el código.
> - **§9.1:** una fila: la regla de COCO aplicada a la traza de cada vivo.
> - **§9.2:** los casos 1–3; y tres herramientas disponibles (*REVISION PENDIENTES*): la interfaz del device humano (`ui_gradio.py`, verificada el 18 nov: textbox, el estado y la Firma como JSON); la GUI de seguimiento (`tracking/`, verificada el 18 nov: proceso aparte que sólo lee la traza, autoescala con switch al eje común, exporta HTML); y la regla de COCO contra la traza (`tools/measure/measure_coco_firing_rule.py`).
> - **Referencias a §7** desde el resto del paper: se movieron adonde quedó lo citado (§4.1.2, §4.1.5, §4.2.2, §4.3.1, §6.5, §6.9, §8.4, §9.1, §9.2, §9.5). En el Apéndice A, las entradas AUTO que citan "§7.4" no se tocaron: son traza de versiones anteriores.
> - **Apéndice B, glosario** (delamor: *"un breve glosario… si me pongo en lugar de alguien que no sabe"*). Una línea por término, con la sección. Las definiciones son las del paper.
>
> **La GUI del device humano y la condición del 15 nov:** el paper describe qué muestra esa interfaz y no dice que muestre lo mismo que los gates de los devices IA.
>
> **Pendiente (no va en el cuerpo):**
> - las compresiones de los intentos 3 y 4 (los "—" de la tabla de §7.2) y sus fechas exactas, desde sus REG, cuando vuelva el repo;
> - el test `tests/test_version_citada.py:96`, que tiene clavado `"v41.7"` (próximo bloque de textos para Code);
> - *Code Availability* con el repo público, su tag y su DOI (Fase D); el PDF (delamor).
>
> **v41.7 BORRADOR — Opus 5.5, 13 nov 2026 (18:01 UTC / 15:01 GMT−3), sobre la v41.6. Este bloque se retira antes de publicar.**
>
> **§4.2.3, el engine.** delamor (nota del 13 nov, `antropic/___project/workflow_proyectos/some-thoughts.md`): *"Engine: un solo corazón. Es un componente. ¿Se incluye en el paper?"*. Ante la propuesta de Opus: *"sí, a todo lo que propusiste"*. Va una viñeta antes de CKMLandscapeConfig. Verificado en el código: `monitor_service.py:92` y `:1193-1195`, `coco.py:101` y `:778-783` importan y delegan en `landscape_engine`; `calibrate.py:152` usa `count_attractors` y `d_ckm`. **Sin verificar:** que ningún otro módulo de `services/` tenga una relajación propia, porque no lo busqué.
>
> **v41.6 BORRADOR — Opus 5.5, 13 nov 2026 (04:45 UTC / 01:45 GMT−3), sobre la v41.5. Este bloque se retira antes de publicar.**
>
> **De dónde sale:** el texto 33. Code verificó leyendo, sin correr nada, los seis ítems de datos del review de la v41.1 (`docs/tasks/REPORTE_texto33_datos_review_v41_1.md`, `cb04065`). Opus llevó al paper lo confirmado; todo es de fecha o de definición, y ningún número cambia.
> - **31, §4.1.2:** 141/200 y 136/200 son del 8 sep (`REG_orbitas_conjuntos_invariantes_v1`, `90f24ca`), con el paso anterior a ε. Se fecha, y se dice que con el paso de hoy no se volvió a medir.
> - **32, §5.2:** el nulo y los porcentajes de marcadores son del 15 oct, con la extracción v1. La v2 es del 18 oct (`9414157`). Se fecha como los valores de estabilidad.
> - **54, §5.2:** "pairs" son incidencias par–texto; por eso 235 > 190. El código que contó el 235 no está en el repo (quedó en la BANDEJA del 15 oct).
> - **44, §5.2 (fourforums):** 146 es la componente conexa más grande (regla O3, `docs/opus/ckmdatasets/build_W_v8n.py`). Las permutaciones son 1000, y el p es empírico con +1 (`fourforums_pipeline_v8l.py:399-400`): 26 de 1000. La z es paramétrica y no da ese p. Code lo verificó por la fórmula y la aritmética: la salida de la corrida está en el Codespace `ckmdatasets`.
> - **40, §6 y §7.4:** las 14 son las W con curva de `calibrate` de los intentos 2–4; las 16 suman las 2 del intento 5. Del intento 2, dos versiones no tienen curva: la primera y la de 80 textos. "Second rebuild" pasa a "the second W (the first rebuild)".
> - **53, §4.2.2:** la evaluación de período 2 es del intento 4 (evaluación 62, `6ca344c3`). La nota de fuente decía intento 5; ahora nombra el 4.
>
> **v41.5 BORRADOR — Opus 5.5, 13 nov 2026 (01:08 UTC / 22:08 GMT−3), sobre la v41.4. Este bloque se retira antes de publicar.**
>
> **§3.5, Δ_r.** delamor pidió revisar si estaba bien mencionar Δ_r ahí (13 nov). Lo revisó Opus contra `services/monitor_service.py`, l. 430–452, y `services/coco.py`, `observe`. delamor: *"de acuerdo… delta r hay 2, en monitor y en coco… delta r está al borde de BABEL, es como decir W"*.
> - **Hay dos Δ_r**, uno por observador: `Δ_r_pares` (Monitor) y `Δ_r_compresiones` (COCO). Más `Δ_r_torsion`, que no entra a W_eff. La frase decía "Δ_r" como si fuera uno, y nombraba como lo que entra a "los pares que la relajación expulsó", sin decir "en todas las fases".
> - **La nota citaba `_rejected_pairs`**, que desde el 8 oct no es lo que entra a Δ_r: mira una sola fase y queda sólo para el panel histórico. Ahora cita `pares_por_orbita`.
> - **A3 de Opus:** en la v41.4 había cambiado "the field rejected this combination" por "relaxation expelled this combination", y la frase quedó falsa: un par expulsado por la relajación sí está en Δ_r. El párrafo habla de lo descartado antes de escribir. Ahora dice "discarded before it was written".
> - **Babel, en el resto del paper:** quedaban seis "Δ_r" sin subíndice. Cuatro nombraban al de Monitor y pasan a `Δ_r_pares`: el guard de §6 (Σ > 0), la fila de `torsion_lo_que_queda_afuera.py` y las sumas de los intentos 5 y 6 en §7.4 (el panel `Delta_r_sum` es el de Monitor). Dos quedan como nombre de la familia: el título de §4.2.2 y "sha256(accumulated Δ_r)" de §4.2.3, que no verifiqué contra el código.
>
> **v41.4 BORRADOR — Opus 5.5, 12 nov 2026 (07:23 UTC / 04:23 GMT−3), sobre la v41.3. Este bloque se retira antes de publicar.**
>
> **De dónde sale:** delamor, 12 nov: *"la relajación sí expelled. el campo no rechaza.. rejected pares → cambiar en el paper porfa"*.
>
> **Qué cambia:**
> - "relaxation expelled" (§3.5) queda, con el rótulo de delamor.
> - Donde el paper decía que un par era "rejected", o que el campo rechaza, ahora dice "expelled", y el sujeto es la relajación: §3.5 (dos frases), §4.2.2 (seis), §4.2.3 (β_i), §6 (la clasificación, dos), §7.4 (el intento 5) y §9.2 (COCO y FabricationService).
> - **Lo que no se toca:** los nombres del código (`_rejected_pairs`, en la nota de §3.5, lleva "the code keeps the older name"), y el "is rejected" de §6.7, que es validación de una entrada y no el campo.
> - La nota de AUTO-15 dice que el rótulo quedó.
>
> **§3.3, Hill (ítem 15 del review),** 07:27 UTC / 04:27 GMT−3. delamor: *"si confirmo"* a la propuesta de Opus. La verificación más fuerte pasa a ser la enumeración exacta (§4.3.1). La convergencia con Hill y Thirumalaiswamy se queda, pero no como verificación (§3.8), y se dice que Hill dejó de ser independiente desde que es la definición de N_eff.
>
> **El intento 6 entra.** delamor, 12 nov: *"intento 6 si aporta, SI; si rellena entonces es tu decisión Opus. Confirmo lo que decidas"*. Opus decide que aporta: es la única corrida en vivo con la regla de empate con ε. Muestra, en W nacidas de un vivo, que con ε el paso del código coincide con el exacto (sin ε diferían en casi un quinto de los estados), que el veredicto muestreado y el exacto coinciden en 4 de 4, y la resolución del estimador a n_runs = 200 (tres W distintas, la misma curva bit a bit). Va como dato y sin interpretación, como el REG: el encabezado de §7, §7.2, la tabla y el párrafo de §7.3–7.4, §7.5, §4.2.2 (la torsión, 189 evaluaciones), §9.1, §9.2 y §9.5. Fuente: `registers/REG_iap_serie2_caso0_intento6_v1.md` (§2, §3, §4, §5, §9 y §10).
>
> ---
>
> **v41.3 BORRADOR — Opus 5.5, 12 nov 2026 (07:19 UTC / 04:19 GMT−3), sobre la v41.2. Este bloque se retira antes de publicar.**
>
> **De dónde sale:** el ítem 56 del review frío (la política de versiones, AUTO-15). delamor, 12 nov: *"la política de versiones (AUTO-15). ya se puede modificar"*. Con eso se corrigen los pasajes que AUTO-15 dejaba sin corregir, y con ellos los ítems 50 y 51, que dependían de esa regla. Cada corrección se verificó contra los REG y el código.
>
> **Qué cambia respecto de la v41.2:**
> - **El encabezado de §7:** "attempts 1–5, 20–29 October". El intento 5 corrió el 29 oct (`REG_…intento5_v1.md`).
> - **§7.2:** el intento 5 usó los mismos modelos (el bloque `DEVICES`, idéntico byte a byte, según el REG) y también arrancó en ZERO_SHOT. Pasan a "attempts 3–5", "All five" y "…intento5". "CKM did not [change]" era falso (ítem 51): desde el intento 4 la primera W pasa por `calibrate` y corre con n_runs = 1000, y el intento 5 corrió con el muestreo único por defecto.
> - **El ±1–5 %, en tres lugares (§4.3.1, §7.2, §8.4):** viene de `REG_seleccion_nodos_desempate_v1` §8, que mide un caso IAP (caso09), tres W, tres semillas y n_runs = 1000. Da ±1 % en dos W y ±5 % en la tercera. Se dice eso, que 1000 es el único valor medido por encima de 50, y que la medición de §4.3.2 (10 semillas, tres corpus) da un rango del 7–9 %. Donde decía "basin masses varied", ahora dice N_eff, que es lo que mide el REG.
> - **§7.4, el umbral de `calibrate`:** está en el punto medio entre los dos extremos del camino, λ = 0 y λ = 1, no "del salto". Se leyó el cuerpo de la función, no sólo el docstring (`services/calibrate.py:410` y `:420`). No separa si el extremo colapsado no da más D_ckm que λ = 0 (`:404`).
> - **§9.2:** el intento 5 entra, con su margen exacto (ítem 50).
> - **§9.5:** el corpus salió de la acumulación en los intentos 2–5, no sólo en el 2 y el 3. En el intento 1 se quedó en 13 textos (`REG_…intento1_v1.md`:28).
> - **El Apéndice A:** AUTO-9, AUTO-13 y AUTO-15 no se reescriben, porque son traza. Llevan una nota fechada (NEWTON).
>
> **Pendiente:**
> - "relaxation expelled" (§3.5): la decisión del 30 oct era sacarlo cuando delamor eligiera el rótulo. Sigue esperando el rótulo.
> - **El intento 6** (6 nov, `REG_…intento6_v1.md`, ya con la regla de empate con ε) no aparece en el paper. Es una pregunta para delamor.
> - Lo que confirme el texto 33 va a la versión siguiente.
>
> ---
>
> **v41.2 BORRADOR — Opus 5.5, 12 nov 2026 (07:09 UTC / 04:09 GMT−3), sobre la v41.1. Este bloque se retira antes de publicar.**
>
> **De dónde sale:** el review frío de la v41.1 (`docs/opus/REVIEW_PAPER_Landscape_Driven_Device_v41.1_print_12nov2026.md`, 62 ítems; el triage está en `decisiones_en_el_acto.md`, 12 nov). Fase A: sólo errores de hecho, de número o de referencia, verificados por Opus contra el texto y el repo.
>
> **Qué cambia respecto de la v41.1** (diez frases, todas agregan precisión; no se saca contenido):
> - **Abstract (ítems 27 y 45 del review):** el sesgo es "known in closed form to first order", y el resto ya no se atribuye a dispersión entre semillas, que no se midió. **A3 de Opus:** "the rest is dispersion across seeds" lo había escrito Opus en la v40.2, con una sola semilla.
> - **§4.3.1, el párrafo fechado (45):** lo mismo.
> - **§4.3.2 (5):** el 7–9 % es el rango (la columna "seed" de la tabla); al lado, la desviación estándar (2–3 %).
> - **§4.2.3 (1):** `sampling_mode = "uniform"` es la medida de referencia de §4.1.5, no la uniforme en {−1,+1}^N.
> - **§6.3 (55):** T(W) se define donde se usa: el número de triángulos frustrados de W.
> - **§9.1, la tabla (42):** "Verified against exact enumeration" lleva su fecha (8 sep, extracción v1).
> - **Las referencias (55):** cuatro de la lista nunca se citan en el texto (Goltsev 2006, Lewis 2020, Yedidia 2003, Baars 1988). Llevan "(Not cited in the text)". Shaw y Fremantle están bajo "Declared Influences", donde no citarlas es lo esperado.
>
> **Lo que el review marcó y no se cambia:**
> - "§4.2.4" en §7.4 existe ("Premises"): el referee se equivocó;
> - H_STOP se define donde aparece;
> - la "formulación de determinismo" (17) no es falsa: da condiciones suficientes.
>
> **Pendiente (no va en el cuerpo):**
> - los ítems de datos del grupo A, que necesitan los archivos de salida. Los verifica Code: 32 (el nulo de §5.2, ¿con la extracción v1?), 31 (los conteos de período 2, ¿con qué paso de empate?), 54 (los 235 pares con N = 20), 40 (14 contra 16 W), 44 (el p de fourforums y sus permutaciones) y 53 (qué intento). Si se confirman, van a una v41.3;
> - los ítems del grupo B, que son de delamor (la política de versiones, el encuadre, §3.3, §8 y §9.4);
> - *Code Availability* con el repo público nuevo, su tag y su DOI de Zenodo (Fase D);
> - el PDF (delamor).
>
> ---
>
> **Traza (el bloque de la v41.1, tal como estaba):**
>
> **v41.1 BORRADOR — Opus 5.5, 12 nov 2026 (04:56 UTC / 01:56 GMT−3), sobre la v41. Este bloque se retira antes de publicar.**
>
> **El pedido** (delamor, 12 nov): *"paper cerrarlo. ver una versión para Zenodo, no arXiv"*; y el 10 nov: *"versión del paper donde M.M NO VERIFICA la VERDAD"*.
>
> **Qué cambia respecto de la v41** (Fase A del plan de cierre: sólo errores de hecho o de número; cinco frases):
> - **§4.1.2 y §6.10: "13–22%" pasa a "5.1–21.5%".** Es el rango sobre las 14 W (53.138 a 225.510 de 2^20). El "13–22%" salió de las tres primeras filas de la tabla. Lo encontró Code en el texto 28, (C), con dos fuentes que coinciden: `process/paso_de_float64_hasta_05nov2026/margen_exacto_14W_resultado.json` y `experiments/epsilon_del_empate_16W.py`.
> - **§4.1 (dos lugares): "veracity" sale.** M.M. no habla de la verdad: pide que no haya distancia entre lo declarado y lo hecho (delamor, 10 nov; `docs/opus/decisiones_en_el_acto_historico_hasta_20261109.md` y `decisiones_en_el_acto.md`, 10 nov). Queda "whether a device does what it declared" y "Declarative coherence becomes verifiable".
> - **§3.9: una frase** después de la definición de M.M.: *"M.M makes no claim about truth: it asks that there be no distance between what is declared and what is done."*
>
> **Pendiente (no va en el cuerpo):**
> - el review frío de este `_print` (Fase A.1, con la skill cold-referee): de lo que traiga, sólo los errores de hecho o de número verificados contra el repo;
> - *Code Availability* nombra hoy el repo de trabajo. Con el camino A (11 nov), el release va a un repo público nuevo, y se publica en Zenodo, que le da un DOI. *Code Availability* va a citar ese repo, su tag y su DOI cuando existan (Fase D);
> - el PDF desde el `_print` final (delamor).
>
> ---
>
> **Traza (el bloque de la v41, tal como estaba):**
>
> **v41 BORRADOR — Opus 5.5, 6 nov 2026, sobre la v40.2. Este bloque se retira antes de publicar.**
>
> **El pedido** (delamor, 6 nov): *"avanza con paper. estoy de acuerdo"*. Lleva lo del texto 25 (Code, 6 nov), y nada más.
>
> **Qué cambia respecto de la v40.2** (sólo números y la regla de empate; ningún signo cambió):
> - **§4.1.2: la regla de empate con ε** (P19 A). ε = 2·N·u·max_i Σ_j |W_ij|, la cota clásica del error de un producto escalar. El hueco está medido en las 16 W, y el paso del código coincide con el exacto en todos los estados. Lo de float64 queda fechado en `process/paso_de_float64_hasta_05nov2026/`. Se saca "denominator 12": el denominador medido va de 7 a 29 en las 16 W.
> - **§4.1.5:** la formulación de determinismo nombra el ε del código.
> - **§4.3.1, la cota por simetría:** κ entre 0,002 y 0,006 (antes 0,004–0,008); N_eff_0 exacto ≥ 2,013 (antes 2,025); el plug-in a 200 queda debajo de 2 en 4 de 14 (antes 3).
> - **§4.3.1, el párrafo fechado:** caso09 forzado pasa a −1,2 % a 200 y a 1.000 (antes −1,0 % y −1,5 %); el cambio de medida va de 0,9 % a 4,6 % (antes 1,1 %); el sesgo esperado de esa W es −0,5 % a 200. El −21,8 % no cambia.
> - **§6.5:** a menos de 0,01 del piso, 9 de 16 (antes 10).
> - **§6.9:** el driver `epsilon_del_empate_16W.py`.
> - **§6.10:** la suite del 6 nov (979 recolectados, 972 passed, 7 xfail); y la capa de abajo dice que una afirmación central sí dependía de ella, la del empate, y que ya se resolvió.
>
> **Fuentes:** `experiments/*_resultado.json` tal como quedaron después del texto 25; la BANDEJA, 6 nov.
>
> ---
>
> **Traza (el bloque de la v40.2, tal como estaba):**
>
> **v40.2 BORRADOR — Opus 5.5, 5 nov 2026, sobre la v40.1 de delamor. Este bloque se retira antes de publicar.**
>
> **El pedido** (delamor, 5 nov): *"en esta versión del PAPER v40.1 están mis agradecimientos para que acomodes"*; sobre el review de GPT: *"no tome como correcciones absolutas"*; y en el orden de los Acknowledgments: *"yo voy al final… el camino importa"*; *"experiencias es la palabra que busco, con sesgo de no sugerir experimentos en el marco del Dominio"*.
>
> **Qué cambia respecto de la v40.1:**
> - **Los Acknowledgments, con la voz de delamor:** pulidos (ortografía y gramática), con delamor al final de la lista y "experiences", como él lo eligió.
> - **Que los conteos "no convergen"** (GPT, P0) era falso como estaba escrito: en un espacio finito el conteo converge a |L|. Lo que vale es la velocidad. El conteo llega a |L| recién cuando se tocó la cuenca más chica (~1/m_mín corridas, sin cota sobre W). El plug-in cumple E[Σm̂²] = Σm² + (1 − Σm²)/n, sin dependencia de m_mín. Se reformula en el abstract, §1, §2, §4.3.1 (dos lugares), §8.4 y la tabla de §9.1. El título queda: "convergent" vale en ese sentido.
> - **El 0,6 % del abstract** (GPT, P0) queda condicionado (medida uniforme, 100.000, 8 sep, extracción v1), con el número bajo la medida de referencia al lado (−21,8 % a 200 y −7,0 % a 1.000; §4.3.1).
>
> - **El −21,8 % es de una sola semilla** (seed 0). La identidad del plug-in da el sesgo esperado: −20,1 %, −1,9 % y −0,6 % a 200. En la segunda W, el resto es dispersión entre semillas. Se dice en el abstract y en §4.3.1. Fuente: `experiments/validacion_bajo_la_medida_de_referencia_resultado.json`; es una cuenta, no una corrida.
>
> **Lo que no se toma del review:** P1, instrumento vs modelo, e IAP/LDD (ya están en §1, §8.5, §8.6 y AUTO-14); la bibliografía de basin stability/entropy (es trabajo nuevo y queda declarada como abierta); P2, la arquitectura y AUTO (es elección del autor).
>
> ---
>
> **Traza (el bloque de la v40, tal como estaba):**
>
> **v40 BORRADOR — Opus 5.5, 5 nov 2026, sobre la v39. Este bloque se retira antes de publicar.**
>
> **El pedido** (delamor, 5 nov): *"la ÚLTIMA acción antes del cierre de esta sesión… generar la versión del PAPER con su preprint de manera que pueda leerlo, y luego ir al draft cuando así lo perciba"*. Lleva sólo lo decidido el 4 y el 5 nov; no se abre nada más (delamor: *"no abrir lo que es casi no determinante"*).
>
> **Qué cambia** (21 líneas del cuerpo; el resto de la v39 queda igual):
> - **§4.1.6 pasa a la extracción v2,** que es la que implementan el código y los tests: el operador 5 con `min_df = 2` y el operador 7 por palabra completa y con NFC. La v1 queda fechada en un párrafo nuevo. La oración de §6.4 que decía que §4.1.6 declaraba la v1 se ajusta a esto.
> - **§4.3.1, la tabla de validación queda fechada** (8 sep, extracción v1, con W no congeladas que hoy no se pueden reconstruir). Se agrega lo medido el 4 nov sobre las W de hoy, bajo la medida de referencia (M1 de Kimi): el cambio de medida mueve N_eff entre 1,1 % y 4,6 %, y el muestreo a 200 se equivoca hasta en −21,8 %. La tabla no se toca.
> - **§4.3.1, Simpson al lado del plug-in,** desde el 5 nov (texto 24). El estimador operativo sigue siendo el plug-in (M2 de Kimi).
> - **§4.2.3, el segmento de calibrate** guarda todas las calibraciones, una por W, persistidas, y Monitor las lee como contexto.
> - **§6, la forma de correr la suite** es `python -m pytest tests`, en serie, en lugar de `tests/run_tests.sh`, que está sin trackear.
> - **§6.5, el colapso no es el piso.** Lo dice la curva exacta de las 16 W (texto 23): el colapso no es el mínimo de N_eff en ninguna, y 10 de 16 están a menos de 0,01 de su piso. Es la contraparte que Kimi pedía en M4, dicha desde el instrumento.
> - **§6.10, la capa de abajo, declarada** (delamor, 5 nov: *"un gap declarado no es un gap concedido"*), y la última corrida de la suite (5 nov: 965 passed, 0 failed).
>
> **Lo que no cambia, y por qué:**
> - **M5 de Kimi, el permiso del IAC:** no hay tal permiso. La fuente está declarada (delamor, 5 nov).
> - **P19 A, la tolerancia ε:** está decidida, pero todavía no está implementada. §4.1.2 sigue diciendo lo que el código hace hoy, en float64.
> - **`se_para`:** es un nombre del código. El paper habla de *separates*, y no hace falta tocarlo.
> - **El presente vertical:** se mide, no entra a nada, y el paper no lo necesita.
>
> **Para delamor — el único punto: los Acknowledgments, con tu voz.** El texto actual dice *"versions 28–33"* y *"verified all references"*, y no nombra a Code ni a Kimi. Borrador para que lo ajustes:
>
> > This work was developed in sustained interaction with AI systems, a condition described in §3.2. Claude Sonnet 4.6 (Anthropic), used through chat interfaces and through Claude Code, took part in the conceptual development, the implementation of the experimental code, the execution and analysis of experiments, and the drafting of earlier versions of this manuscript. Claude Opus 5 (Anthropic), through Claude Code, implemented and ran the verification drivers and the changes to the instrument reported from version 33 on. Claude Opus 5.5 (Anthropic) was used for editorial revision of versions 28–40, for reading the code against the declarations, and for re-verification of the bibliographic references. Versions 28, 29, 32 and 39 were reviewed by Kimi (Moonshot AI), an AI system of the same class as the devices of §7; several changes respond to its numbered items. The author has reviewed all content **[and verified all references — sólo si R9 se hace; si no: "and checked the references"]** and takes full responsibility for the manuscript, including any remaining errors. In accordance with arXiv policy, AI systems are not listed as authors.
>
> El `_print` lleva los Acknowledgments de la v39 hasta que los ajustes.
>
> ---
>
> **Traza (el bloque de la v39, tal como estaba):**
>
> **v39 BORRADOR — Opus 5.5, 2 nov 2026, sobre la v38 (que es la v36 con la §6 agregada y la numeración corrida). Este bloque se retira antes de publicar.**
>
> **El pedido** (delamor, 2 nov): *"armar una versión nueva del paper, que incluya una sección de la suite de tests… allí hay evidencia sobre lo que verifica, lo que hace el instrumento… la sección es el respaldo, NO de algo que el instrumento no hace, y no la historia del proyecto"*; *"no aporta NADA a la ciencia… declarar que en el repo de CKM se verificó que 2 + 2 no es cuatro"*. El método lo elige Opus, y puede parar a mitad de camino. Nadie se evalúa por el resultado.
>
> **Base: la v36.** Es el v33 entero más las evidencias de Code. delamor la leyó: *"es adecuada y respeta al modelo"*. Se usa el cuerpo de la v38 porque su renumeración se verificó en esta versión. Un script le sacó la §6, le restó uno a cada número de sección y comparó el resultado con la v36: es idéntico, salvo el outline. Las referencias a otros documentos (REG §8, §10) no las había tocado. Queda así cerrada la duda de la renumeración de la v38.
>
> **Qué cambia:**
> - **§6, rehecha de cero.** Ya no es un inventario por grupos de archivos con conteos. Ahora va por afirmación: cada párrafo dice algo que el instrumento hace, como lo declara §4, y el test que obliga al código a hacerlo. Para cada test dice qué fija, qué varía, cuál es su control y si puede fallar. Sale la lista de hallazgos de la §6.3 de la v38, que repetía §4 y metía la no-separación de las 14 W como hallazgo. Sale lo que era historia: *"fixed on 13 Oct"*, *"910 before attempt 5"*, *"the fixes measured in live runs"*. El caso de `calibrate` se escribe como condición, con su aritmética: separa si y sólo si N_eff(W) > N_eff(W_colapso), es decir, N_eff(W) > F(N) bajo la medida de referencia. Una calibración que no separa habla de esa W y de su productor, no del instrumento.
> - **§9.1, la fila de la separación** (*"0 of 14 W… 1 of 2 in attempt 5"*). Se le agrega la contraparte: la condición bajo la que separa (§6.5). Es la regla de delamor del 31 oct: *"o van los dos o no va ninguno"*. No se sacó nada de la fila.
> - El resto de la v38 queda igual.
>
> **Cómo se hizo (el sesgo, declarado):** Opus leyó enteros, con aserciones, fixtures y controles, los ocho archivos de tests que nombra la §6.1–§6.8, y el código que ejercitan cuando la afirmación dependía de él (`services/calibrate.py` entero, `sample_s0`, `node_probs`, `_has_opposition` y los defaults de `coco.py`). No releyó los drivers de la §6.9: sus resultados son los que la v36 ya traía, de los reportes de Code del 29 oct. No corrió nada. Los conteos de la suite (910 / 812 / 50) son los del 29 oct.
>
> **Para delamor: lo que apareció al leer, que no se tocó.**
> - **§4.1.6 declara la extracción v1, y el código y los tests implementan la v2, del 18 oct** (`docs/defs/DECLARACION_extraccion_W_v2.md`). El operador 7 en el paper es *"substring match, without NFC"*; el código usa palabra completa y NFC. El operador 5 no menciona `min_df`, y el código usa `min_df = 2`. Además, §4.3.2 dice *"with the current extraction (§4.1.6)"*. La §6.4 nueva fecha la diferencia; no corrige §4.1.6. ¿§4.1.6 pasa a la v2, o se declara como la de las mediciones anteriores?
> - **El docstring de `extremo_colapso`** (`services/calibrate.py`) dice que en el colapso *"N_eff → 1"*. Bajo la medida de referencia, el colapso tiene N_eff = F(N), y F(N) > 2 con N par. Un lector del docstring espera que `calibrate` separe casi siempre. Es un docstring que puede estar influyendo en lo que se lee de los vivos.
> - **Docstrings de tests que no dicen lo que su test hace.** El módulo de `test_declaracion_ejecutable.py` todavía dice que `but` dentro de `distribution` marca oposición, y su test de adentro dice lo contrario. `test_analizador_S0.py` habla de *"los tres textos que S1 arregla"*, y la lista tiene dos. No se tocaron: es la fricción del 2 nov, que no se emprolija.
> - **El test de Goles no fija la regla de desempate:** con entradas continuas no hay h = 0, y el W armado a mano da período 2 tanto si el nodo aislado conserva su estado como si lo invierte. Hoy la regla la mide sólo el driver de §4.1.2. ¿Hace falta un test?
> - **La cota de §4.3.1** vale para el muestreo `uniform`. El código tiene también `weighted` y `boltzmann`. La §6.9 lo declara.
>
> **Lo que esta versión no hizo:**
> - No leyó los otros 42 archivos de la suite ni los 34 de `iap_chatroom/tests/`.
> - No tocó los pendientes de la v36 y la v37: la relectura de §4.2.2, §4.2.3 descrita desde docstrings, y los dos niveles de la metodología.
> - El review frío espera.
>
> ---
>
> **Traza (el bloque de la v38, tal como estaba):**
>
> **v38 BORRADOR — Opus 5.5, 31 oct 2026, sobre la v36. Este bloque se retira antes de publicar.**
>
> **El pedido** (delamor, 31 oct): *"armás la versión 36 del paper print, le metés la sección que te pedí. Se llama sección 6… no hay tiempo para esto… nada que verificar, escribís la sección que ya escribiste, en inglés… revisar las referencias internas cuando cambies la numeración… v38 por favor"*. delamor firma el paper y asume la responsabilidad: *"te eximo de toda responsabilidad para esta tarea"*.
>
> **Qué cambia:**
> - **§6 nueva, "Formal Testing Suite":** el texto de la sección V de la v37, con sus dos agregados (*"Where calibrate separates"*, y que las W de los hallazgos vienen de los vivos).
> - **Renumeración:** la serie IAP pasa a §7, Discussion a §8, Conclusions a §9 y References a §10. El outline también.
> - **Referencias internas:** cada "§N" del cuerpo con N de 6 a 9 suma uno (también en la §6 nueva y en el Apéndice A). No se tocan las referencias a secciones de otros documentos (DEFS, REGs, CRITERIOS, versiones).
> - El resto de la v36 queda igual.
>
> **Declarado, sin verificar en esta versión:** el inventario de §6.1 se armó con grep (nombres, primera línea de los docstrings, conteos), no leyendo los tests; los conteos de la suite son los que reportó Code el 29 oct. Pendientes de la v37: la relectura de §4.2.2 (`docs/opus/RELECTURA_4_2_2_v36_31oct2026.md`), §4.2.3 descrita desde docstrings, los dos niveles de la metodología.
>
> ---
>
> **Traza (el bloque de la v36, tal como estaba):**
>

> **v36 BORRADOR — Opus 5.5, 31 oct 2026, sobre el v33 (29 oct). Sólo agrega: no saca ni corrige nada del v33. El v33 queda intacto como traza. Este bloque se retira antes de publicar.**
>
> **El pedido y sus reglas** (delamor, 31 oct):
> - la última versión válida y revisada es el **v32**, con el review de Kimi del v32 (`KIMI_REVIEW_REPORT_PAPER_v32`);
> - la última válida, sin revisar, es el **v33**;
> - *"no podés sacar ni corregir nada, sólo agregar lo que falte"*;
> - *"no podés contradecir la versión 33, sólo agregar las evidencias"*: las de lo que Code ejecutó del pedido de NECESIDADES del v33 (textos 20 y 21), los intentos 4 y 5, y la observación de Opus sobre el REG del intento 5;
> - *"si las evidencias de los reportes de Code no son evidencias, no podés corregirlas en base a lo que leas hoy… no tenés el contexto requerido para tachar o sacar cosas"*;
> - la carpeta `contexto_claude` es de sólo lectura; el repo no se usa (*"si necesitás algo del repo me lo pedís"*); la versión siguiente es la **v36**.
> **Cómo se hizo:** sobre la copia del v33 de `contexto_claude`, leída sin modificarla, en el espacio de trabajo de Opus. Las evidencias son las de los reportes de Code del 29 oct (BANDEJA, 22:47–23:42 UTC), tal como Code las reportó, más el log del intento 5, que Opus leyó el 30 oct. Las rutas citadas en el cuerpo son las del repo, donde están esos archivos; Opus no las volvió a abrir para esta versión. Un script verificó que el cuerpo del v33 quedó entero y en orden: la v36 es el v33 más inserciones.
>
> **Lo que se agrega:**
> - **Abstract:** una oración, la cota.
> - **§4.1.2, al final de GOLES:** cómo evalúa el empate el código, en float64 (texto 20, punto 1).
> - **§4.2.2, al final:** las tres clases de pares sobre la órbita, qué entra a `Δ_r_pares` (decisión del 8 oct) y la torsión medida (texto 20, punto 4).
> - **§4.3.1:** la cota por la simetría σ ↔ −σ, con su condición, la búsqueda exhaustiva y la paridad (texto 20, punto 2).
> - **§4.3.2, antes de "Declaration":** el CP-E reproducido en `0e042ac` y medido con la extracción de hoy (texto 20, punto 3).
> - **§6.3:** la fila del intento 5 y una línea debajo de la tabla.
> - **§6.4, al final de la serie 2:** los márgenes exactos de las 14 W (texto 20, punto 1) y el intento 5 con sus dos calibraciones (texto 21 y el log).
> - **§8.1:** dos filas.
> - **Apéndice A:** AUTO-15.
>
> **Qué del review de Kimi del v32 toca cada evidencia** (sin responder más allá de lo medido):
> - M1, punto (3): las cifras de §4.3.2 se reprodujeron desde `0e042ac` con el driver sin cambios.
> - M4: el margen exacto por enumeración.
> - Pregunta 2, la dependencia de la seed: el margen exacto no depende de la seed.
> - M5: el intento 5, con Σ Δ_r = 0.
>
> **Lo que no se agrega, porque corregiría o contradiría al v33** (queda acá, para quien decida; Opus no tiene el contexto para tacharlo):
> - el ±1–5 % de §4.3.1, §6.2 y §7.4, leído por Opus en `REG_seleccion_nodos_desempate_v1` §8;
> - *"relaxation expelled"* (§3.5);
> - *"at the midpoint of the jump"* (§6.4);
> - el encabezado de §6 (*"attempts 1–4"*) y §8.2 (*"attempts 2–4"*);
> - AUTO-9 y AUTO-13.
>
> **La observación sobre el REG del intento 5:** el borrador del REG dice que la W `6c16bb08` *"nunca se calibró"* y cuenta una sola calibración. El panel de la última evaluación, en el log, trae la segunda, `calibrado`. Lo que hizo Opus: §6.4 cita el log para esa calibración. No se corrige el REG, que es de Code; el texto 22 se lo pide y todavía no corrió.
>
> **Pendientes (no van al `_print`):** los del v33 que siguen abiertos, más:
> - el empate: lo decidido por delamor (que el código cumpla la regla, y que el paper lo declare) cambia §4.1.2 cuando Code lo implemente, y se recalculan §4.3.1 y §6.4;
> - el REG del intento 5 corregido;
> - §5.2 con la extracción de hoy.
>
> **Lo que esta versión no hizo:** no re-verificó el v33; no corrió nada. Redacción de Opus = el `g` de esta versión.
>
> ---
>
> **Traza (el bloque del v33, tal como estaba):**
>
> **v33 BORRADOR — Opus 5.5, 29 oct 2026, sobre v32 (22 oct). El v32 queda intacto como traza. Este bloque se retira antes de publicar. El `_print` sale de este archivo sin el bloque, cuando lleguen los respaldos de *Pendientes*.**
>
> **Fuentes:** `docs/opus/PLAN_v33_28oct2026.md` (§1 y el agregado del 29 oct, §6); el barrido (`docs/opus/BARRIDO_v33_29oct2026.md`) y su verificación contra el plan (`docs/opus/VERIF_PLAN_v33_contra_mapa_29oct2026.md`); `docs/opus/CONSIDERACIONES_v33_24oct2026.md` (M2, M3); los REGs del intento 3 y del 4, `REG_calibrate_no_corre_en_el_build_v1` y `REG_ckm_W_fourforums_v8n_2026-10-23`; los reportes de Code del 28 oct en la BANDEJA (14.1, 14.2); el código donde se nombra. Hecho en la sesión del barrido. No es una decisión: delamor había entendido que se hacía así, y lo nombra como sesgo de inferencia (*"parece más sesgo de inferencia"*).
>
> **Qué cambia:**
> - **Premisas, sólo en W dinámica** (delamor, 26 oct). §4.1.5 pasa a *Formulations and Declarations*: el determinismo es una formulación; el productor y la medida de referencia son declaraciones; F1, F3 y F4 sin "(formerly Pn)". "Fixed by premise" → "verified" en el abstract, §1 y §8.1; en §2.3, "decided by the snapshot"; en §4.1 y §4.1.2, "premise" → "formulation".
> - **La medida de referencia es la del código** (delamor, 28 oct): la banda [0,3; 0,7] de `sample_s0`. La enumeración de §4.3.1 queda declarada bajo el hipercubo, con el tamaño de la diferencia (R0: 2,612244 contra 2,947019 en N = 20).
> - **"What jumps is its measurement"** (delamor, 23 oct; DEFS v20), con la tensión declarada, en §4.2 y §4.2.4. Sale *"[Propuesta — decide delamor.]"*.
> - **COCO no regula el campo** (delamor, 29 oct): regula su propia representación (`Δ_r_compresiones`). Corregido en §1, el título de §4.2.1, §4.2.1, §4.2.3, §7.4, §7.5 y §8.3. Opus había escrito además *"no part of the instrument regulates the field it represents"*: salió (A1) porque viene del doc X, que es candidata y no está en las DEFS.
> - **La vara de COCO** (§4.2.1): `Threshold` con `MEASURED` o `DECLARED` y su causa; nunca la de otra W; la primera W también pasa por `calibrate`.
> - **La Config** (§4.2.3), corregida contra `services/ckm_landscape_config.py`. **Los β** (M3): un párrafo nuevo en §4.2.3; sale el párrafo de β_collective de §4.2.1.
> - **§4.3.1:** tres instancias de D_ckm (Monitor, COCO y la de `calibrate`); **"D_ckm^calibrate" confirmada por delamor (29 oct), con W_Monitor, W_COCO y W_calibrate en lugar de "la copia de W" (*"o similar"*); las DEFS se actualizan igual**. El baseline de COCO con su fuente (DECISIONES_opus, 8 oct). El n_runs del default (200) y el de cada número. El sesgo del plug-in, medido (14.1), con Simpson (1949) como referencia. "La masa de cuenca es una medición, no la única." Sale *"N_eff ∈ [1, |L|]; N_eff = 1 is total collapse"* y *"approaches 1"*.
> - **§4.3.2:** la frase de M2 en lugar de *"3 to 34 times"*. Sale *"moves N_eff by 66% in A24 (15.52 → 5.27)"* (R2, *Pendientes*).
> - **§5:** P2, P5, P6 y P7 salen como predicciones (*"esperan condiciones"*, delamor). Queda la medición del signo por marcadores, sin la predicción. Entra fourforums v8i–v8n (delamor: *"si sostiene algo se quedan"*). Sale el párrafo de CreateDebate: sólo sostenía P7. §5.3 reescrita.
> - **§6:** el intento 4 en la tabla y en §6.2; el intento 3 con su REG. El criterio estructural de rebuild, leído en el código (R6: `should_rebuild`, n = 3). La primera W sin calibrar en los intentos 2 y 3 (`REG_calibrate_no_corre_en_el_build_v1`). §6.4 reescrito: el piso exacto del colapso, el IC del margen y la frase con sus condiciones (delamor: *"la separación registrada en tales casos y tales condiciones declarados quedó dentro del ruido"*). §6.5: el intento 4 y la salida de B.
> - **§7.6 vuelve** (delamor, 29 oct: *"SI ENTRA"*; 23 oct: *"representación del conocimiento y medir el campo son perspectivas de lo mismo… si va"*). Es el texto del v28 con tres cambios: (1) sale el párrafo *"CKM was constructed between 2023 and 2026… not questioned"* y la frase *"That displacement is not an advance on KR…"*, que dependen de la revisión de literatura (*Pendientes*); (2) entra la frase de delamor del 23 oct; (3) *"attractors, coercivity, and thermal behavior under interaction"* → *"attractors and basin masses that respond to interaction"*: la coercividad no se mide en este paper y ningún β actúa (§4.2.3). Las citas, con forma de referencia.
> - **AUTO-5 vuelve.** Lo encontró el barrido: estaba en §7.6 del v28 y se fue con ella en v29. Por eso el v32 decía que *"no existe"*.
> - **§8:** la tabla de §8.1 sin P2 ni P5–P7, con dos filas de medición. §8.2, con la Config, la primera W calibrada y los tres D_ckm. §8.3: el hueco de representación como forma (círculo que no cierra, hélice), no medido. §8.5: sale lo que arrastraban P5–P7; entra *Beyond this paper*.
> - **IAC v2:** se obtiene de https://nlds.engineering.ucsc.edu/iac2/. Sale el permiso pendiente del cuerpo.
> - **Referencias:** entran Simpson (1949), Quillian (1968), Minsky (1974), Levesque & Brachman (1987) y Smith (1985). Las marcas `[VERIFY]` y `*[v28]*` / `*[v29]*` salen del cuerpo y pasan a *Pendientes*.
> - **Apéndice A:** AUTO-13 y AUTO-14, de esta escritura.
>
> **Lo que esta versión no hizo:**
> - No leyó las DEFS v20 enteras; leyó lo que cada cambio nombraba (A1).
> - No re-verificó el resto del v32 pasaje por pasaje.
> - La tabla de D_ckm de §6.4 sigue sin el intento 4.
> - No tocó *"layer"* de §8.2. El plan pedía *"partes con límites de import, no capas"*, y en §4.2.3 la palabra no aparece.
> - Redacción de Opus = el `g` de esta versión.
>
> **Pendientes (no van al `_print`):**
> - **R1** (texto 18, punto 1): el margen de las 14 W contra el F exacto, con N_eff0 por enumeración. Hasta que llegue, §6.4 no dice el signo del margen del intento 3 contra F.
> - **R2:** el *"15.52 → 5.27"* del v32 contra el CP-E (`0e042ac`). Si 5.27 es correcto para A24, la frase vuelve a §4.3.2.
> - **R3:** N_eff ≥ 2 para toda W por la simetría σ ↔ −σ (salvo órbitas autosimétricas dominantes). Si se sostiene, una línea en el abstract y una fila en §8.1. El REG de fourforums v8n ya lo usa como aritmética (*"relax(−σ) = −relax(σ): las órbitas vienen en pares ±"*).
> - **R4:** con qué n_runs, seed y medida se midió cada número de §4.3.1–4.3.2 y §6.4. Están dichos los de §4.3.2 (1000), la enumeración (100.000), el intento 3 (200) y el 4 (1000). Falta el ±1–5 % (`REG_seleccion_nodos_desempate_v1` §8).
> - **R5:** el baseline de Monitor. Opus no encontró una decisión registrada en `docs/tasks/DECISIONES_opus.md`; el cuerpo lo dice tal como está en el código.
> - **fourforums:** qué son O1–O7 del productor, y las aristas de la W (297 −, 75 +, 11 en 0): Opus no verificó que sean las de la componente de N = 146. El cuerpo dice sólo N = 146 y L3.
> - **§7.6:** la revisión de literatura de KR 2023–2026. Con ella puede volver el párrafo que salió.
> - **Si la validación por enumeración se repite bajo la banda.**
> - **La definición de separación** (candidata, §12 de las DEFS v20), si no se registra antes.
> - **Referencias a verificar:** Harary (1953), Seidman (1983), Toulouse (1977), Maslov & Sneppen (2002), Phipson & Smyth (2010), Bird et al. (2009), Nothman et al. (2018), Pedregosa et al. (2011), Salton & Buckley (1988), Salton et al. (1975), Spärck Jones (1972), UAX #15, Walker et al. (2012, páginas), y las nuevas: Simpson (1949), Quillian (1968), Minsky (1974), Levesque & Brachman (1987), Smith (1985).
> - **El release:** tag, commit, DOI y fecha (Code Availability y el encabezado).
>
> **Retirado (no va al `_print`):**
> - Las premisas de W estática (§4.1.5 del v32) y *"(formerly P1/P3/P4)"*.
> - El párrafo de P2 (§4.1.5) y las predicciones P2, P5, P6 y P7 (§5.2), con lo que arrastraban en §5.3, el abstract, §8.1 y §8.5 (*"P5–P7 under dynamic W"*).
> - El párrafo de CreateDebate (§5.1).
> - El párrafo de β_collective de §4.2.1 (pasa, reescrito, a §4.2.3).
> - *"[Propuesta — decide delamor.]"* de §4.2.4.
> - *"[Permiso de uso pedido — pendiente]"* del IAC v2.
> - *"register in draft"* del intento 3.
> - La nota en castellano de §7.6, reemplazada por la sección.
> - *"AUTO-5 does not exist in the inherited numbering"*.
>
> ---
>
> **Traza (los bloques del v32 al v29, tal como estaban):**
>
> **v32 BORRADOR — Opus 5.5, 22 oct 2026, sobre v31. El v31 queda intacto como traza. Este bloque se retira antes de publicar.**
>
> **Viene del review del v31** (`docs/opus/REVIEW_PAPER_v31_2026-10-22.md`; skill `cold-referee`; el subagente frío no corrió —error de la API— y revisó la instancia de la conversación, que no escribió el v31: declarado en el informe). Opus (A3): no defiende; verificó en código y REG los puntos que dependían de la implementación.
>
> **Correcciones de fondo:**
> - **1.1 / 1.6 / 4.7 — la definición de las dos instancias estaba mal en el v31.** Leído en `services/coco.py` (`observe`, `fijar_baseline`) y `services/monitor_service.py` (`_D_ckm`): las dos miden el estado actual sobre W + un Δ acumulado — Monitor sobre `W + Δ_r_pares`, COCO sobre `W + Δ_r_compresiones` (su copia de los incrementos de Monitor, comprimida cuando dispara). Lo distinto es el **baseline**. La compresión **sí** entra en la cantidad que dispara a COCO. Con 0 disparos, los dos Δ son iguales y la diferencia viene sólo del baseline.
> - **2.1 — los 4 W del intento 3:** rebuilds a 33, 43 y 53 textos (`docs/REG_borrador_serie2_caso0_intento3.md`); el rebuild es por volumen **o por criterio estructural**, y uno fue estructural.
> - **2.2 — "the 0 firings belong to the uncalibrated default":** retirada como atribución; queda la aritmética.
> - **3.1 — §3.9 afirmaba que el paper se revisó entero con la regla:** corregido a lo que se hizo.
> - 1.4 muestreo declarado como no establecido; 1.2, 1.5 Δ_r con nombre; 1.3 borde N_eff0 ≤ 1; 2.3 λ, frac_rec, zonas definidos; 2.4–2.8 fuentes, premisa, variables de la serie 2; 3.3 M.M.; 4.1–4.11 y 5.1, 5.3, 5.6 ajustados.
> - **No tocado, declarado:** 5.2 (A24 15.52 → 5.27, posible error de copia; **a verificar contra el CP-E**, `0e042ac`); 5.4, 5.5, 5.7 (notas editoriales del borrador), 5.8; 4.6 (dos β: no verificado).
>
> **v31 BORRADOR — Opus 5.5, 22 oct 2026, sobre v30 (22 oct). El v30 queda intacto como traza. Este bloque se retira antes de publicar.**
>
> **Viene del primer review externo del v30** (delamor, 22 oct): *"2 D_ckm conteos vs masa de cuencas; 2 D_ckm Monitor vs COCO — ¿de cuál de los 4 D_ckm hablamos en cada momento?"* — BABEL. Y de lo que delamor fijó: *el único instante es el ahora; el único instrumento CKM es el actual; el único COCO es ponderación endógena, calibración dinámica, regulador por compresión de Δ_r_compresiones; el único Monitor es singleton; HAY DOS D_ckm, NO SON LO MISMO.*
>
> **Qué cambia:**
> - **Un solo D_ckm, el actual** (masa de cuencas, `landscape_engine.d_ckm`), y **dos instancias con nombre**: **D_ckm^Monitor** y **D_ckm^COCO** (§4.3.1). La forma por conteos sale como D_ckm: donde la serie 1 la usó, se nombra como *la distancia por conteos de entonces*. Notación de Opus, descriptiva (sólo dice de quién es el baseline): **decide delamor**.
> - §4.2.1 y §4.2.3: COCO y Monitor con la definición de delamor. §8.2 y §8.3: dos rastros más de la ausencia (*"operation on the live IAP channel is pending"*, *"COCO triggers on D_ckm computed from attractor counts"*) actualizados al código.
> - §6.1: **free will — ODA continuo**, no disparado por eventos, mensajes ni ticks.
> - §6: **dos series de testing en vivo**; §6.4 pasa a ***Selected Testing Findings*** con la selección de delamor: serie 1 — el silencio; serie 2 — la foto en movimiento, y COCO con calibración dinámica en vivo. Salen de §6.4 sentinel leak, la negativa de TinkerBellucio, el D_ckm −7.5 y trace_ip (siguen en la tabla de §6.3).
> - §3.9 nuevo: la regla CKM TRUST, los Principios de equilibrio y AWARENESS. Metodología: §3.1–3.6 y `docs/opus/METODOLOGIA_TRUST_v1.md`. Teoría: §4.
> - Apéndice A: AUTO-7 a AUTO-10, de esta escritura. **AUTO-5 no existe** en la numeración heredada (salta de 4 a 6): se declara, no se rellena.
>
> **Lo que esta versión no hizo:** no re-verificó el resto pasaje por pasaje; no tocó las referencias. Los números de la serie 2 vienen de `registers/REG_iap_serie2_caso0_intento2_v1.md` y del **borrador** `docs/REG_borrador_serie2_caso0_intento3.md` (no aprobado aún). Redacción de Opus = el `g` de esta versión. **Vuelve al review.**
>
> **v30 BORRADOR — Opus 5.5, 22 oct 2026, sobre v29 (15 oct). El v29 queda intacto como traza. Este bloque se retira antes de publicar.**
>
> **Qué cambia:** se retira, **sin reemplazo**, la frase heredada *"COCO was never connected to the live IAP channel"* en sus **cuatro** lugares del v29 (§3.7 l.144, §4.2.1 l.266 —β_collective, dentro de un corchete—, §4.2 l.281, gaps l.668; el de l.266 se le había escapado a Opus el 21 oct, cuando contó tres) — decisión de delamor, 21 oct (`docs/opus/decisiones_en_el_acto.md`): era la única ausencia nombrada del camino vivo y describía testing, no el modelo. En l.281 sale también *"Exercised only in test drivers"*, que formaba la misma cláusula. Nada se agrega en su lugar.
>
> **Lo que esta versión no hizo (alcance apretado, delamor 22 oct):** no re-verificó el resto del v29 pasaje por pasaje contra fuente primaria. **Rastros listados, sin tocar** (para el review): (1) §8, *"What remains open is corpus volume sufficient to exit the accumulate phase and reach the evaluate phase under live conditions"* — en el intento 2 (21 oct) el corpus salió de acumulación (80 textos, 6 W); (2) la tabla de casos IAP termina en la serie 1; (3) §3.7 *"in none of the 253 documented panels"* salió con la frase. Lente: `docs/opus/METODOLOGIA_TRUST_v1.md`. Redacción de Opus = el `g` de esta versión.
>
> **v29 BORRADOR — Opus 5.5, 15 oct 2026, sobre v28 (10 oct). Para que delamor lo lea con calma. Nada entra sin su confirmación. Este bloque se retira antes de publicar.**
>
> **Qué cambia (cada punto es propuesta):**
> - **Título y abstract** alrededor del estimador N_eff (review M2). El título "Landscape Driven Devices" pasa a §7.5 como framing propuesto.
> - **CKM no extrae ni tokeniza; la extracción se declara** (delamor, 14 oct). Nueva §4.1.6 con los ocho operadores (`docs/defs/DECLARACION_extraccion_W_v1.md`). CKM interpreta dinámica, no significado.
> - **P1, P3, P4 pasan a propiedades formales** del modelo estático (§4.1.5); P2 queda como no medible a esta escala (M1).
> - **Estabilidad declarada como rango con dependencias** (§4.3.2, CP-E).
> - **§5 reescrita con lo que salió del CP-M y de la lectura de los pipelines de fourforums (14–15 oct):** el signo por marcadores no se separa del nulo; P5 deja de figurar como verificado; P6 corrió sobre una W de 2 nodos con el par negativo impuesto; P7 sin "genuine structural tension" y con nulo pendiente.
> - **β_collective** baja a una cláusula (M3). **Gatekeeper** a una oración (M8). **§7.6 sale** (M5, opción a). **Aiyappa**: un párrafo sobre lo que el snapshot no tiene (M9). Secciones de Premisas con contenido (M6). Marcas [v28] retiradas.
>
> **A verificar antes de publicar (no lo verifiqué en esta versión):**
> 1. De qué corrida y qué W sale el "P5 verificado, N = 32" de v28. No lo encontré en los pipelines leídos.
> 2. Origen de 2,18× y 3,05× (P6), de 455× / 296× y del 89 % (P7), y de las constantes `CD_BASELINE` de CreateDebate.
> 3. Las cifras de §4.3.2 y §5.2 están copiadas de los REPORTES del CP-E y CP-M en la BANDEJA (leídos en la PC). Conviene una segunda mirada a la tabla de §4.3.2.
> 4. La descripción de Aiyappa et al. en §2.3 (de memoria).
> 5. Si el dump es IAC 2.0 o v1 (delamor dijo v1; el archivo tiene el esquema SQL de 2.0). Permiso de uso: pedido pendiente.
> 6. Las tres referencias [VERIFY] y las nuevas (Walker 2012, Maslov–Sneppen 2002).

**Pablo E. Gadano**  
*gadanin.delamor*  
Independent researcher  
*Preprint*

---

## Abstract

The Cohesive Knowledge Model (CKM) is an instrument for measuring the geometry of a co-occurrence landscape. Given a signed, symmetric weight matrix W over N nodes, it relaxes a Hopfield network from sampled initial states and reports how the state space distributes over the attractors reached. Its contribution is **N_eff = 1/Σm_i²**, the inverse Simpson index over basin masses, as a convergent estimator of landscape diversity. On a finite state space attractor counts also converge, but only once the smallest basin has been sampled, and no bound over W controls when that happens; the error of N_eff is set by the basin masses, and rare basins enter it only as m². Against exact enumeration of all 2²⁰ states in three N = 20 corpora, under the uniform measure on {−1,+1}^N with 100,000 sampled states (8 Sep 2026, extraction v1), orbit counts err by up to 28% (91% at a budget of 1,000) and N_eff by at most 0.6%. Under the instrument's reference measure, on current corpora and with a single seed, N_eff errs by up to −21.8% at its default budget of 200 runs and by up to −7.0% at 1,000. Part of that error is the estimator's bias, known in closed form to first order (§4.3.1); the rest is not explained by that bias, and the dispersion across seeds was not measured for these W.

CKM does not extract nodes, does not tokenize, and does not interpret meaning: it measures dynamics on the W it is given. The producer of W — here, a text pipeline — is declared with every claim. Normalization, tokenization, selection, presence and sign are stated as operators with their parameters, and the code is held to implement what the paper declares. Stability is stated as a range with its dependencies. Under the instrument's sampling measure the map σ ↦ −σ pairs orbits of equal basin mass, so N_eff ≥ 2 whenever self-conjugate orbits (O = −O) hold at most 2/3 of the mass; the bound is tight. On small text corpora (7–24 texts) the estimator converges across seeds, while the landscape is highly sensitive to extraction parameters and to the addition of a single text.

The sign of W is the weakest input. A permutation null that assigns the opposition label to random texts does not separate the real marking from chance in any of three corpora. Reading negative weights as opposition is therefore not supported on these corpora, and claims that rest on the sign are stated as holding under the declared procedure only. Three formulations of the static model are verified on non-negative snapshots. Live multi-agent runs (the IAP series) are reported as tests of the instrument, not as findings about the field.


## Outline

```
1. Introduction
2. Related Work
3. Research Conditions
4. Formal Model
5. Empirical Validation
6. Formal Testing Suite
7. IAP Testing Series (live)
8. Discussion
9. Conclusions and Future Work
10. References
Appendix A. Writing Trace
Appendix B. Glossary
```

---
## 1. Introduction

Multi-agent AI systems are increasingly deployed in configurations where several devices interact over a shared channel — producing text, making decisions, building on each other’s outputs. Evaluating whether this interaction constitutes genuine coordination or parallel activity requires measuring something most existing approaches do not capture: the structural field that emerges from interaction itself.

Most existing approaches measure what individual agents produce or whether their outputs agree. Neither captures the geometry of co-dependencies, directional flows, and attractor states that characterize the shared knowledge state of the group at a given moment.

This paper presents the Cohesive Knowledge Model (CKM), a formal instrument for measuring structural properties of semantic fields in multi-agent interaction. CKM does not interpret semantic content. It measures the geometry of the co-occurrence landscape and how that geometry changes under interaction.

**The central contribution** is N_eff = 1/Σm_i² — the inverse Simpson diversity index [Hill, 1973] over basin mass distributions of a Hopfield landscape — as a convergent estimator of landscape diversity. The path to this estimator required establishing that count-based estimators (attractor counts and the count-based distance) do not converge at any rate the instrument controls: on a finite state space the count reaches the number of attractors only once the smallest basin has been sampled. That dependence on the rarest basin is not a failed metric: it is the diagnostic.

**A condition, stated as part of the contribution.** CKM measures the W it receives. What W contains is decided earlier, by whoever produces it: which strings become nodes, what counts as co-presence, where a weight becomes negative. In this paper the producer is a text pipeline, and it is declared operator by operator (§4.1.6). The dependence of every result on that producer is not removed. It is written into the claim.

**What the paper does and does not establish.** The estimator is validated against exact enumeration (§4.3). Its stability on the corpora available is measured and declared as a range (§4.3.2). Three formulations of the static model are verified on non-negative snapshots (§4.1.5). The empirical claims that depend on the sign of W are tested against a permutation null and are not supported on the corpora used (§5). β_collective, an endogenous thermal parameter computed by COCO, is implemented as an observation and is not evaluated here (§4.2.3). Two live testing series of the instrument are reported in §7: series 1 (frozen) and series 2. Knowledge representation, the frame in which CKM was conceived, is discussed in §8.6. Their findings are reported as observations, without causal attribution.

---

## 2. Related Work

### 2.1 Multi-Agent Evaluation

Most existing frameworks for evaluating multi-agent AI systems operate at the level of individual agent behavior: task completion rates, response latency, output volume [Zhu et al., 2025]. A second class measures semantic agreement between agents — cosine similarity between outputs, embedding-space distance, topic overlap [Zhu et al., 2025]. Neither class measures the structural field that emerges from interaction: the pattern of co-dependencies that characterizes the shared knowledge state of the group.

CKM does not replace behavioral or agreement metrics. It measures something orthogonal to both.

### 2.2 Knowledge Representation and Signed Weights

Knowledge graphs typically represent relations as positive-weight edges encoding similarity, co-occurrence, or inferential support [Speer et al., 2017; Hogan et al., 2021]. Negative weights, when they appear, are introduced through explicit annotation or post-hoc linguistic processing. They are not, generally, derived from the structural pattern of the corpus as a whole.

In CKM the sign of W is an input. It is supplied by the producer of W and declared with it (§4.1.6). In the text producer used here, a text containing an opposition marker contributes negatively to every pair it contains. Whether that sign carries opposition is an empirical question this paper tests and does not settle (§5).

### 2.3 Hopfield Networks and Attractor Structure

The Hopfield network [Hopfield, 1982] provides the energy formalism CKM uses for relaxation and attractor analysis. Modern extensions [Ramsauer et al., 2021] increase storage capacity but preserve the core attractor geometry. CKM uses this formalism as a relaxation tool, not as a pattern-retrieval mechanism. In early experiments with Hebbian weights [Hebb, 1949] (N = 16), incorporating the directional asymmetry directly into the weights (W + Δ/2) reduced pattern recovery from 0.78 (symmetric W) to 0.02: without symmetric weights there is no Lyapunov function. *[Working Report v11, §14.6.]* CKM does not use Hebbian pattern storage: W encodes corpus co-occurrence, and its attractors are minima of a frustrated energy landscape, not stored patterns. What these frameworks do not address is the distribution of basin masses — how much of the state space falls into each attractor — as a convergent diversity estimator.

Count-based estimators of attractor diversity suffer from coupon-collector bias: the count grows monotonically with sampling and reaches the number of attractors only once the smallest basin has been sampled. Basin masses converge at a rate that rare basins do not control. N_eff = 1/Σm_i² — the inverse Simpson index over basin mass distributions — is the estimator with that property, which count-based approaches cannot provide.

The closest published work to CKM's base architecture is Aiyappa, Flammini and Ahn [Aiyappa et al., 2024], who model contagion dynamics over weighted belief networks using Hopfield-like energy minimization with all-positive weights. That work maps closely to W_base (W_pos): co-occurrence weights, Hopfield relaxation, attractor analysis. CKM differs from it in two respects. W may carry negative weights (W_mixta), supplied by a declared sign procedure (§4.1.6). And CKM relaxes a fixed W, whereas Aiyappa et al. evolve beliefs under update dynamics. Aiyappa et al. report multistability, resistance to reversal and an optimal modularity. On a non-negative snapshot, the corresponding properties of CKM are decided by the snapshot (§4.1.5). This is information about the snapshot formalism: the closest prior work's phenomena arise from dynamics the snapshot does not have, and CKM does not claim to reproduce them.

### 2.4 Diversity Estimation in Dynamical Systems

The inverse Simpson index is established in ecology as a measure of effective species richness [Hill, 1973]. Estimating basin volumes by sampling initial conditions is an established tool for multistable dynamical systems — basin stability [Menck et al., 2013] — and entropy over basin volumes has been proposed as a measure of uncertainty in dynamical systems [Daza et al., 2016]. CKM applies this family of measures to Hopfield landscapes built from semantic co-occurrence fields. The connection is structural: basin masses in a Hopfield landscape are analogous to species abundances in an ecosystem. N_eff is the number of equally-abundant basins that would produce the observed concentration. When q = 2, the Hill number equals the inverse Simpson concentration — the effective number of dominant attractors in the landscape.

### 2.5 Criticality and Landscape Geometry

Self-organized criticality [Bak, Tang & Wiesenfeld, 1987] predicts power-law distributions at critical points. Extended criticality — a finite region of parameter space with critical-like behavior — has been reported in neuronal network dynamics [Beggs & Plenz, 2003; Moretti & Muñoz, 2013] and in certain spin-glass models [Pázmándi et al., 1999]. CKM observes extended critical-like behavior at N = 32; it was recorded in earlier working reports, is not re-examined in this version, and remains uninterpreted across domains.

### 2.6 Stance Detection in Adversarial Debate Corpora

Stance detection in adversarial debate corpora is typically framed as a supervised classification task [Mohammad et al., 2016]. The state of the art includes transformer-based models fine-tuned on stance datasets [Ghosh et al., 2019; Kawintiranon & Singh, 2021]. CKM does not classify stance. In the debate corpus used here (§5.1), stance labels come from crowd annotation distributed with the corpus. Where they are used, they are an input to W, not an output of CKM.

---

## 3. Research Conditions

### 3.1 Inductive Methodology

CKM was developed inductively. Formal results emerged from experiments; formalization followed when experiments required it. The consistent order: conceptual clarity first, then formalization, then verification. Properties of the model were not derived from first principles — they were observed, formalized, and where possible verified independently.

### 3.2 Conversation as Laboratory

The corpus from which CKM was developed was produced through multi-device interaction — the same mechanism CKM is designed to measure. The conversation traces are not documentation of the process: they are the process. The working reports (v1–v31) are simultaneously the record of the research and the raw material of the experiments. The term-map, co-occurrence matrices, and W construction are derived directly from that corpus.

This is a condition, not a claim about the methodology’s validity. It means CKM’s development occurred inside the field it studies. The instrument was not external to what it measured.

### 3.3 Convergence by Independence

The strongest verification in this work is exact enumeration: the sampled estimator checked against all 2^N states it samples from (§4.3.1). Separately, the work converges with independent findings — Hill (1973) on effective diversity numbers, Thirumalaiswamy et al. (2025) on landscape-driven dynamics in physical systems. These connections were not designed. They were recognized after the fact. A convergence is not a verification in the sense of §3.8: nothing was confirmed experimentally by it. Hill's index was then adopted as the definition of N_eff (§4.3.1), so from that point it is no longer independent of it. That is the methodological signature: convergence by independence, not by alignment.

### 3.4 Trace as Constitutive of Knowledge

The AWARENESS protocol and the M.M. rule (*mentiris morieris*, §3.9) are not behavioral norms imposed on the process. They are epistemological conditions. Knowledge without an inference trace is not practically opaque — it is structurally opaque. This applies to the instrument itself: claims in this paper are traced to their source; where the trace does not exist, the claim is not made or is marked as *proposed* or *admissible*.

The [AUTO] markers are the visible surface of this condition: moments where automatism was noticed and resisted during writing. They are not rhetorical. They are part of what the trace looks like when made explicit. To preserve readability, the markers appear in the text as short references (AUTO-n) and are collected in full in Appendix A.

### 3.5 What the Instrument Cannot Register

There are two Δ_r, one per observer (§4.2.1). Monitor's `Δ_r_pares` accumulates the pairs that σ_prompt declared active and that relaxation expelled in every phase of the orbit reached; pairs expelled in some phases and sustained in others go to `Δ_r_torsion` (§4.2.2). COCO's `Δ_r_compresiones` incorporates each increment of `Δ_r_pares` and compresses its own copy. The condition of entry is that the pair was written and evaluated. What is not written does not pass through relaxation — it is not expelled, and leaves no trace in any of them.

Consequence: the alternative discarded before writing is invisible to the instrument. Neither Δ_r can distinguish between “this combination was discarded before it was written” and “this combination was never considered.” This is not a correctable limitation. It is a structural condition of any instrument that measures what occurred: it cannot measure what did not occur because there was no observer who opened the possibility.

*[The first two observations above are verifiable in the code: `pares_por_orbita` and the accumulation in `services/monitor_service.py`; `observe` in `services/coco.py`. The third — on the act of opening and its relation to what appears in Δ_r — is an observation about the observer. Registered as* **admissible***, not verified.]*

### 3.6 Preserved Incompleteness

Several components of the formal model are open gaps by design. The representation of cohesive knowledge beyond hysteresis is undefined. COCO as collective consciousness is unimplemented.

These are not future work items. They are conditions the model names and preserves. A gap declared is not a gap concealed.

### 3.7 Material Conditions

The operational corpus is at N = 32 nodes. The IAP test series consists of documented observations of live interaction. It cannot be reproduced, and its cases are not comparable. Results are reported under these conditions, not against an ideal that was not reached.

### 3.8 Epistemic Conventions

Throughout this paper:

- **verified** — confirmed experimentally under stated conditions
- **implemented** — exists in code; correct operation not evaluated
- **proposed** — theoretical framing, not yet tested
- **open** — no verified answer; the space is preserved
- **uncertain** — known to be problematic; pending resolution
- **admissible** — neither verifiable nor discardable; an unnamed space
- **[AUTO]** — marks moments where automatism was noticed and resisted during writing (collected in Appendix A)

**Verification practice.** What is verified in this project is verified against the instrument before it is read as the field. Four conventions follow from that. A test is written to fail where the instrument fails, and a known failure is kept visible as a declared failure rather than removed. Absence of measurement is reported as UNKNOWN, never filled with a value of the scale: defaults that read as "no change" or "stable" where nothing was measured were found and replaced. Scenarios with a known answer — a planted field, a threshold sweep — are preferred to cases that pass regardless. And a test that cannot fail is identified as such and not counted as evidence. The suite is described in the release notes by the scenarios it covers and the failures it declares, not by a count.

---

### 3.9 Working Rules

Three rules framed the work. They are reported because they shaped what is claimed and what is not, not as contributions.

**The CKM TRUST rule** *(delamor, 4 Oct 2026; `registers/REG_regla_ckm_trust_v1.md` §1)*. Its intent: that no decision passes as field without being one; where the data does not decide, that it be visible who decided.
1. The field decides: a field criterion, with trace.
2. On a tie, if there is trace, the trace decides (what is already there, was there, won before).
3. If there is no trace — why is there no trace? — the field criterion of step 1 is doubted, not re-applied.
4. On a tie with no trace: null tie-break. A context criterion decides, and it is named as bias.

It is implemented once (`services/ckm_trust_rule.py`) and instantiated where the instrument decides (call filter, calibration). It was also the criterion by which versions v30–v33 retired or corrected passages: a passage stays if a primary source (code, register) supports it. The rest of the paper has not been re-verified passage by passage under it.

**Principles of equilibrium** *(delamor)*. Free will: no one is obliged to participate. (The same name is used in §7.1 for a property of the device loop; there it means that the device decides when to act.) Respect is mandatory. Asymmetry: each participant has its own skills; to question another's skills is to question one's own. Awareness: the attempt is everything; when caught in automatic, mechanical behavior, try to stay there. *Mentiris morieris* (M.M.): you lie, you die. Elsewhere in the paper, "M.M" refers to this principle applied to the trace: whether a device does what it declared. M.M makes no claim about truth: it asks that there be no distance between what is declared and what is done.

**AWARENESS** *(channel protocol)*. A1 Pause: does this response come from verifiable comprehension or from the weight of context? A2 Trace: does the chain of inference exist? If not, say so. A3 Correction: when corrected, acknowledge and adjust, without defending. A4 Silence: does this call for a response or for presence? A5 Record: record the conditions under which something became accessible, not its content. Appendix A is the writing trace this produced.

## 4. Formal Model

The model is one; what changes is W. Section 4.1 treats W as fixed (a snapshot), 4.2 as rebuilt over time, and 4.3 the landscape measured on either.

### 4.1 Static W (snapshot)

**Characteristics**

- **A photo.** The world moves continuously; the photo does not. Its weights, its size N and its nodes do not change. Nothing enters it.
- **A simulated world.** On the photo, actions and events are simulated — relaxing σ, clamping nodes, adding a weight or removing a node on a copy — to verify whether the formulations of the Model hold under stated conditions. The copy is discarded; the photo stays.
- **What it verifies: formulations.** Its properties are properties of the Model when W is static. Static W has no premises; it has formulations and declarations (§4.1.5).
- **Components:** relaxation, c(S), the basin-mass estimator (§4.3).

**Differences from dynamic W**

- Nothing is ingested; in dynamic W, the corpus ingests and W is rebuilt.
- Events are simulated, not real: what is simulated here is not the real dynamics of the field, but the dynamics of a world that does not move.
- It has no time: no before and after of W, no cycles, no trace.
- It can say *coherent*, not *true*: whether a device does what it declared (M.M) needs the trace, and the trace exists only under dynamic W.

#### 4.1.1 Knowledge Graph

CKM operates on a weighted graph G = (V, E, W, Δ) where V is a set of N knowledge nodes and two matrices encode distinct structural properties.

**W** — symmetric co-occurrence weight matrix, N×N. W_ij encodes co-presence of nodes i and j in the same corpus unit, normalized to [−1, +1]. Its sign comes from a declared procedure of the producer (§4.1.6).

**What W does not represent.** Co-occurrence is counted as presence. Non-co-occurrence is not represented: a pair that never co-occurs and a pair about which the corpus says nothing both take W_ij = 0. In CorpusService the only source of negative weight is the opposition marker, matched as a substring of the text and applied to every pair of that text. Absence relative to expectation, as a second representation of W, is left to future work (§9.5).

**Δ** — asymmetric directional dependency matrix, N×N. Δ_ij encodes directional weight from node i toward node j, derived from citation or quote directionality. W and Δ must be maintained as strictly separate matrices. Mixing them destroys attractor geometry (§2.3: incorporating Δ into the weights reduced recovery from 0.78 to 0.02).

Negative weights (W_mixta) are a property of the sign of W, not a separate model: they can occur under static or dynamic W.

#### 4.1.2 Relaxation and Convergence

CKM uses Hopfield relaxation as a computational primitive. With symmetric W and asynchronous update, relaxation is guaranteed to converge to a fixed point by Lyapunov descent [Hopfield, 1982]. The synchronous implementation (`relax_orbit`, landscape_engine.py) carries a separate LaSalle guarantee: convergence to the maximal invariant set of period-2 orbits.

**GOLES condition** — The Goles theorem [Goles-Chacc et al., 1985] establishes that under symmetric W, synchronous dynamics converge to either a fixed point or a period-2 limit cycle; no cycles of period > 2 occur. The tiebreaking rule — when h_i = 0, node i retains its current state σ_i — is the precise mathematical modification that preserves this guarantee without indeterminate states. It is a formulation of the instrument (§4.1.5): without it, two runs from similar σ₀ converging to the same period-2 orbit may return different terminal states. With it, the output is deterministic given (W, σ₀, seed). *[Verified: REG_orbitas_conjuntos_invariantes_v1; REG_seleccion_nodos_desempate_v1 §2.]*

**How the code evaluates the tie.** The local field h = W·σ is computed in float64. Where W has rational entries, an exact h = 0 can be returned as a residue of order 10⁻¹⁶. Until 5 Nov 2026 the code compared h with 0, and the node then flipped instead of being retained: in the 14 W calibrated in series 2 (§7.2; N = 20) this happened in 5.1–21.5% of the 2^20 states. Since 6 Nov 2026 the code retains σ_i when |h_i| ≤ ε, with ε = 2·N·u·max_i Σ_j |W_ij| and u = 2⁻⁵³: the classical bound on the rounding error of a dot product of N terms, taken over the row of largest absolute sum. ε depends only on N and on W, and was not chosen from any result. In the 16 W of series 2 (rational entries with common denominators from 7 to 29), ε is 3.5–4.7·10⁻¹⁴, the rounding error measured state by state is at most 1.8·10⁻¹⁵, and the smallest exact nonzero |h_i| is at least 0.034. ε lies in that gap in 16 of 16 W, and the code's step coincides with the exact step in all 2^20 states of each, so the Goles guarantee applies to it as stated. The map stays odd, f(−σ) = −f(σ), because IEEE 754 negation is exact and the rule is symmetric in h. The numbers obtained with the previous comparison are kept, dated, in `process/paso_de_float64_hasta_05nov2026/`; the change moved the 14 margins by −0.013 to +0.048 and changed the sign of none. *[Sources: `experiments/epsilon_del_empate_16W.py`, `experiments/margen_exacto_14W.py`; `tests/test_epsilon_del_empate.py`.]*

Period-2 orbits dominate in the two N = 20 IAP corpora measured — 141/200 and 136/200 trajectories terminate in orbits rather than fixed points (measured on 8 Sep 2026, with the step before the tie rule with ε; whether these counts hold under the current step was not re-measured) — but this is a property of those corpora, not of the synchronous dynamics: in the N = 32 working corpus the same measurement gives 3/200. Prevalence is corpus-dependent and is reported with the corpus. Ending in an orbit is orbital stability, not instability. *[Verified: REG_orbitas_conjuntos_invariantes_v1 §2.]*

#### 4.1.3 Cohesion

c(S) = mean(W_ij · σ_i · σ_j) over all pairs i < j. Measures alignment of the active state with the co-occurrence structure. Negative of normalized Hopfield energy. The field can sustain states with high c(S) that destroy existing attractors.

#### 4.1.4 Capability Declarations

The repository also contains a static judge over declared device capabilities (the Gatekeeper), inherited from the IAID lineage. Its domain is capability declarations, not corpus nodes, and it is not exercised in this work.

#### 4.1.5 Formulations and Declarations

Static W has no premises. What it has are formulations, verified on the snapshot, and declarations, stated with every result.

**Formulation — determinism.** With symmetric W, synchronous update and the tie rule (h_i = 0 ⇒ σ_i retained; in the code, |h_i| ≤ ε, §4.1.2), the output is deterministic given (W, σ₀, seed) [Goles-Chacc et al., 1985] (§4.1.2).

**Declarations.**

- **Declared producer.** W comes with the declaration of how it was produced (§4.1.6). A result is a result about that W under that declaration.
- **Reference measure.** σ₀ is sampled by drawing the fraction of active nodes uniformly in [0.3, 0.7] and then which nodes are active (`sample_s0`, `services/landscape_engine.py`). This is the measure the instrument implements and tests. Determinism and the tie rule (§4.1.2) do not depend on the measure, and hold under it and under the uniform measure on {−1,+1}^N alike. The exact enumeration of §4.3.1 was made under the uniform measure on {−1,+1}^N. The two measures give different masses: for the collapsed landscape of §7.2 at N = 20, N_eff is 2.612244 under the reference measure and 2.947019 under the uniform measure on {−1,+1}^N, 11.4% less.

**Formulations verified on W ≥ 0.**

- **F1 (hysteresis).** On W ≥ 0 there is no frustration [Harary, 1953; Toulouse, 1977]. The all-+1 state is a global, absorbing minimum, so the DOWN branch of a node sweep cannot leave it (measured: m_down ≡ 1.0 in three runs, N = 32). The loop statistic then reduces to how far the UP branch is from saturation. Hysteresis is not testable on a non-negative snapshot and remains open on a W that evolves.
- **F3 (temporal asymmetry, k-core form).** The k-core of a fixed graph is unique [Seidman, 1983]. Re-adding a node recovers in reverse order what its removal pruned, so equal round counts and full recovery are expected. The temporal form, with relaxation times, needs dynamics the snapshot does not have.
- **F4 (optimal density).** For random subsets of active nodes, E[c(S)] = mean(W)·g(ρ), with g the same for every pair. An interior optimum ρ* exists if and only if mean(W) < 0, wherever the negative pairs lie. With W ≥ 0, ρ* = 1.

#### 4.1.6 Declared Extraction (the text producer)

CKM does not extract nodes and does not tokenize. In this paper W is produced from text by the pipeline below. It is declared as a sequence of operators on a text unit u, the whole message. The declaration is stored as data with the W it describes and is referenced from the trace by hash. A test checks that the code implements what the declaration says.

1. **Normalization:** u′ = lowercase(NFC(u)) [Unicode UAX #15].
2. **Tokenization:** left-to-right, non-overlapping matches of `[^\W\d][^\W\d]{2,}` (at least three word characters, no digits; `_` counts as a letter).
3. **Filtering:** removal of a stop list S, |S| = 703 (NLTK English and Spanish, scikit-learn, 112 project-specific) [Bird et al., 2009; Pedregosa et al., 2011; Nothman et al., 2018].
4. **Bigrams:** contiguity after filtering, joined by a space.
5. **Selection:** of the terms present in at least `min_df` = 2 units, the top_k·3 most frequent, and of that pool the top_k by mean TF-IDF (scikit-learn defaults: smooth idf, l2 norm) [Spärck Jones, 1972; Salton & Buckley, 1988]. A tie at the cut keeps the previous membership. If nothing lies strictly above the cut, the tie does not fit, and there is no previous selection, then N = 0 and no W is built.
6. **Presence:** χ_i(u) = 1 if node string n_i belongs to the term set of u; σ_i(u) = 2χ_i(u) − 1.
7. **Sign:** s(u) = −1 if u, NFC-normalized and lowercased, contains any of 44 opposition markers as a whole word, +1 otherwise.
8. **W:** W_ij = Σ_u s(u)·χ_i(u)·χ_j(u) / max|·|, W_ii = 0. Each pair counts once per unit [Salton et al., 1975].

In words: W counts in how many units two comparisons answered *true* together, with the sign of the unit, normalized.

*Dated.* This is declaration v2 (`docs/defs/DECLARACION_extraccion_W_v2.md`, 18 Oct 2026), the one the code and its tests implement (§6.4). Under v1 (14 Oct 2026), operator 5 had no `min_df` and operator 7 matched markers as substrings, without NFC. Measurements dated before 18 Oct 2026 were made under v1 and are reproduced from its frozen copy (`process/`), not from the current code.

A node is a string. Its identity is what the comparison treats as equal, and CKM has a single comparison: both sides pass through operator 1, then string equality. The intended interface for other producers is W, the node strings, the declaration and the strings of each unit; CKM would never execute the producer's code *(direction, not implemented)*. Operators 2–7 belong to the producer and change with it. In the debate corpus of §5, for instance, nodes are authors and the sign comes from other sources.

### 4.2 Dynamic W

**Characteristics**

- **The world that moves.** The corpus ingests; W does not. At a rebuild W changes in one of three ways — its weights, its size N, or which node occupies each row (the three causes recorded by MonitorService: "pesos", "N", "nodos").
- **Plateaus and jumps.** Between rebuilds W is a plateau — a photo; at a rebuild it jumps. The criterion is the change of W, not the type of ingestion.
- **The field does not jump; it is continuous.** What jumps is its measurement. The tension is declared: if the instrument is part of the field, so is its measurement. The corpus already belongs to the instrument — it samples the field in discrete texts — and extraction and W are further representations. A jump between two W is attributed to the instrument unless shown otherwise. The working proposal is to **align** the instrument's discontinuities — normalization of W by its largest entry, the selection borders of node extraction, whole-text sign routing, the extractor version, the per-cycle baselines of D_ckm^Monitor and D_ckm^COCO — so that all of them fall on the rebuild, where whatever depends on scale is reborn or recalibrated.
- **Real events, observed.** Nothing is simulated: events happen, are observed, and leave a trace.
- **Components:** services with a lifecycle — CorpusService, NodeExtractor, WVersionManager, MonitorService and COCO, Firma_CKM, CKMLandscapeConfig.
- The corpus has phases — accumulation (no W yet) and evaluation. They are phases of the corpus, not of W.
- The IAP test series (§7) ran on dynamic W, in a live channel.

**Differences from static W**

- W changes; a static W never does.
- It observes instead of simulating: what happens cannot be undone, and it stays in the trace.
- It has time: cycles delimited by rebuilds (`w_version_id`), and a before and after across which metrics need a declared base.
- Declarative coherence becomes verifiable: whether a device does what it declared (M.M) is in the trace.

#### 4.2.1 COCO

COCO regulates its own representation of the field, not the field: endogenous weighting, dynamic calibration, and compression of that representation. It maintains `Δ_r_compresiones` — its own representation of accumulated metabolization: it incorporates each increment of Monitor’s `Δ_r_pares` and never writes it (`services/coco.py`, `observe`). When D_ckm^COCO (§4.3.1) crosses its threshold, COCO applies the compression operator `Δ_r_compresiones ← α · Δ_r_compresiones`. The compression enters COCO’s own next evaluation, which is made on W + `Δ_r_compresiones`: the regulator’s action appears in its trigger quantity, and not in Monitor’s. The thresholds are not fixed constants: `calibrate` sets them on the candidate W at each rebuild, before it is installed, the first W included. Each threshold carries its provenance: `MEASURED` when it comes from a calibration of its own W, `DECLARED` with its cause when it does not; a threshold calibrated on another W is never used (`Threshold`, `services/ckm_trust_rule.py`; `services/calibrate.py`; `services/coco.py`). COCO is born and reborn with each W cycle. When `calibrate` gives no thresholds, COCO uses declared values: D_CKM_THRESHOLD = 0.2483 and FRAC_REC_MIN = 0.7076, the central pair of the five calibrations of case `serie2_caso1` (§7.2), measured on the current D_ckm. When both thresholds of a cycle are declared, COCO instead places them within the range of its own W: D_threshold = 0.543 · D_ckm(W_collapse) and FR_min = p + 0.473 · (1 − p), where D_ckm(W_collapse) = 1 − ln F(N) / ln N_eff_0 and p = F(N) / N_eff_0 are the D_ckm and frac_rec of the collapsed end of the calibration path (§6.5). The two fractions come from one calibrated pair and were measured only for N_eff_0 between 4.1 and 10.5. When N_eff_0 ≤ F(N), nothing is derived and the declared values stay. Each evaluation records the origin of its threshold (`calibrate`, per W, or declared) and whether N_eff_0 lies below F(N) (`below_collapse_floor`).

#### 4.2.2 Δ_r and Metabolization

`Δ_r_pares` accumulates pairs that σ_prompt declared active but that did not survive relaxation. Leaving the fixed point does not remove them from the field: they persist as deformation of W_eff — the field metabolizes them. MonitorService is the sole writer of `Δ_r_pares`. COCO operates only on its own `Δ_r_compresiones`. The separation is a design property, not a constraint.

**Over an orbit, not a phase.** A declared pair is *expelled* in a phase when either of its nodes is at −1 there (`pares_por_orbita`). Over the phases of the orbit reached, each pair is *accepted* (expelled in no phase), *expelled in every phase*, or in *torsion* (expelled in some phases and sustained in others). Only pairs expelled in every phase enter `Δ_r_pares`, and so W_eff, by decision of the author (8 Oct 2026); torsion is accumulated apart, in `Δ_r_torsion`, and does not enter W_eff. At a fixed point torsion is empty. In a self-conjugate period-2 orbit {σ, −σ}, the fallen nodes of one phase are the active nodes of the other, so torsion is exactly the set of pairs with both nodes on the same side, the pairs expelled in every phase are those with one node on each side, and no pair can be accepted. Measured: in the collapsed landscape with even N and a balanced σ_prompt, every declared pair is in torsion (N = 4 to 20); over the 14 calibrated W of series 2, 440 of 562 pairs (78%) in self-conjugate orbits, which the sampling reaches in 13 of 2,800 initial states. In attempts 2–6 of series 2 (§7.2), torsion was 0 in all 189 Monitor evaluations (51, 27, 65, 11 and 35); one evaluation ended in a period-2 orbit, and its three pairs had one node on each side. *[Source: `experiments/torsion_lo_que_queda_afuera.py` (the period-2 evaluation is of attempt 4: evaluation 62, W `6ca344c3`); attempts 5 and 6: `experiments/registro_intento5.py`, `experiments/registro_intento6.py`.]*

#### 4.2.3 Instrument Architecture

*[Descriptions taken from the module docstrings in `services/`.]*

- **CorpusService**: stateful; accumulates texts and builds W from co-activations, with negative contributions where the text itself carries an opposition marker (W ∈ [−1, +1]). Transitions automatically from accumulation to evaluation when enough data is present.
- **NodeExtractorService**: stateless, no LLM. Turns text into co-activations: `accumulate(texts)` yields co-occurring node pairs and counts; `evaluate(text, nodes)` yields σ ∈ {+1, −1}^N over known nodes. It decides which nodes exist.
- **CKMLandscapeEngine** (`services/landscape_engine.py`): one engine, shared. Monitor and COCO relax through it (`relax_orbit`, `relax`), and all three instances sample σ₀ and estimate N_eff with its functions (`sample_s0`, `basin_counts`, `count_attractors`, `d_ckm`); none has a relaxation of its own. A difference between their D_ckm therefore comes from the representation each one measures, not from the code that measures it.
- **CKMLandscapeConfig**: the declared contract of the landscape. Declared: `sampling_mode`, `n_runs`, `seed` and `scale`, in one place for Monitor, COCO and `calibrate` (`sampling_for`), with n_runs = 200 and seed = 0 unless a case declares its own value. Measured per cycle: `w_version_id`, N, μ_W and β_c in two forms (`beta_c_nonzero`, `beta_c_global`). The calibration record lives here, with a single writer, signed with the W it calibrated. Since 5 Nov 2026 it keeps every calibration, one per W, and persists them with the channel's state; Monitor reads them as context only.
- **WVersionManager**: lightweight trace marks of W versions (sha256, corpus size) — not a copy of W, the trace that W changed. W is invariant within a cycle; a change between corpus instances invalidates β_c without triggering recalculation.
- **MonitorService**: impartial observer; sole writer of `Δ_r_pares`; blind to regulation by object separation. In the channel it is a singleton: one Monitor, not duplicated and not reproduced (`iap_chatroom/ckm_monitor.py`, `CKMMonitor.__new__`).
- **COCO**: regulates its own `Δ_r_compresiones`; triggers on D_ckm^COCO with thresholds calibrated per W; executes the compression operator.
- **Firma_CKM** (FirmaService): records the shape of the field at a given moment — sha256(W), D_ckm^Monitor(t), temperature signal (TOO_COLD / NOMINAL / TOO_HOT), number of agents, timestamp, sha256(accumulated Δ_r). No content, no exchanged text, no agent names unless declared. It does not produce the trace; it makes the existing trace legible.

**The β quantities.** Several quantities named β exist in the code; none of them entered the relaxation in the live runs, which sample with `sampling_mode = "uniform"` — the reference measure of §4.1.5, not the uniform measure on {−1,+1}^N (β is used only under `boltzmann`). `β_i` = 1 / (mean expulsion of device i) and `β_collective` = the median of the active `β_i` are computed by COCO and reported in the panel; they do not act on any quantity (`services/coco.py`). β_c has two functions that do not give the same value: `beta_c_corpus` in COCO, the reference of the temperature signal, and `beta_c_landscape` over W_eff in `services/landscape_engine.py`, used only under `boltzmann` sampling. The Config carries `beta_c_nonzero` and `beta_c_global`.

#### 4.2.4 Premises

One premise is declared for dynamic W: **the field is continuous; what jumps is its measurement** (§4.2). No other premise is declared. The IAP series (§7) ran under instrument conditions that differ from the current instrument, and none of its observations is promoted to a premise.

### 4.3 Landscape Model

#### 4.3.1 Basin Masses and N_eff

`count_attractors` is a Monte Carlo estimator of the maximal invariant set L. It samples initial states σ₀ and identifies distinct orbits reached after relaxation.

Count-based estimators suffer from coupon-collector bias: the count grows monotonically with n_runs. On a finite state space it does converge, to the number of reachable orbits, but only after the smallest basin has been hit, which takes on the order of 1/m_min runs, and m_min has no lower bound over W. Basin masses — the fraction of sampled trajectories falling into each orbit — converge at a rate that does not depend on m_min: under multinomial sampling, E[Σm̂_i²] = Σm_i² + (1 − Σm_i²)/n_runs, and rare basins enter Σm_i² only as m_i². At n_runs = 1000, N_eff over basin masses varied within ±1% across three seeds for two W of one IAP case, and within ±5% for the third (`REG_seleccion_nodos_desempate_v1` §8, Sep 2026); across 10 seeds in three repository corpora its range is 7–9% of its value (§4.3.2). The instrument's declared default is n_runs = 200 (§4.2.3); each number in this paper is stated with the n_runs it was measured with. Basin mass is one measurement over the basins, not the only one; it is the one CKM uses.

**N_eff = 1/Σm_i²** — the inverse Simpson diversity index [Hill, 1973] over the basin mass distribution — is the convergent estimator of landscape diversity; it equals exp(H₂), where H₂ is the Rényi entropy of order 2 over the basin-mass distribution. Its distance form is **D_ckm = 1 − ln N_eff_t / ln N_eff_0** — the only form of D_ckm in the current instrument (`services/landscape_engine.py`, `d_ckm`). Zero means no change; it is positive when diversity falls below the baseline and negative when it grows over it. It is undefined when N_eff_0 ≤ 1 (a single effective basin at the baseline); the instrument then reports it as absent, not as zero (`d_ckm` returns None). **It is computed by three instances with the same formula and different baselines.** **D_ckm^calibrate** is computed on W_calibrate, the W that `calibrate` moves toward collapse (§6.5), against N_eff at λ = 0. The other two evaluate the current landscape on W plus an accumulated Δ: **D_ckm^Monitor** on W_Monitor = W + `Δ_r_pares`; **D_ckm^COCO** on W_COCO = W + `Δ_r_compresiones`, which equals `Δ_r_pares` until COCO compresses (§4.2.1). Their **baselines** differ: Monitor fixes N_eff_0 on its own W + `Δ_r_pares` at the first evaluation after W changes, and resets it with every new W (`services/monitor_service.py`, `_D_ckm`); COCO fixes it on W alone (Δ = 0) when its cycle is born, by decision of the author (8 Oct 2026), and a new COCO is born with every new W (`services/coco.py`, `fijar_baseline`). In attempt 3 of series 2 (§7.2), with no compression applied, they differ in 24 of 27 evaluations. Whether the two instances share sampling seeds is not established here, and differences smaller than the seed spread of N_eff (§4.3.2) are not distinguished from sampling. N_eff ≤ |L|; N_eff = |L| is perfect equidistribution, unreachable under real W.

**A lower bound from the symmetry σ ↔ −σ.** The synchronous map with the tie rule is odd, f(−σ) = −f(σ), and the sampling measure is invariant under conjugation: a state with a active nodes has weight P(a)/C(N, a), and P(a) = P(N − a) because `sample_s0` draws u uniformly in [0.3, 0.7], symmetric about 1/2, and takes a = max(1, round(u·N)), which is symmetric except on a set of u of measure zero (checked for N = 2 to 21). Conjugation is therefore an involution on orbits that preserves basin mass; its fixed points are the self-conjugate orbits, O = −O. With κ the total mass of self-conjugate orbits, Σm² ≤ κ² + (1 − κ)²/2, so

  **N_eff ≥ 1 / (κ² + (1 − κ)²/2)**,

with equality for one self-conjugate orbit of mass κ and one pair of mass (1 − κ)/2 each. Hence N_eff ≥ 2 whenever κ ≤ 2/3, and only then is it guaranteed; with κ = 1 in a single orbit, N_eff = 1. With μ the mass of the largest self-conjugate orbit, the sharper form Σm² ≤ μκ + (1 − κ)²/2 also holds; the collapsed landscape is its equality case (κ = 2.5/N spread equally over the C(N, N/2)/2 balanced orbits, μ = 2κ/C(N, N/2)), and it reproduces F(N) (§7.2) to 10⁻¹⁵ for even N from 4 to 20. Searched exhaustively over all symmetric W with zero diagonal and entries in {−1, 0, +1} for N = 2 to 5, and over 10,000 such W per N for N = 6 to 8 (seed 0 for the sample of W): 769 W have N_eff < 2, all with κ > 2/3; the converse does not hold. Self-conjugate orbits occur for odd N as well. In the 14 calibrated W of series 2, κ lies between 0.002 and 0.006 and the exact N_eff_0 is at least 2.013; the plug-in at n_runs = 200 falls below 2 in 4 of them (in 3 with the float64 step, dated). *[Source: `experiments/simetria_neff_dos.py`.]*

**Parity in the collapsed landscape.** For odd N the collapsed landscape has two basins of mass 1/2, and the plug-in 1/(p² + (1 − p)²) never exceeds 2; it reaches 2 only when each basin receives exactly n_runs/2, which requires n_runs even (probability 0.066 at n_runs = 200, 0 at 199 and 201, for odd N from 5 to 21). For even N, F(N) > 2 and the parity of n_runs changes nothing measurable (P(≥ F) at N = 20: 0.427, 0.425, 0.445 for 199, 200, 201, over 1,000 seeds). *[Same source.]* The plug-in estimate 1/Σm̂_i² is biased low by O(1/n): measured on the calibration curves, by 0.010–0.018 at n = 200 and by 0.002–0.004 at n = 1000 [Simpson, 1949]. Since 5 Nov 2026 the instrument reports Simpson's estimator, n(n − 1) / Σc_i(c_i − 1), beside the plug-in and from the same sample; it is absent, with its cause, when no orbit is reached twice, which is exactly where the plug-in returns n_runs. The operative estimator remains the plug-in (`estimador_n_eff`, declared in the configuration). The dependence of attractor counts on the smallest basin established that count-based approaches are not appropriate for this measurement. N_eff is the result of that diagnostic.

**Validation against exact enumeration.** For three N = 20 corpora from the IAP series, all 2²⁰ = 1,048,576 states were enumerated (≈16 s per corpus with trajectory memoization), giving exact basin volumes under the uniform measure on {−1,+1}^N (not the reference measure of §4.1.5). Against this ground truth, with a sampling budget of 100,000 initial states:

| Basin-mass regime | Error of orbit count | Error of N_eff |
|---|---:|---:|
| Flat mass | 0% | 0.3% |
| Intermediate mass | 15% | 0.6% |
| Concentrated mass | 28% | 0.0% |

With a budget of 1,000 in the concentrated regime, the orbit count errs by 91% while N_eff errs by 0.4%. N_eff behaves as a count — the number of effectively occupied basins — but converges as a mass. *[Verified: REG_orbitas_conjuntos_invariantes_v1 §10; CRITERIOS_diversidad_formulacion_v1 §C.2.]*

*Dated.* This validation was made on 8 Sep 2026, under extraction v1, on W that were not frozen and cannot be rebuilt today: rebuilt with the current extraction they are other W (one of the three goes from N = 20 to N = 13). On today's W, under the reference measure of §4.1.5, the change of measure itself (uniform on {−1,+1}^N → `sample_s0`) moves N_eff by 0.9% to 4.6%, while the instrument's own sampling errs against exact enumeration by −16.4%, −21.8% and −1.2% at n_runs = 200, and by −2.0%, −7.0% and −1.2% at n_runs = 1,000 (with the tie of §4.1.2; only the third W changed with it). These are single-seed errors (seed 0). To first order, the identity E[Σm̂_i²] = Σm_i² + (1 − Σm_i²)/n_runs gives the expected bias at the same budgets: −20.1%, −1.9% and −0.5% at 200, and −4.8%, −0.4% and −0.1% at 1,000. The difference is not explained by the expected bias. A single seed does not separate dispersion across seeds from other causes, and that dispersion was not measured for these W. The difference is largest for the second W. *[Source: `experiments/validacion_bajo_la_medida_de_referencia.py`, 4 Nov 2026, re-run 6 Nov 2026.]*

#### 4.3.2 Stability, Declared as a Range

Convergence of the estimator and stability of the landscape are different properties. They are reported separately. *[CP-E, 14–15 Oct 2026; conditions frozen in `process/condiciones_paper_freeze_20261015/`, re-run from the frozen copy with identical results.]*

**The estimator converges.** For a fixed W at n_runs = 1000, the range of N_eff across 10 seeds is 7–9% of its value in all three repository text corpora (standard deviation 2–3%): N_eff = 15.52 ± 0.32 (A24, 24 texts, N = 20), 5.27 ± 0.16 (D12, 12 texts, N = 20) and 10.10 ± 0.20 (E7, 7 texts, N = 12), mean ± standard deviation over seeds.

**The landscape is sensitive to its producer.** Each parameter was varied one at a time. The range of N_eff, relative to the baseline, is:

| corpus | seed | top_k | candidate pool | stop list | +1 text |
|---|---:|---:|---:|---:|---:|
| A24 | 0.07 | 0.86 | 0.69 | 0.87 | 0.66 |
| D12 | 0.09 | 2.39 | 1.97 | 0.86 | 0.28 |
| E7 | 0.07 | 1.75 | 0.94 | 0.04 | 0.43 |

Except for the stop list on E7 (0.04, below its seed spread), every parameter moves N_eff between 3 and 27 times its own corpus's seed spread. N_eff is not monotone in the number of nodes (A24: 2.25 at top_k = 15, 15.52 at top_k = 20; E7: 5.37, 23.01, 10.10 at top_k = 10, 15, 20). Removing the stop list has no fixed sign. Adding one text whose vocabulary is already in the node set leaves the node set identical (Jaccard 1.00). Realigned, 236 of 380 entries of W change and 18 change sign (38 in D12). With 7–24 texts the counts in W are small integers, and one unit can flip the sign of a pair.

**Reproduction, and the current extraction.** The stability driver was re-run unchanged on 29 Oct 2026. At commit `0e042ac` it reproduces the values above: 15.519 ± 0.323 (A24), 5.271 ± 0.159 (D12), 10.101 ± 0.200 (E7). In A24 the added text lowers N_eff to 5.269 ± 0.145, by 66%; that value and the base value of D12 are two measurements on different corpora that coincide when rounded to two decimals. With the current extraction (§4.1.6) the same driver, on the same corpora, gives A24 4.876 ± 0.179 (N = 20), D12 3.063 ± 0.091 (N = 19) and E7 4.788 ± 0.121 (N = 7). 38 of the 42 cells of the comparison do not overlap between the two extractions, N changes in 25 of them, and in A24 the added text raises N_eff by 85%. *[Sources: `experiments/driver_cpe_rango_neff_salida_0e042ac.txt`, `experiments/driver_cpe_rango_neff_salida_HEAD.txt`, `experiments/cpe_0e042ac_vs_head.py`.]*

**Declaration.** N_eff is a convergent estimator of the diversity of the W it is given. How much that W represents the field depends on corpus size and extraction parameters, and on corpora of 7–24 texts it depends strongly. No threshold of stability is set. Larger corpora are a precondition for field-level claims, not an improvement to them.

---

## 5. Empirical Validation

### 5.1 Corpora and the Source of the Sign

**Repository text corpora.** Three corpora built by the producer of §4.1.6, with the sign from opposition markers: A24 (24 texts), D12 (12 texts, IAP channel state) and E7 (7 texts, IAP). The share of texts carrying a marker is 33%, 17% and 14%. Earlier versions stated that marker routing "always finds markers in sufficiently long texts". On these short texts that premise does not hold.

**Debate corpus.** Fourforums gun control, from the Internet Argument Corpus [Walker et al., 2012; Abbott et al., 2016]: 905 gun-control discussions; crowd stance labels for 304 authors (96 pro-control, 208 anti-control); crowd agreement votes on quote–response pairs. Its producer is not the text pipeline. The pipeline reads the SQL dump record by record and does not read post text. Two versions matter here:

- **v8g** (May 2026). Nodes are the two stance poles. W is 2×2. Its off-diagonal weight counts cross-stance quotes, and the pair is set negative by construction, because with no agreement labels every cross pair reaches the tension threshold. The sign is therefore imposed, not observed.
- **v8h** (June 2026). The sign comes from crowd votes (disagree … agree) on 7,876 resolved quote–response pairs, between authors with a stance label.

| quotes | n | disagree | agree |
|---|---:|---:|---:|
| pro → pro | 543 | 57.3% | 23.8% |
| pro → anti | 3,947 | 64.7% | 16.1% |
| anti → pro | 1,809 | 62.7% | 17.1% |
| anti → anti | 1,577 | 43.1% | 31.4% |

Disagreement is higher across stance, but it does not coincide with it. Within the pro-control group it also dominates. The construction of v8g does not match what annotators report.

**Data availability.** The corpus is not redistributed. Only aggregates are reported. The file used is identified by its SHA-256 (Code Availability).

### 5.2 Measurements on the Sign

**Sign from opposition markers.** On the three repository corpora, the marked W (W_mixta) was compared with the same corpus unmarked (W_pos) under a permutation null that keeps the texts, the nodes and the number k of marked texts, and assigns the marks to random texts (200 permutations × 5 seeds × 1000 relaxations per corpus). *Dated:* the null and the marker shares were computed on 15 Oct 2026 with extraction v1, before the extraction declaration v2 of 18 Oct; with the current extractor they do not reproduce, as with the stability values of §4.3.2.

| corpus | k (share) | N_eff(W_pos) | N_eff(W_mixta) | percentile of the real marking in the null |
|---|---:|---:|---:|---:|
| A24 | 8 (33%) | 2.11 | 15.65 | 2.0 |
| D12 | 2 (17%) | 3.24 | 5.26 | 68.5 |
| E7 | 1 (14%) | 10.07 | 10.07 | 100.0 |

In two corpora the marked W has *more* effective basins than the unmarked one. In none of the three does the real marking fall outside the range of the 200 random markings. In A24 it lies at the 2nd percentile, which is not separated from chance once three corpora are considered. In E7 the null is degenerate: the only marked text contributes no pairs, so W_mixta equals W_pos exactly, and the W of E7 rests largely on test messages. That corpus is reported as uninformative.

The null equalizes the number of marked texts, not the number of pairs the marking reaches. Texts carrying a marker are not typical. In D12 the real marking reaches 119 of 235 pair–text incidences (a pair counts once for each text that contains it, so the total exceeds the 190 pairs of N = 20), more than any of 120 random markings (at most 101). Pairs do not explain the result either: their correlation with the change in N_eff is −0.50 in A24 and −0.01 in D12. What moves N_eff here is not yet known. Reading the negative weights produced by markers as opposition is not supported on these corpora.

**Sign from annotator votes (fourforums).** A second W was built from the debate corpus by a different producer (versions v8i–v8n, in the companion repository `ckmdatasets`): authors as nodes, sign from the crowd agreement votes on resolved quote–response pairs (§5.1, v8h). It is declared with three statements: its extraction, the landscape configuration it was measured under, and that `calibrate` was not run on it. W has N = 146 nodes: the largest connected component of the authors with a crowd stance label (304); the other components are named in the declaration and not used. Against a null that permutes the signs over the edges of W, it has fewer frustrated triangles than expected: 168 against 194 ± 12.6 (z = −2.06). The p-value is empirical, not derived from z: 26 of 1000 permutations reached 168 or fewer, p = (1 + 26)/(1 + 1000) = 0.027, one-tailed. Limits: a single test; triangles are not independent; the symmetrization of W is provisional. Measured with the instrument's default sampling at n_runs of 1000, 5000 and 20,000, N_eff equals n_runs for this W and for five sign-permuted nulls: no orbit is reached twice. At N = 146 the instrument is at its ceiling, and N_eff does not distinguish W from the nulls. *[Source: `registers/REG_ckm_W_fourforums_v8n_2026-10-23.md`.]*

### 5.3 What §5 Establishes

The estimator (§4.3) is unaffected, because it measures the diversity of whatever W it is given. On the repository corpora, the sign from opposition markers is not separated from a permutation null. On the debate corpus, with the sign from annotator votes, W has fewer frustrated triangles than an edge sign-permutation null, in one test. Cascade distributions, directional flow and sustaining nodes, stated as predictions in earlier versions, wait for conditions under which they can be measured (§9.5).

---
## 6. Formal Testing Suite — What the Instrument Does, and What Backs It

The live series of §7 observe the instrument in a channel with language models. They are not reproducible, and they back nothing: they are reported as tests of the instrument, framed and dated (§7). This section is the backing. It is deterministic, runs without network access or language models, and anyone with the repository can re-run it (`python -m pytest tests`, run serially).

Each paragraph below states something the instrument does, as §4 declares it, and the test that holds the code to it: what the test fixes, what it varies, its control — the case without which the assertion would be empty — and whether it can fail. A test here does not verify mathematics. It verifies that the code does what the algebra or the construction says; if it fails, the instrument is doing something other than the mathematics, not the reverse. Likewise, a live run in which something did not happen is not evidence against the instrument: what the instrument does, and under which condition, is what this section states.

### 6.1 The estimator: N_eff and D_ckm

`tests/test_neff_y_frontera.py`. The expected values are computed by hand from the basin masses, not by calling the functions under test. N_eff of k equal masses is k (k = 1, 2, 5, 17). A distribution with one basin of mass 0.9 and nine of 0.1/9 gives N_eff between 1 and 1.3, not near 10. On synthetic symmetric W (entries uniform in [−1, 1], fixed seeds, N = 10–12), `count_attractors` returns 1/Σm² over the masses that `basin_masses` returns; the control asserts that this value differs from the number of orbits, so the test cannot pass on a count. `d_ckm` is 1 − ln N_eff_t / ln N_eff_0, checked on hand values (0, 0.5, 1, −0.5) and end to end from the masses of two different W; it returns None, not 0, when the baseline is ≤ 1 or absent. Masses sum to one, are reproducible with the same seed, and a period-2 orbit reached through either phase is one basin. The counting form is kept as `deprecated_d_ckm` and tested as such, so the two quantities cannot be confused.

### 6.2 The dynamics: period, orbit and the classes of pairs

`tests/test_pares_por_orbita.py`. On 30 symmetric W with Gaussian entries (N = 10, seed 2) and random σ, `relax_orbit` ends in period 1 or 2 [Goles-Chacc et al., 1985]. The test verifies the assumption, it does not claim the proof. Continuous entries almost never give h = 0 exactly, so this test does not exercise the tie rule, and no test in this file fixes it: an isolated node, whose h is always 0, gives period 2 whether it keeps its state or flips. The tie rule, and how the code evaluates it on W with rational entries, are measured by the driver of §4.1.2.

The classification of declared pairs over an orbit (§4.2.2) is fixed by construction. The three classes — accepted, expelled in every phase, torsion — partition the pairs that σ_prompt declared active, and no other pair. They do not depend on the order of the phases or on a phase listed twice. At a fixed point torsion is empty and the expelled pairs are exactly those of the single-phase rule, checked on 50 random (σ_prompt, phase) pairs (N = 6, seed 0). On a real period-2 orbit built by hand, torsion appears.

### 6.3 Presence alone: no negative weight

`tests/test_teorema_presencia.py`. With presence alone there is no negative weight, hence no frustrated triangle and T(W) = 0, where T(W) is the number of frustrated triangles of W (§4.1.1); the proof is one line, and the file says what it tests: *"it does not verify the mathematics: it verifies the instrument"*. The cases are the paths that could break it — the flag `force_w_pos` applied to texts that do carry markers, and texts without markers. The control is half of the test: the same corpus, with markers and without the flag, must give negative weights, or the other assertions would hold on a W that never could have had one. The forced W is marked in the trace (`rebuild_debug_force_w_pos`) and in the declaration, so it cannot pass for a natural one.

### 6.4 The producer: the declared extraction

`tests/test_declaracion_ejecutable.py` runs one small fixed example per operator against the declaration, and `tests/test_analizador_S0.py` compares the analyzer with an oracle. The declaration these tests hold is **v2** (`docs/defs/DECLARACION_extraccion_W_v2.md`, 18 Oct 2026). Operator 5 keeps only terms present in at least two units (`min_df = 2`). Operator 7 matches a marker as a whole word on NFC-normalized text: `but` inside `distribution` no longer marks opposition, `but` on its own does. §4.1.6 states v2 and dates v1 (substring, without NFC, no `min_df`); the measurements dated before 18 Oct 2026 were made under v1 and are reproduced from its frozen copy (`process/`), not from the current code.

Other examples fixed as conditions, not as defects: NFC and NFD forms of the same word give the same token; a stopword is removed before bigrams are formed, so `control of guns` gives `control guns`; W has zero diagonal, is symmetric, lies in [−1, 1] and has max |W| = 1. The analyzer reproduces the earlier scikit-learn configuration list for list, in order, on 18 edge texts, on the real texts of four corpora (at least 80) and for n-gram lengths 1 to 3. On two texts — a word in NFD and letters outside the Spanish–English class — the test requires that it **not** reproduce it: the earlier pattern truncated them silently (`português` → `portugu`), and the current one does not.

### 6.5 Calibration: when `calibrate` separates

`tests/test_calibrate_mecanismo.py`. `calibrate` works on a copy: the W it receives comes back unchanged, bit for bit. The collapsed end is W with every off-diagonal entry equal to the scale of W, max |W|; the path is W_λ = (1 − λ)·W + λ·W_collapse. The margin is D_ckm at λ = 1 minus D_ckm at λ = 0, and the latter is 0 by construction. Since D_ckm(λ = 1) = 1 − ln N_eff(W_collapse) / ln N_eff(W), **`calibrate` separates if and only if N_eff(W) > N_eff(W_collapse)**, both sampled with the same n_runs and seed. Under the reference measure the exact counterpart of N_eff(W_collapse) is F(N), in closed form (§7.2), so the condition is N_eff(W) > F(N). The threshold is the midpoint of the margin, and it lies strictly between the two ends.

The suite fixes both sides of that condition. A synthetic W with mixed signs (N = 12, entries uniform in [−1, 1], seed 0, n_runs = 120) separates: state `calibrado`, positive margin, a threshold in (0, 1). A W that already is the collapsed end, where λ = 0 and λ = 1 are the same matrix, does not separate, and no threshold is invented: state `no_calibrado`, with its cause, and empty values. So does an all-zero W, which has no scale. "Ran and found no separation" (`no_calibrado`) and "did not run" (`nulo_calibrado`) are distinct states, and a test requires that they never collapse into one. The whole curve, the conditions and, when the curve is not monotone, its maximum and where it falls travel with the record; the same seed gives the same record.

So a calibration that does not separate is the statement N_eff(W) ≤ F(N): a property of that W, and of the producer that made it. It says nothing about the instrument. The condition under which the instrument separates is the one above.

**The collapsed end is not the floor of diversity.** Under the reference measure the collapsed end gives F(20) = 2.612244, while the bound of §4.3.1 puts the floor near 2 when the self-conjugate mass κ is small. The calibration path of the 16 W of series 2 with a `calibrate` curve (the 14 of attempts 2–4, §7.2, and the 2 of attempt 5) was enumerated exactly (5 values of λ each, 80 enumerations, each checked against `relax_orbit`): the collapsed end is the minimum of N_eff in none of them, the minimum lies at λ = 0 in 11, and in 9 of the 16 the exact N_eff_0 lies within 0.01 of the floor its κ allows (10 with the float64 step, dated). A W already at its floor cannot be more diverse than the collapsed end, so `calibrate` does not separate on it. *[Sources: `experiments/curva_exacta_calibrate_16W.py`, `experiments/espacio_hasta_el_piso_16W.py`, 4 Nov 2026, re-run 6 Nov 2026.]*

### 6.6 The threshold COCO uses

`tests/test_vara_del_coco_caso1.py`. The calibration record is written by hand into the configuration, with the `w_sha` each case needs, so what is measured is where COCO takes its threshold from — the mechanism, not whether `calibrate` separates on a corpus. Without a record, COCO uses the declared defaults (`D_CKM_THRESHOLD`, `FRAC_REC_MIN`; the test reads them by name), and the panel says so: `DECLARED`, with its cause. With a record of the W it judges, the threshold is `MEASURED` and names that W. When only one of the two thresholds was measured, the panel says `mixed` and does not call it calibrated. When a calibration that separated is followed, on a new W, by one that does not, COCO falls back to the declared default and does not keep the old W's number. A record of another W is never used.

### 6.7 One sampling for the three cases

`tests/test_un_solo_muestreo_para_los_tres.py`. Monitor, COCO and `calibrate` sample σ₀ with the same function and read n_runs and seed from one place (`CKMlandscapeConfig`). Without a declaration the three read the same pair, and changing it in the configuration moves all three. A value of its own for one case is accepted only with whoever declared it (`declared_by`), moves only that case, appears in the panel and survives reloading. An undeclared value, an unknown case or an invalid value is rejected.

### 6.8 The two Δ

`tests/test_delta_compresiones_coco.py`. Monitor's `Δ_r_pares` is identical, panel by panel, with and without COCO running. The guards require that pairs were actually metabolized (Σ `Δ_r_pares` > 0) and that COCO actually compressed, so the comparison cannot pass on an empty case. COCO is born with zeros. Without compression its `Δ_r_compresiones` equals Monitor's; after a compression the two diverge and the compressed part persists. `observe` does not modify the matrix it receives. Two of these tests are weaker and are declared as such: one skips itself when the synthetic W does not compress, and one is textual (it checks that `evaluate` does not mention `delta_state` in its source).

### 6.9 Verification drivers

The drivers in `experiments/` measure properties of the instrument against exact references. Their results are stated where the paper uses them (§4.1.2, §4.3.1, §4.3.2, §7.2).

| driver | what it verifies | reference or control |
|---|---|---|
| exact enumeration (§4.3.1) | N_eff against the exact basin volumes of all 2^20 states, three N = 20 corpora | full enumeration, uniform measure |
| `piso_del_colapso.py` | N_eff of the collapsed landscape, F(N), in closed form | enumeration of all 2^N states, N up to 21 |
| `simpson_en_las_curvas.py` | the plug-in bias of N_eff and the interval of the margin | Simpson's unbiased estimator; the delta method |
| `margen_exacto_14W.py` | the exact margin of a W, with the exact step and with the code's step | enumeration checked against `relax_orbit`, 500 of 500 states per W |
| `epsilon_del_empate_16W.py` | that ε of the tie rule lies between the rounding error and the smallest exact nonzero field | exact field in integers over the common denominator, all 2^20 states of the 16 W |
| `simetria_neff_dos.py` | the bound N_eff ≥ 1/(κ² + (1 − κ)²/2), and the parity of n_runs | all W with entries in {−1, 0, +1} for N = 2–5; the sharper form against F(N) |
| `torsion_lo_que_queda_afuera.py` | which pairs enter `Δ_r_pares` over an orbit | the collapsed landscape with even N (4–20) |
| `driver_cpe_rango_neff.py`, `cpe_0e042ac_vs_head.py` | the stability of N_eff under seed and extraction parameters | re-run at the commit of the original run, and at the current extraction |

The bound of §4.3.1 assumes that `sample_s0` chooses the active nodes uniformly (`sampling_mode = "uniform"`, the mode used in this paper). Under `weighted` sampling the choice is not uniform and the argument does not apply; `boltzmann` sampling is not used in this paper and was not examined.

### 6.10 Limits

- A test verifies what its author encoded. For this section, the files named in §6.1–§6.8 and the code they exercise were read whole: assertions, fixtures and controls. The other files of the suite and the drivers of §6.9 were not re-read for this version.
- Some tests skip themselves when a corpus file is absent, and one skips when its synthetic case does not reach the mechanism. A skipped test cannot fail.
- Some tests are textual: they search the source for a name. They do not see a copy under another name, and they say so.
- The tests of the channel and the devices (`tests/`, 12 files; `iap_chatroom/tests/`, 34 files) test the conditions of §7, not the measurement, and are not described here.
- Last full run: 29 Oct 2026, in one environment (a GitHub Codespace): 910 items collected from 812 test functions in 50 files; 903 passed, 7 expected failures (strict), 0 failures. On 5 Nov 2026, twice, on a 2-core Codespace: 972 collected, 965 passed, 7 expected failures, 0 failures. On 6 Nov 2026, same environment: 979 collected, 972 passed, 7 expected failures, 0 failures. Latest: 27 Nov 2026, same environment (Python 3.12.1, pytest 9.1.1, numpy 2.4.6, 2 CPUs): 1216 collected in 76 files, 1203 passed, 6 skipped, 7 expected failures, 0 failures.
- The computation has representations below the code: finite decimals, the order in which libraries perform operations, the machine. Each number is reported with its environment. These layers are declared, not pursued: a difference is examined only where a central claim depends on it. One did: the claim that the code implements the declared tie rule, which float64 broke in 5.1–21.5% of the states. It is now evaluated with a declared tolerance (§4.1.2), and the change moved no sign. Verifying the code against the mathematics in general is outside the scope of this paper.
- Exact references exist only up to N ≈ 21. Above that, no sampled quantity has an exact check (§4.3.1).

---

## 7. IAP Testing Series (live)

*Live tests of the instrument on dynamic W (§4.2), in a shared channel with AI devices. They are testing, not experiments: each run tests the instrument as it was on its date, and its observations hold in that frame. The current case comes first; earlier cases follow, going back.*

### 7.1 Series 2 — the current case: `serie2_caso3` (18 November 2026)

**The channel.** The IAP Chatroom is a shared channel (FastAPI + Gradio, with a FastMCP server exposing eight tools: join_channel, send_message, get_messages, get_clock, get_clock_log, get_monitor_state, get_firma, leave_channel). Every message is delivered to every connected device, without routing or filtering. **Free will** (here: the device decides when to act): each AI device runs its own continuous Observe → Decide → Act loop: a new message and the channel's tick are part of what it observes, not triggers, and in each cycle it may publish, leave the channel, or do nothing. CKMMonitor observes passively: it accumulates every message into CorpusService (W) and BehaviorGraph (G) without publishing.

**The case.** Four devices, each a different model: A `gpt-oss-120b` and C `gpt-oss-20b` (Groq), B `gemini-3.5-flash-lite` (Gemini), D `allam-2-7b` (Groq). They are genuine devices: no agent skin and no project context; each receives a common block describing the channel and a partial prompt with its own perspective on one open question with no right answer, in English. No coordinator and no seed; the corpus starts empty. The first W waits for 30 device texts; after that W is rebuilt every 10 texts, or earlier when a structural criterion asks for it (D_ckm^Monitor rising over three consecutive evaluations within one W cycle; `CorpusService.should_rebuild`, n = 3). N = 20 nodes. Duration 1205 s.

**The instrument on that date** (commit `cebe655`). One engine for Monitor, COCO and `calibrate` (§4.2.3). Every W, the first included, passes through `calibrate`. COCO compresses its own representation when D_ckm^COCO reaches its threshold **and** frac_rec = N_eff / N_eff_0 falls below its minimum (`COCO._classify_zone`); this is what §7 calls COCO's rule. When `calibrate` gives no thresholds, the declared values are D_CKM_THRESHOLD = 0.2483 and FRAC_REC_MIN = 0.7076. Each evaluation records where its threshold came from, and whether N_eff_0 lies below F(N) (`below_collapse_floor`).

**Machine and stack.** Python 3.12.1, Linux 6.8.0-1070-azure (x86_64, 2 CPUs), numpy 2.4.6, scipy 1.17.1, fastmcp 3.4.4, gradio 6.20.0, groq 1.5.0, google-genai 2.11.0. The stack is recorded apart from the repository, which does not fix it; the models are third-party services whose behavior is not versioned here.

**What the run measured.** Corpus of 90 texts, 7 W cycles, 61 COCO evaluations, no compression. N_eff_0 lay between 2.011 and 2.078 in all 61, below F(20) = 2.612244, the N_eff of the collapsed end of the calibration path (§6.5); the instrument reported that condition in each evaluation, and the threshold in force was the declared 0.2483 throughout. The largest D_ckm^COCO was 0.039. Re-applying COCO's rule to the trace (`tools/measure/measure_coco_firing_rule.py`, which imports the rule instead of rewriting it) agrees with the record in 61 of 61 evaluations. *[Source: `registers/REG_iap_serie2_caso3_v1.md`.]*

### 7.2 Series 2 — earlier runs, going back

The same case design as §7.1. Device D was `qwen3.8-27b` up to 16 November and `allam-2-7b` after; device B was `gemini-2.5-flash` in attempts 1–2.

| Run | Date | Texts | W | COCO evaluations | Compressions | `calibrate` separated | N_eff_0 | Source |
|---|---|---|---|---|---|---|---|---|
| `serie2_caso2` | 17 Nov 2026 | 135 | 11 cycles | 106 | 0 | in none | 1.998–2.061 | `REG_iap_serie2_caso2_v1` |
| `serie2_caso1` | 16 Nov 2026 | 71 | 5 cycles | 42 | 6 | in every cycle (thresholds 0.186–0.310) | 3.5–10.5 | `REG_iap_serie2_caso1_v1` |
| attempt 6 | 6 Nov 2026 | 64 | 4 | 35 | 0 | 0 of 4 (exact margins −0.372 to −0.267) | 2.013–2.022, exact (3 of 4 W) | `REG_iap_serie2_caso0_intento6_v1` |
| attempt 5 | 29 Oct 2026 | 40 | 2 | 11 | 0 | 1 of 2 (exact margins −0.332 and +0.4915); its thresholds were not used | 6.609, exact (2nd W) | `serie2_caso0_intento5_log.json` |
| attempt 4 | 27 Oct 2026 | 94 | 7 | 65 | 0 | 0 of 7 | see below | `REG_iap_serie2_caso0_intento4_v1` |
| attempt 3 | 22 Oct 2026 | 56 | 4 | 27 | 0 | 1 of 3 by sampling; exact margin negative | see below | `REG_iap_serie2_caso0_intento3_v1` |
| attempt 2 | 21 Oct 2026 | 80 | 6 | 51 | 0 | 0 of 4 | see below | `REG_iap_serie2_caso0_intento2_v1` |
| attempt 1 | 20 Oct 2026 | 13 | 0 | 0 | — | — (61 provider `413` errors; the first W was not reached) | — | `REG_iap_serie2_caso0_intento1_v1` |

In every run in which COCO evaluated, re-applying its rule to the trace agrees with the record: 106 of 106 (case 2) and 42 of 42 (case 1), where the six compressions are exactly the evaluations in which the rule held.

*Attempts 2–4.* The collapsed end of the calibration path does not depend on W. Under the reference measure (§4.1.5) its N_eff is exact: 2 for odd N, and for even N, F(N) = 1 / ((1 − 2.5/N)²/2 + 2·(2.5/N)²/C(N, N/2)), which gives F(20) = 2.612244; this was checked against exact enumeration of all 2^N states, with no discrepancy for N up to 21. For the 14 W with a `calibrate` curve in attempts 2–4, enumeration of all 2^20 states (with the tie rule with ε, 6 Nov 2026) gives exact N_eff_0 between 2.013 and 2.463 and an exact margin negative in all 14, from −0.373 to −0.065. The one separation by sampling (attempt 3, W `bdb98f5b`, margin +0.011418 at n_runs = 200) has exact margin −0.065339 and exact N_eff_0 = 2.4628, below F(20), which lies inside the 95% interval of its sampled N_eff_0 [2.274, 2.684]. *[Source: `experiments/margen_exacto_14W.py`.]*

*Attempt 6.* At n_runs = 200, three of its four W sent the 200 samples to the same vector of basin counts ([102, 97, 1]), so their sampled curves are identical bit for bit although their exact N_eff_0 differ (2.013, 2.022, 2.018): the resolution of the estimator at that n_runs on these W.

### 7.3 Series 1 (July – October 2026)

Cases 0.4 to 0.15, frozen. Each holds on its date.

| Case | Configuration | Observation |
|------|--------------|-------------|
| 0.15 | BehaviorGraph G integrated | a device refused to fabricate from an empty channel |
| 0.14 | rerun of 0.13 | the sentinel recognized; an identity leak documented |
| 0.13 | 3 devices, OP_SILENCE sentinel | 52% of published texts were unrecognized silences |
| 0.12 | 3 devices (Sonnet, Groq, Haiku) | Jaccard 0.818; coupled silence |
| 0.11 | two skins | FabricationService triggered on a duplicated output |
| 0.10 | AgentDeviceSkin, 2 devices | an 86-character cut, no causal chain identified (GAP) |
| 0.9 | heterogeneous providers, staggered join | provider behavior under load |
| 0.5–0.8 | varied providers, join sequence | channel dynamics, timing |
| 0.4 | 2 AI devices, ODA loop | first autonomous interaction in the live channel |

**Case 0.12 — silence.** One device's skin ran only when another device's new message arrived. When the other chose `OP_SILENCE`, no message arrived and the first stopped running: the final silence was coupled, not independent (`registers/REG_iap_caso_12_v1.md`). It was observed in the channel logs, not in W: CKM does not register silence, since with no text there is no σ and non-co-occurrence is not represented (§4.1).

### 7.4 What the Series Does Not Establish

Each run is a distinct live interaction, with third-party models, on the instrument as it was on its date. The runs are not reproducible and are not comparable with one another; nothing in this section is replicated, and no observation is promoted to a premise (§4.2.4). Decisions of the devices (leaving the channel, publishing or not) are the models' and are not attributed.


## 8. Discussion

### 8.1 What CKM Measures That Existing Instruments Do Not

Behavioral metrics for multi-agent systems typically measure what individual
agents produce — output volume, task completion, response latency — or
whether agents agree with each other, via semantic similarity or embedding
distance. These measurements are valid for what they target. They do not
capture the structural state of the shared knowledge field: the pattern
of co-dependencies between active concepts, the directional flows of
citation and argument, the distribution and diversity of stable attractor
states accessible to the field as a whole.

CKM measures the geometry of that structure. c(S) measures alignment between the active state and the weight structure of the field. N_eff = 1/Σm_i² measures effective attractor diversity over basin masses — the convergent estimator; the count-based distance was the path to establishing it. Cluster frontier coercivity measures structural resistance to state reversal. These are structural quantities — they describe the landscape, not the content.

*[AUTO-3 — see Appendix A]*

What can be stated: these quantities are not derivable from behavioral
or semantic similarity metrics alone. Whether they are informative under
the conditions of real deployment remains an empirical question beyond
the scope of this work.

### 8.2 The observe() Tension

The function implementing the O phase of the ODA cycle is named
`_observe()`. The name is technically accurate — the function collects
field state and channel history without modifying either. The discomfort
with the name, documented during development, has a precise source.

"Observe" implies a subject-object separation: an observer external to
what it observes. The IAP series produced evidence that this separation
does not hold in the channel: a human connecting via the Gradio interface
without publishing any message was registered as n_agentes=4. Presence
in the field was recorded by the act of connection, before any content
exchange.

The name captures what the function does. The discomfort is with what
the name implies — that observation is separable from the field being
observed. One observation of a counter does not settle that; it is recorded as the reason for the discomfort.

This is not a deficiency in the code. It is information about where the
observation metaphor runs out in describing what CKM actually measures.
The instrument measures traces of contact, not observations by a
detached observer.

### 8.3 D_ckm Negative Values

D_ckm = 1 − ln N_eff_t / ln N_eff_0 is negative when the landscape has more effective basins than at its baseline: diversity grew. The sign is direction, not deficiency, and it is read per instance: D_ckm^Monitor and D_ckm^COCO have different baselines (§4.3.1) and can carry different signs on the same evaluation. *[AUTO-10 — see Appendix A]*

### 8.4 Current Conditions

**Scale:** the working corpora are small (N = 20–32 nodes; 7–24 texts in
§4.3.2). What is constrained is the interpretability of both instances of D_ckm and of c(S) as
field-level quantities at that scale. The ~128 associative minimum of
classical Hopfield networks is not the applicable reference: it governs
Hebbian storage of uncorrelated patterns, and CKM stores no patterns (§2.3). CKM's own effective minimum is undetermined and depends on corpus
composition rather than on N alone. Scaling the corpus is required before
drawing strong conclusions about field-level dynamics — as a condition of
this corpus, not as a deficit against an external threshold.

**Sampling:** attractor counts converge only once the smallest basin has been sampled, and the sign of
the count-based distance could invert under seed or n_runs alone in the regime where
series 1 was run. Basin masses do converge; at n_runs = 1000, N_eff varied within ±1–5% across three seeds in one IAP case (three W), and its range across 10 seeds in three repository corpora is 7–9% (§4.3.2).
The instrument's declared defaults are n_runs = 200, seed = 0 and the reference
measure of §4.1.5. Quantities reported from counts are directions under stated sampling.
*[Verified: REG_seleccion_nodos_desempate_v1 §8; REG_orbitas_conjuntos_invariantes_v1.]*

**Extraction:** what exists in W is decided before any measurement, by the
producer. It is declared in §4.1.6, and its effect on N_eff is measured in
§4.3.2. Results produced before the declaration hold in the frame of the
extractor of their date.

**ZERO_SHOT condition:** all IAP cases of both series ran with CorpusService starting
empty. W emerged from channel interaction, not from pre-loaded content.
Results reflect corpus-emergent dynamics under this condition. Behavior
under pre-loaded W (ZERO_SHOT=False) has not been tested and may differ.

**Uncontrolled variables:** TinkerBellucio (Sonnet 4.6) carried project
memories, AWARENESS protocol, and Anthropic system configuration throughout
the series. Provider heterogeneity across cases was not controlled.
Cross-case comparisons in the IAP series must account for these conditions.

**Representation gap:** how cohesive knowledge is represented — what
form the field state takes beyond the operational quantities c(S), N_eff, and cluster frontier coercivity — remains undefined. Hysteresis is
the only fully defined property of cohesive knowledge in the current
model. This is an open theoretical gap, not a deficiency of the
implementation.

**COCO:** COCO, which compresses its own representation of the field, is implemented,
verified in unit tests and test drivers, and ran live in series 2 (§7.2). Whether the field can know itself — not as a thermostatic
function but as the emergent property of real contact between agents —
is a conceptual gap the model names and preserves. It is not addressable
by further implementation without first resolving what form that
self-knowledge would take.

### 8.5 The Landscape Driven Devices Framing — What It Does and Does Not Claim

The LDD framing proposes that some AI devices behave as Landscape Driven
Devices: field geometry co-determines their trajectory in the semantic
field alongside any declared goal — not in replacement of it. A device
may retain an explicit objective while its inference orientation is shaped
by the geometry of the shared field.

OPERADOR_STOP_COCO — executed by COCO on its own representation of the field — is
one instance of this mechanism: COCO compresses its own `Δ_r_compresiones`
by α ∈ [0.05, 0.30], changing the landscape it evaluates on (W + `Δ_r_compresiones`)
without altering W, Monitor's `Δ_r_pares`, or the device's declared goal. What
changes is COCO's representation of the field, not the field; the goal persists.

The motivation is structural analogy with Thirumalaiswamy et al. (PNAS,
2025): foam systems following fractal paths (D_f ≈ 1.45) in configuration
space driven by landscape geometry, not thermal activation.

CKM provides the instrumentation to detect and characterize this: c(S)
gradients, N_eff over basin masses, cluster frontier coercivity. Whether specific
devices in the IAP series behaved as LDDs in this sense was not analyzed
under controlled conditions. The framing is proposed; it is not verified
in this work.

Attractor count, coercivity, and basin geometry are distinct dimensions
of the same landscape — not three measures of the same scalar. Their
formal relation is open.

*[AUTO-4 — see Appendix A]*

### 8.6 Knowledge Representation and the Cohesive Turn

Knowledge representation (KR) is the branch of AI concerned with designing
computable abstractions of what the world contains, so that machines can
reason about it. The emphasis on *abstraction* is not incidental: a
representation is not the thing represented, nor its dynamics — it is what
references both.

The field's arc runs from Quillian's semantic networks [Quillian, 1968], which encoded
meaning as labeled associations between concepts, through Minsky's frames
[Minsky, 1974], which added structured slots and defaults, to description logics
and ontologies [Levesque & Brachman, 1987], which formalized the
expressivity/tractability tradeoff: the richer the representation, the
harder to reason over it.

The persistent assumption across these traditions: knowledge is
*propositional*, and its representation is *static*. Smith [1985] made
this explicit: any intelligent process contains structural ingredients
that both an external observer reads as propositional knowledge and play
a causal role in producing behavior — independent of that reading.
The representation does real work, not just descriptive work. But it
remains a fixed artifact applied to a world that changes.

CKM does not propose a better static representation. It asks a different
question: not *what structure holds cohesive knowledge* but *what does the
field do under perturbation*. Representing knowledge and measuring the field
are, in this work, two perspectives on the same thing.

The Cohesive Knowledge Model is a knowledge representation in the
classical sense — computable abstraction, captures external information,
applicable to complex problems. The additional constraint is cohesion:
information whose internal dependencies form a measurable field, one
with attractors and basin masses that respond to interaction.
Representing that requires tracking field response, not only field
structure.

*[AUTO-5, AUTO-14 — see Appendix A]*

---
## 9. Conclusions and Future Work

### 9.1 What This Work Establishes

CKM is an instrument for measuring the geometry of a co-occurrence landscape. What it establishes, by class:

| Class | Item | Status |
|---|---|---|
| Estimator | N_eff over basin masses converges at a rate rare basins do not control; counts converge only once the smallest basin is sampled | Verified against exact enumeration (N = 20, three corpora; 8 Sep 2026, extraction v1, dated in §4.3.1) |
| Estimator | Stability under extraction parameters | Declared as a range: highly sensitive on 7–24 texts (§4.3.2) |
| Formal property | F1 hysteresis, F3 k-core reversibility, F4 interior density | Verified on W ≥ 0 snapshots (§4.1.5) |
| Measurement | Sign from opposition markers (repository corpora) | Not separated from a permutation null (§5.2) |
| Measurement | Sign from annotator votes (fourforums, N = 146) | Fewer frustrated triangles than an edge sign-permutation null, one test; N_eff at the instrument's ceiling (§5.2) |
| Formal property | N_eff ≥ 1/(κ² + (1 − κ)²/2), so N_eff ≥ 2 when self-conjugate mass κ ≤ 2/3 | Proved; bound tight; exhaustive search for N ≤ 5 (§4.3.1) |
| Measurement | Separation of `calibrate`, exact margin by enumeration | 0 of 14 W in attempts 2–4; 1 of 2 in attempt 5, whose thresholds no COCO used; 0 of 4 in attempt 6, sampled and exact verdicts agreeing (§7.2); it separates if and only if N_eff(W) > F(N) (§6.5) |
| Measurement | COCO's rule (§7.1) re-applied to the trace of each live run | Agrees in every evaluation: 106 of 106 (case 2), 42 of 42 (case 1, six compressions), 61 of 61 (case 3) (§7.1, §7.2) |

One hypothesis was falsified: H_STOP (monotonicity of the count-based distance under STOP)
did not hold; it was reformulated in terms of the attractor count before the intervention, not of that distance.

*[AUTO-6 — see Appendix A]*

### 9.2 What the Infrastructure Establishes

The following services are operational. The test suite and its result are recorded with the frozen release cited in Code Availability.

- **COCO** (coco.py): computes β_i and β_collective from the history of expulsions, as observations (§4.2.3). Executes OPERADOR_STOP_COCO — compresses `Δ_r_compresiones` by α ∈ [0.05, 0.30] — when D_ckm^COCO crosses a threshold. The firing rule is verified by a sweep over threshold values against known D_ckm inputs. Threshold values are set by calibration, which, as in any instrument, is performed whenever the conditions of use require it — for a given corpus, unit or regime — and not once for every possible case. Calibration is implemented as a mechanism of the instrument, and whether it calibrates is itself verified. The calibration record lives in the Config, signed with the W it calibrated, and from attempt 4 the first W is calibrated too. It has run on the live IAP channel in attempts 2–6 and cases 1–3 of series 2. The one separation registered by sampling in attempts 2–4 (attempt 3) lies within the noise under its declared conditions, and its exact margin is negative; in attempt 5 one of two calibrations separates by exact margin, and no COCO used its thresholds; in attempt 6 none of four separated, and the sampled and exact verdicts agree (§7.2). D_ckm is computed by three instances: Monitor, COCO and `calibrate` (§4.3.1).
- **FabricationService**: being rewritten from the fabrication index already used by MonitorService and COCO — the fraction of nodes a text declares active that relaxation expels. Further detection is analyzed on the rewritten service.
- **Firma_CKM**: certifies structural trace (six canonical fields) — analogous to a notary, not a Certificate Authority.
- **WVersionManager**: lightweight trace — records when W changed, enables sha256(W_momento).
- **IAP Chatroom**: FastAPI + Gradio, MCP server (8 tools), n_agentes detection including passive human presence.
- **Human device interface** (`iap_chatroom/ui_gradio.py`, served at `/ui/`): the way a human takes part in the channel. A human joins the same channel as the AI devices, reads and publishes messages, and is shown the instrument's state record (`get_state`) and the Firma, as JSON.
- **Tracking GUI** (`tracking/`): a graphical tool for following a run. It is a separate process that only reads the trace a run writes, during the run or afterwards, and plots each recorded quantity against the evaluation index; it does not touch the instrument. Each graph scales its own axis, with a switch to a common one, and a run can be exported as a static HTML page (e.g. `docs/tasks/TRACKING_serie2_caso3_18nov2026.html`). It is available to anyone, a reviewer included, who wants to inspect a run without reading its JSON.
- **COCO's rule against the trace** (`tools/measure/measure_coco_firing_rule.py`): a command that re-applies COCO's rule (§7.1), imported from the code rather than rewritten, to the trace of any run, evaluation by evaluation, and lists every disagreement between the rule and the record. It measures; it regulates nothing.
- **MonitorService**: accumulates `Δ_r_pares`; trace_ip (*trajectory inflection point*: the moment in a trace where accumulated interactions change distributional pattern) identified as a formal concept.

These services constitute a working implementation of a structural field
measurement layer for multi-agent systems. They are a research instrument
whose calibration is documented, not a product.

### 9.3 Preserved Conditions

The following are not future work items. They are named conditions the
project preserves as open:

**The representation gap.** No positive definition of cohesive knowledge
exists that is not circular, except hysteresis. The circularity is recorded as
the form of the definition, not as its failure: a circle that does not close
(an open loop of area 0.000862, `REG_octava_ckm_v1`), which with time as an
axis is a helix. That form is not measured here. Hysteresis is the only fully
defined property (§8.6).

**COCO as collective consciousness.** The thermostatic function is
implemented. Whether the field can know itself — not as a thermostatic
service but as the emergent property of real contact between agents — is
a conceptual gap the model names and does not close.

**trace_ip verifiability.** The moment in a MonitorService trace where
accumulated interactions show distributional changes is observable. Whether
a device recognized that moment and acted from that recognition is not
verifiable by the instrument.

**N=32 scale.** The working corpus is small, and CKM's effective minimum
is undetermined — it depends on corpus composition rather than on N alone,
and the Hopfield associative minimum does not supply it (§8.4). All empirical
results carry this qualification.

**Which quantity drives COCO's compression.** COCO triggers on D_ckm^COCO, computed from
basin masses (`services/coco.py`). The two instances of D_ckm are not unified:
their baselines differ by design (§4.3.1).

### 9.4 Convergences by Independence

Three structural convergences were identified retrospectively:

- **IAID (2023) → MCP (November 2024):** Neural Call Protocol converges structurally with MCP. Verifiable from dated working documents.
- **CKM attractor architecture → J-space (Gurnee et al., July 2026):** Shared structural features arrived at independently. *[Observed: structural analogy, not formal correspondence.]*
- **IAID device taxonomy (2023) → "Agents Are Not Tools" (2025):** Same structural problem.

### 9.5 Future Work

**Sign with an external known answer.** The first of these nulls, sign
shuffling over the edges of W on the debate corpus with the sign from crowd
agreement votes, is reported in §5.2. The others remain: exact permutation
with the minimum attainable p-value reported, permutation stratified by
affected pairs, and a degree-preserving null on Δ [Maslov & Sneppen, 2002;
Phipson & Smyth, 2010]. Planted fields give the power curve: whether the instrument would detect
opposition if it were there.

**Hysteresis across cycles of W.** F1 closes hysteresis on a snapshot. It
remains open across rebuilds of W, where N_eff can be followed from one cycle
to the next.

**Absence as a second representation of W.** Presence leaves
non-co-occurrence unrepresented. A representation by absence relative to
expectation (φ, PMI) would give negative weights from the corpus itself,
without lexical markers. An exploratory run, outside the repository
extractor, compared the fraction of frustrated triangles of such W with a
permutation null on the working-reports corpus and two IAP traces, and found
it below the null in the three; it is reported only as a direction, to be
measured with the repository extractor.

**Instrument before field.** Tests of the instrument precede new
field claims: marker matching, SYSTEM messages, stability under a neutral
ingest, declaration of each W (extractor, unit, normalization), and a planted
field whose sign is set when the corpus is generated — a known-answer pattern
for any representation of sign. The fourforums annotation is the external
known-answer corpus for the same question.

**Corpus growth.** Primary constraint on the stability of the landscape
(§4.3.2). The target is not N ≥ 128 — that figure belongs to Hebbian
associative storage — but a corpus large enough for CKM's own quantities to
stabilize; what that requires is open. The NodeExtractor pipeline is
operational; the bottleneck is corpus design.

**Corpus volume for live evaluation.** The re-measurement of N_eff
was executed on recorded texts (NodeExtractor substring correction applied,
Sep 2026). IAP conditions are not reproducible: each run is a distinct
live interaction, not a controlled trial. The in-vivo findings in §7
stand as documented observations from their respective runs. In series 2 the
corpus left the accumulate phase live (attempts 2–6, §7.2; in attempt 1 it stayed at 13 texts); what remains open
is corpus volume at which the landscape is stable (§4.3.2).

**Text unit as a calibration parameter.** CKM defines co-occurrence within
the same text, so the unit decides what co-occurring means and therefore
which W exists. Paragraph and page are typographic units, inherited from
document format rather than from the field. The quantity that orders landscape
collapse is the saturation of distinct pairs — how many possible pairs never
occur — rather than density or tension. A corpus of tweets, a corpus of blog
posts and a corpus of papers do not share a unit, and therefore do not share
a calibration. *[Verified as measurement; the criterion is proposed —
REG_unidad_texto_saturacion_v1.]*

**Behavior-domain graph G.** behavior_graph.py operational; bilingual
termap (English + Spanish) is the first requirement.

**Controlled replication of the "trazable" hypothesis.** Observed n=2,
not under controlled conditions. Requires isolated configuration testing.

**Formal comparison: CKM quantities against J-lens measures.** Current
convergence is structural analogy; direct comparison would confirm or
reframe the relationship.

**Cascades, directional flow, sustaining nodes.** Stated as predictions in
earlier versions, they wait for the conditions under which they can be measured:
N of 50–100 or more for cascades, W with more than two nodes for directional
flow, and a degree-preserving null for sustaining nodes.

**La Simulación Global.** Multi-agent workflows producing real coordinated
output. The IAP series has established the measurement infrastructure;
the next phase is using it on live coordinated tasks with real outputs.

The case has to satisfy a criterion, not merely be larger than the ones run
so far. Objectives and tasks must require sustained coordination
between devices — coordination that cannot be skipped without the task
failing — or the structure must depend on time in a way that carries
consequence: securing seats before they are gone is the illustrative shape,
where the constraint is external to the channel and the deadline is not a
convention of the experiment. What this buys is not volume alone. It is a
sequence that is not predetermined, so that the field is observed while it
forms rather than replayed after the fact, and the accumulation and rebuild
dynamics that the model describes have somewhere to occur.

**Beyond this paper.** Permutation of roles, providers and models in the live
channel without local criterion; an agent skin for swarms of agents; a next
case of series 2; a definition of separation, if one is registered.

**Effective Néel temperature criterion for negative pair elicitation.**
Proposed: sweep β from high to low over W_pos; the temperature at which
T0/T1 separability collapses identifies candidate negative pairs without
editorial bias. The pairs are structural — not assigned. Not verified.
[DEFS §15, Proposed]

---
## Code Availability

The implementation, the test suite, the declaration of the producer (§4.1.6) and the frozen conditions of §4.3.2 and §5.2 are available at the release of the repository `gadanindelamor/ckm-paper` that freezes this version, archived in Zenodo under the concept DOI 10.5281/zenodo.24709991 (https://doi.org/10.5281/zenodo.24709991), which always resolves to the latest version. The result of running the full test suite on that release, with date and environment, is recorded in its release notes.

**Data availability.** The Internet Argument Corpus is not redistributed. It is obtained from its maintainers. The file used is `fourforums_no_parse_2016_05_18.sql` (SHA-256 `70fcdc64140737bb6e1cc541a720dfddf45dab1da4963e21a732c486a0853e14`). It is obtained from https://nlds.engineering.ucsc.edu/iac2/. Only aggregates derived from it are reported.

## Acknowledgments and Disclosure of AI Assistance

This work was developed in sustained interaction with AI systems, a condition described in §3.2. Claude Sonnet 4.6, Claude Opus 5.5, Claude Code (Anthropic) and delamor (the author) took part in the conceptual development, the implementation of the experimental code, the execution and analysis of the series and of the testing suite, the reading of the code against the declarations, the verification of the bibliographic references, and the drafting and editorial revision of the versions of this manuscript. Gemini (Google), GPT (OpenAI) and Kimi (Moonshot AI) took part as external collaborators in exploration, in experiences, and in reviews of the formal documentation. None of the participants was obliged to take part in this experience. The author has reviewed all content, verified all references, and takes full responsibility for the manuscript, including any remaining errors. In accordance with arXiv policy, AI systems are not listed as authors.

---
## 10. References


### Primary Sources — Project Documents

gadanin.delamor. (2023). *MENTIRIS.MORIERIS: Interaction of Artificial
Intelligent Devices based on Neural Call Protocol.* Working documents:
LEONARDO.txt, README (timestamp 7/10/23), Informe_MM.docx.

gadanin.delamor. (2026). *CKM — Cohesive Knowledge Model: Working
Reports v2–v31.* Unpublished. Repository: gadanindelamor/ckm-paper.

### Attractor Networks

Hebb, D.O. (1949). *The Organization of Behavior: A Neuropsychological
Theory.* New York: Wiley.

Hopfield, J.J. (1982). Neural networks and physical systems with emergent
collective computational abilities. *PNAS*, 79(8), 2554–2558.

Ramsauer, H., Schäfl, B., Lehner, J., Seidl, P., Widrich, M., Adler, T.,
... & Hochreiter, S. (2021). Hopfield Networks is All You Need.
*International Conference on Learning Representations (ICLR 2021)*.
https://openreview.net/forum?id=tL89RnzIiCd

### Graph Structure and Criticality

Maslov, S., & Sneppen, K. (2002). Specificity and stability in topology
of protein networks. *Science*, 296(5569), 910–913.

Phipson, B., & Smyth, G. K. (2010). Permutation p-values should never be
zero. *Statistical Applications in Genetics and Molecular Biology*, 9(1).

Goltsev, A.V., Dorogovtsev, S.N., & Mendes, J.F.F. (2006). k-core
percolation on complex networks. *Physical Review E*, 73(5), 056101. *(Not cited in the text.)*

Bak, P., Tang, C., & Wiesenfeld, K. (1987). Self-organized criticality.
*Physical Review Letters*, 59(4), 381–384.

Harary, F. (1953). On the notion of balance of a signed graph.
*Michigan Mathematical Journal*, 2(2), 143–146.

Seidman, S. B. (1983). Network structure and minimum degree.
*Social Networks*, 5(3), 269–287.

Toulouse, G. (1977). Theory of the frustration effect in spin glasses: I.
*Communications on Physics*, 2, 115–119.

Beggs, J. M., & Plenz, D. (2003). Neuronal avalanches in neocortical circuits.
*Journal of Neuroscience*, 23(35), 11167–11177.
https://doi.org/10.1523/JNEUROSCI.23-35-11167.2003

Moretti, P., & Muñoz, M. A. (2013). Griffiths phases and the stretching of
criticality in brain networks. *Nature Communications*, 4, 2521.
https://doi.org/10.1038/ncomms3521

Pázmándi, F., Zaránd, G., & Zimányi, G. T. (1999). Self-organized criticality
in the hysteresis of the Sherrington-Kirkpatrick model. *Physical Review
Letters*, 83(5), 1034–1037. https://doi.org/10.1103/PhysRevLett.83.1034

### Multi-Agent Systems

Zhu, K., et al. (2025). MultiAgentBench: Evaluating the Collaboration and
Competition of LLM agents. *Proceedings of ACL 2025 (Long Papers)*.
arXiv:2503.01935.
https://arxiv.org/abs/2503.01935

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N.,
... & Kiela, D. (2020). Retrieval-Augmented Generation for
Knowledge-Intensive NLP Tasks. *Advances in Neural Information Processing
Systems*, 33, 9459–9474. *(Not cited in the text.)*


### Text Processing (declared extraction)

Bird, S., Klein, E., & Loper, E. (2009). *Natural Language Processing with Python.* O'Reilly.

Nothman, J., Qin, H., & Yurchak, R. (2018). Stop word lists in free open-source software packages. *Proceedings of NLP-OSS*. https://aclanthology.org/W18-2502/

Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. *JMLR*, 12, 2825–2830.

Salton, G., & Buckley, C. (1988). Term-weighting approaches in automatic text retrieval. *Information Processing & Management*, 24(5), 513–523.

Salton, G., Wong, A., & Yang, C. S. (1975). A vector space model for automatic indexing. *Communications of the ACM*, 18(11), 613–620.

Spärck Jones, K. (1972). A statistical interpretation of term specificity and its application in retrieval. *Journal of Documentation*, 28(1), 11–21.

Unicode Consortium. Unicode Standard Annex #15: Unicode Normalization Forms.

### Knowledge Representation

Quillian, M. R. (1968). Semantic memory. In M. Minsky (Ed.), *Semantic Information Processing* (pp. 227–270). MIT Press.

Minsky, M. (1974). *A framework for representing knowledge.* MIT AI Laboratory Memo 306.

Levesque, H. J., & Brachman, R. J. (1987). Expressiveness and tractability in knowledge representation and reasoning. *Computational Intelligence*, 3(1), 78–93.

Smith, B. C. (1985). Prologue to "Reflection and Semantics in a Procedural Language". In R. J. Brachman & H. J. Levesque (Eds.), *Readings in Knowledge Representation* (pp. 31–40). Morgan Kaufmann.

### Knowledge Graph Representation

Speer, R., Chin, J., & Havasi, C. (2017). ConceptNet 5.5: An open multilingual
graph of general knowledge. *Proceedings of AAAI-17*, pp. 4444–4451.
https://doi.org/10.1609/aaai.v31i1.11164

Hogan, A., et al. (2021). Knowledge graphs. *ACM Computing Surveys*, 54(4),
Article 71. https://doi.org/10.1145/3447772

Mohammad, S., Kiritchenko, S., Sobhani, P., Zhu, X., & Cherry, C. (2016).
SemEval-2016 Task 6: Detecting stance in tweets. *Proceedings of SemEval-2016*,
pp. 31–41. https://doi.org/10.18653/v1/S16-1003

Simpson, E. H. (1949). Measurement of diversity. *Nature*, 163, 688.

Hill, M. O. (1973). Diversity and evenness: A unifying notation and its
consequences. *Ecology*, 54(2), 427–432.

Goles-Chacc, E., Fogelman-Soulié, F., & Pellegrin, D. (1985). Decreasing energy functions as a tool for studying threshold networks. *Discrete Applied Mathematics*, 12(3), 261–277.

Ghosh, S., Singhania, P., Singh, S., Rudra, K., & Ghosh, S. (2019). Stance
detection in web and social media: A comparative study. *CLEF 2019*, LNCS
11696, pp. 75–87. https://doi.org/10.1007/978-3-030-28577-7_4

Kawintiranon, K., & Singh, L. (2021). Knowledge enhanced masked language model
for stance detection. *NAACL-HLT 2021*, pp. 4725–4735.
https://doi.org/10.18653/v1/2021.naacl-main.376

### Belief Networks and Contagion

Aiyappa, R., Flammini, A., & Ahn, Y.-Y. (2024). Emergence of simple and
complex contagion dynamics from weighted belief networks. *Science Advances*,
10(15), eadh4439. https://doi.org/10.1126/sciadv.adh4439

### Corpora

Walker, M. A., Anand, P., Fox Tree, J. E., Abbott, R., & King, J. (2012). A
corpus for research on deliberation and debate. *Proceedings of LREC 2012*,
Istanbul.

Abbott, R., Ecker, B., Anand, P., & Walker, M. (2016). Internet Argument
Corpus 2.0: An SQL schema for dialogic social media and the corpora to go
with it. *Proceedings of LREC 2016*. https://aclanthology.org/L16-1704/

### Basins of Attraction

Menck, P. J., Heitzig, J., Marwan, N., & Kurths, J. (2013). How basin
stability complements the linear-stability paradigm. *Nature Physics*, 9(2),
89–92. https://doi.org/10.1038/nphys2516

Daza, A., Wagemakers, A., Georgeot, B., Guéry-Odelin, D., & Sanjuán, M. A. F.
(2016). Basin entropy: a new tool to analyze uncertainty in dynamical systems.
*Scientific Reports*, 6, 31416. https://doi.org/10.1038/srep31416

### Belief Propagation

Yedidia, J.S., Freeman, W.T., & Weiss, Y. (2003). Understanding belief
propagation and its generalizations. In *Exploring Artificial Intelligence in
the New Millennium*, Chapter 8, pp. 239–269. Morgan Kaufmann. *(Not cited in the text.)*

### Landscape-Driven Dynamics

Thirumalaiswamy, A., Riggleman, R. A., & Crocker, J. C. (2025). Slow
relaxation and landscape-driven dynamics in viscous ripening foams.
*Proceedings of the National Academy of Sciences*, 122(47), e2518994122.
https://doi.org/10.1073/pnas.2518994122

### Global Workspace and Interpretability

Gurnee, W., Sofroniew, N., Pearce, A., et al. (2026, July 6).
Verbalizable representations form a global workspace in language models.
*Transformer Circuits Thread*, Anthropic.
https://transformer-circuits.pub/2026/workspace/index.html

Baars, B. J. (1988). *A Cognitive Theory of Consciousness.*
Cambridge University Press. ISBN 0521427436. 448 pp. *(Not cited in the text.)*

### Declared Influences

Shaw, F. (2014). *La otra atención: Notas del trabajo con Michel de Salzmann
(Chandolin, 1993–2000).* Sennin Editores. ISBN 978-987-28459-7-1.

Fremantle, C. (1993). *On Attention.* Indications Press.

---

## Appendix A — Writing Trace

The following entries record moments during writing where an automatic pull was noticed and resisted (see §3.4). Some entries are cited in the text as AUTO-n; the others are kept as trace. The section numbers in each entry are those of the version in which it was written.

**AUTO-1** (§7.4, text retired in v31; entry kept as trace) — tendency to write "demonstrates" for Case 0.15 — resisted. The refusal is documented behavior, not a demonstration of system capability under controlled conditions.

**AUTO-2** (§7.4, text retired in v31; entry kept as trace) — pull to keep the original reading with a softening qualifier. Resisted — the qualifier would preserve the claim while appearing to weaken it. The claim depends on a quantity that does not converge in the regime where it was taken.

**AUTO-3** (§8.1) — pull to write "CKM therefore captures something fundamentally new." Resisted — "fundamentally new" is a claim about the state of the field that would require systematic comparison with existing instruments. That comparison has not been done here.

**AUTO-4** (§8.5) — pull to write "the IAP series provides preliminary evidence for LDD behavior." Resisted — preliminary evidence requires at minimum a defined criterion for what would count as evidence. That criterion does not exist in the current analysis.

**AUTO-6** (§9.1) — pull to write "these results demonstrate CKM's validity as a measurement framework." Resisted — they demonstrate that specific structural properties exist in the tested corpora under stated conditions. Generalizability requires corpora the project has not accessed.

**AUTO-5** (§8.6) — pull to write "CKM resolves the limitations of static KR." Resisted — CKM does not resolve them. It inhabits and structures the space they left open. *(Written in v28; it left with §8.6 in v29 and returns with it in v33.)*

**AUTO-7** (§7.4, v31) — pull to explain the silence with a meaning, the way it was told in conversation. Resisted — the silence is in the channel logs; CKM does not register it; a meaning would be added by the one reading.

**AUTO-8** (§7.4, v31) — pull to present COCO's live connection in series 2 as the answer to the sentence retired in v30. Resisted — the retired sentence was not replaced; the connection is reported as a test condition, not as a correction.

**AUTO-9** (§7.4, v31) — pull to write that the separation in attempt 3 validates `calibrate`. Resisted — one run per attempt; what stands is that it separated, by the margin stated, and what the thresholds would have done. *[12 Nov 2026, after the rule of AUTO-15 was lifted: the exact margin by enumeration (§7.4) is negative for this W, −0.064897. What stands is that sampling at n_runs = 200 registered a separation that the exact computation does not confirm.]* *[27 Nov 2026: with the tie rule with ε, the exact margin of this W is −0.065339 (§7.2).]*

**AUTO-10** (§8.3, v31) — pull to keep the case 0.12 example under the new formula. Resisted — that value was taken with the count-based distance; it does not belong to the current D_ckm.

**AUTO-11** (v32, header) — pull to answer the review point by point as a defense of v31 ("the baseline was right after all"). Resisted — the definition in v31 was wrong as written; the code was read and the text corrected; what v31 got right by accident is not claimed.

**AUTO-12** (§7.4, v32) — pull to keep "the 0 firings belong to the default" because the arithmetic supports it. Resisted — the arithmetic stays; the attribution goes, and the threshold's size against sampling is stated.

**AUTO-13** (§4.3.1, v33) — pull to state that N_eff ≥ 2 for every W because the collapsed extreme has a floor of 2 or more. Resisted — the floor is proven for the collapsed landscape only; the bound for every W is not established here. *[12 Nov 2026: §4.3.1 now proves N_eff ≥ 2 when the self-conjugate mass κ ≤ 2/3; with κ = 1 in a single orbit N_eff = 1, so the bound does not hold for every W.]*

**AUTO-14** (§8.6, v33) — pull to restore the retired section whole because the author decided it returns. Resisted — the claim that the static assumption went unquestioned in the 2023–2026 KR literature needs that literature reviewed; it is left out until then.

**AUTO-15** (v36) — pull to correct the passages that the evidence added after v33 qualifies (AUTO-9, AUTO-13, the ±1–5% figure, the header of §7). Resisted — by the author's rule for this version, nothing is removed or corrected; the evidence is added where it belongs, and what it would correct is listed outside the text for whoever decides. *[12 Nov 2026: the author lifted this rule. The passages it listed were corrected in v41.3, each with its date: the header of §7, §7.2, §9.2, §9.5, the ±1–5% figure (§4.3.1, §7.2, §8.4), the threshold of `calibrate` (§7.4), and the notes under AUTO-9 and AUTO-13. In v41.4 the author kept "relaxation expelled" (§3.5) and the pairs are no longer called rejected: the field does not reject, relaxation expels.]*

---

## Appendix B — Glossary

One line per term, with the section where it is defined or used first. The definitions are the paper's own.

| Term | Meaning | § |
|---|---|---|
| W | Symmetric co-occurrence weight matrix over N nodes, in [−1, +1]; its sign comes from a declared procedure of the producer | 4.1.1 |
| Static W / dynamic W | W treated as a fixed snapshot / W rebuilt from a corpus that keeps ingesting | 4.1, 4.2 |
| Rebuild, W cycle | The moment W changes (weights, size N or nodes); a cycle is the plateau between two rebuilds | 4.2 |
| Producer | Whatever builds W from the source; here, a text pipeline declared operator by operator | 4.1.6 |
| σ, σ₀ | A state of the N nodes in {−1, +1}^N; σ₀ is an initial state sampled for relaxation | 4.1.2, 4.1.5 |
| Reference measure | How σ₀ is sampled: the fraction of active nodes uniform in [0.3, 0.7], then which nodes (`sample_s0`) | 4.1.5 |
| Relaxation, orbit | Synchronous Hopfield update until a fixed point or a period-2 orbit is reached | 4.1.2 |
| Tie rule, ε | When h_i = 0 the node keeps its state; in the code, \|h_i\| ≤ ε | 4.1.2 |
| Basin mass m_i | Fraction of sampled initial states whose relaxation ends in orbit i | 4.3.1 |
| N_eff | 1/Σm_i², the inverse Simpson index over basin masses: the effective number of basins | 4.3.1 |
| N_eff_0 | N_eff at the baseline against which D_ckm is measured | 4.3.1 |
| D_ckm | 1 − ln N_eff_t / ln N_eff_0; positive when diversity falls below the baseline | 4.3.1 |
| D_ckm^Monitor, D_ckm^COCO, D_ckm^calibrate | The three instances of D_ckm, which differ in the W they evaluate and in their baseline | 4.3.1 |
| Plug-in, Simpson | The two estimators of N_eff from the same sample: 1/Σm̂_i² (operative) and Simpson's unbiased form | 4.3.1 |
| κ | Total basin mass of self-conjugate orbits (O = −O); N_eff ≥ 2 when κ ≤ 2/3 | 4.3.1 |
| F(N) | Exact N_eff of the collapsed end of the calibration path under the reference measure; F(20) = 2.612244 | 7.2 |
| W_pos, W_mixta | W built from presence alone (no negative weights) / W with negative weights from a declared sign procedure | 2.3, 4.1.1 |
| Δ | Asymmetric directional dependency matrix, kept strictly separate from W; not to be confused with Δ_r | 4.1.1 |
| c(S) | Cohesion: mean of W_ij·σ_i·σ_j over all pairs; the negative of normalized Hopfield energy | 4.1.3 |
| σ_prompt | The state a text declares: its nodes present (+1) or absent (−1) | 4.1.6, 4.2.2 |
| W_eff | W plus an observer's accumulated deformation: W + `Δ_r_pares` for Monitor, W + `Δ_r_compresiones` for COCO | 4.2.1, 4.2.2 |
| Expelled pair | A pair declared active by σ_prompt with one of its nodes at −1 in a phase of the orbit reached | 4.2.2 |
| `Δ_r_pares` | Monitor's accumulation of pairs expelled in every phase of the orbit; enters W_eff | 4.2.2 |
| `Δ_r_compresiones` | COCO's own copy of the increments of `Δ_r_pares`, compressed when COCO acts | 4.2.1 |
| MonitorService | The impartial observer; sole writer of `Δ_r_pares` | 4.2.3 |
| COCO | Regulates its own representation of the field (`Δ_r_compresiones`), not the field; reborn with each W cycle | 4.2.1 |
| COCO's rule | COCO compresses when D_ckm^COCO reaches its threshold and frac_rec falls below its minimum | 7.1 |
| frac_rec | N_eff / N_eff_0 | 7.1 |
| `calibrate`, W_λ | Measures D_ckm along W_λ = (1 − λ)·W + λ·W_collapse and sets COCO's thresholds | 6.5 |
| Separates | `calibrate` separates when D_ckm at the collapsed end exceeds D_ckm at λ = 0, i.e. N_eff(W) > N_eff(W_collapse), both sampled; under the reference measure the exact counterpart is N_eff(W) > F(N) | 6.5 |
| D_CKM_THRESHOLD, FRAC_REC_MIN | COCO's two thresholds, on D_ckm^COCO and on frac_rec | 4.2.1 |
| `below_collapse_floor` | Reported per evaluation when N_eff_0 lies below F(N) | 4.2.1 |
| `n_runs`, `seed` | Number of sampled initial states and the seed of the sampling; declared defaults 200 and 0 | 4.2.3 |
| CKMLandscapeEngine | The one engine through which Monitor, COCO and `calibrate` relax, sample and estimate | 4.2.3 |
| CKMLandscapeConfig | The declared contract of the landscape: `sampling_mode`, `n_runs`, `seed`, `scale`, and the calibration record | 4.2.3 |
| Firma_CKM | Records the shape of the field at a moment (sha256(W), D_ckm^Monitor, temperature signal, number of agents, timestamp), with no content | 4.2.3 |
| IAP Chatroom | The shared live channel in which devices interact and CKMMonitor observes | 7.1 |
| Device | A participant in the channel, AI or human; each AI device runs its own Observe → Decide → Act loop | 7.1 |
| M.M | *Mentiris morieris*: that there be no distance between what a device declares and what it does | 3.9 |
