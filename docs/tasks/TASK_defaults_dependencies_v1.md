# TASK — los defaults y sus dependencias — v1 — 18 nov 2026 (Opus 5.5)

*De dónde viene: delamor, 17–18 nov, DEFINIDO (`docs/opus/decisiones_en_el_acto.md`, 18 nov 04:08 UTC). Dice: los defaults de todas las variables, al ser dinámicos, se calibran para cada DEPENDENCIA del dinamismo, definida con precisión, independientemente de cuándo corra calibrate. El nombre es "dependencia", no "escala". Es para lo que viene, no una corrección del vivo anterior. El primer caso ya está hecho: el default de COCO por W (texto 39, `3d26b9d`).*

*Va después del texto 40 (el vivo serie2_caso3). No bloquea el vivo.*

> **Corregido el 18 nov, 05:23 UTC / 02:23 GMT−3 (A3), por delamor:** *"lo de las calibraciones de defaults no es para armar e implementar lo que dije conceptualmente. En todo caso habrá que ajustar los defaults en la calibración, y ver cómo se definen los defaults cero, cada vez que se inicia una config, una sesión en un IAP chatroom"*. El alcance queda acotado a dos cosas: **(a)** los defaults que la calibración ajusta, o que debería ajustar; **(b)** los defaults cero, con los que arranca cada config o sesión de IAP chatroom antes de que haya nada que calibrar. El inventario de todo el instrumento queda fuera. Las filas de abajo valen sólo si caen en (a) o en (b).

## Unidad 1 — inventario (sólo medir, no tocar)

Un archivo `docs/tasks/REPORT_defaults_dependencies_v1.md` con una fila por cada default que cae en (a) o en (b). Para (b): cómo se fija hoy cada valor al iniciar una config o sesión de IAP chatroom (de dónde lo lee, si hereda de una sesión anterior, si es una constante). Columnas:

- **dónde:** archivo:línea;
- **valor:** el default;
- **qué gobierna:** en una línea;
- **dependencia:** de qué cantidad del sistema depende su valor sensato (N, N_eff₀, el tamaño del corpus, la medida `sampling_mode`, el número de devices, la duración del vivo…). Si no depende de nada, "fija". Si no se sabe, "no sé" (es una respuesta válida y se cuenta aparte);
- **de dónde salió:** decidido por delamor (con la fuente), medido (con el REG), heredado sin fuente;
- **engine / analytics:** si es necesario para funcionar o sólo reporta.

Casos que tienen que estar sí o sí: `n_runs = 200` (el ejemplo de delamor; con su pregunta del 18 nov: si n_runs queda fijo y cambia N, qué parte del espacio de estados cubre el muestreo y cuánto varía la estimación de N_eff, con la misma semilla y con semillas distintas: la misma semilla ya fuerza la comparación, observación de delamor — se mide), la banda 0.3–0.7 de `sample_s0`, los umbrales de COCO (ya resueltos, como referencia), el 1 de cada 5 de `basin_distance`.

Cierre de la unidad: los conteos (cuántos fijos, cuántos dependientes, cuántos "no sé", cuántos sin fuente) y A1.PAUSA.


### Nota para n_runs (Opus, 18 nov, antes de medir — demostrable, no se corre)

- El error de estimar la masa m de una cuenca con n arranques es binomial: sd(m̂) = sqrt(m(1−m)/n). **No depende del tamaño del espacio de estados (2^N)**, sino de n y de las masas. Pasa lo mismo que en una encuesta: el tamaño de la muestra no tiene que crecer con la población.
- Lo que sí depende de N, por lo que N le hace al campo: (a) las cuencas con masa < ~1/n no se ven; (b) el sesgo del plug-in: E[Σm̂²] = Σm² + (1 − Σm²)/n, así que 1/Σm̂² subestima N_eff con un sesgo que crece con N_eff/n. Es la razón por la que se reporta también Simpson, que es insesgado.
- Entonces, la dependencia candidata de n_runs es **N_eff y la masa más chica que se quiere ver**, no 2^N. Mantener fijo el cociente n / 2^N no hace falta (y con N = 40 sería imposible). Que la unidad 1 lo confirme o lo corrija contra el código.

## Unidad 1b — el rebuild como punto de alineación (sondeo; vuelve junto con la unidad 1)

*Agregada el 18 nov 2026 (20:20 UTC / 17:20 GMT−3), con el OK de delamor ("sí, como unidad de sondeo"). Amplía lo que se acotó a las 05:23 UTC sólo en esto. Viene de la charla del 18 nov: en el rebuild, Δᴹ = Δᶜ = 0 y los dos W_eff valen Wᵢ, y es el único instante del ciclo en que Monitor y COCO representan el campo de forma congruente (no idéntica). La pregunta de delamor: qué cosas no se co-alinean ahí, o no se pueden calcular ahí; qué variables ya conoce el repo, con sus dependencias, que él no consideró en `should_rebuild` y en el rebuild. El paper (§4.2) ya tiene la propuesta de alinear las discontinuidades del instrumento en el rebuild.*

Es sólo medir y leer. No se cambia nada. Va en el mismo `REPORT_defaults_dependencies_v1.md`, en una sección aparte. Tres tablas:

1. **Qué se recalcula en el rebuild, y qué no.** Una fila por cada regla o cantidad con estado: baselines (COCO `fijar_baseline`, Monitor `_D_ckm`), los dos Δ, los umbrales (calibrate, default por W, valor de arranque), el contador de devices de β, la temp_signal y su `beta_c_corpus`, el reloj de `BASIN_DISTANCE_CADA` (`monitor_service.py:1627` y `:1749`: ¿cuenta desde el arranque o desde el rebuild?), la caché del presente vertical, la extracción y sus bordes, la normalización de W y todo lo que encuentres. Columnas: dónde (archivo:línea), si se recalcula en el rebuild (sí / no / en otro momento: cuál), de qué depende, y si no se recalcula, por qué (no hace falta / no se puede / nadie lo decidió / no sé).
2. **Lo que no se puede calcular en el rebuild.** Lo que necesita algo que en ese instante todavía no existe (por ejemplo, una cantidad que pide evaluaciones del ciclo nuevo). Qué necesita y cuándo existe.
3. **`should_rebuild` y el rebuild.** Las variables que entran a la decisión (`corpus_service.py:329`, la regla estructural con n = 3, el volumen, el bootstrap) y las que cambian el campo o su medición **sin** disparar un rebuild. Para cada una, su dependencia.

**Las ramas, decididas de antemano:**
- **no sé** (la primera rama): si una fila no se puede decidir leyendo el código, va "no sé" con lo leído al lado, y se sigue. Se cuentan aparte.
- **se recalcula en el rebuild:** se anota y se sigue.
- **no se recalcula y depende de algo que cambia en el rebuild:** se anota como **no alineada**. Es lo que más interesa. No se arregla.
- **fuera del árbol:** lo que no cae en ninguna rama se reporta aparte. Si tiene impacto (por ejemplo, algo que hace que Monitor y COCO no sean congruentes en el rebuild), A1.PAUSA; si no, se anota y se sigue.

**Una advertencia, medida el 18 nov:** D_max = 1 − ln F(N) / ln N_eff₀ **no es una cota de D_ckm**. En los casos 2 y 3, D_ckm fue positivo con D_max negativo (los dos REG). Es el D_ckm del extremo colapsado del camino de calibrate. No lo uses como techo en ninguna fila (`decisiones_en_el_acto.md`, 18 nov, 19:15 UTC).

## Unidad 2 — la forma de cada dependencia (después del OK)

Para cada default con una dependencia declarada, proponer cómo se calcula a partir de ella, como en el texto 39: una forma cerrada si es un teorema (demostrarla, no correrla), o una medida con su REG. Lo que no tenga una forma medida queda declarado como fijo, con su razón. No se implementa nada en esta unidad.

## Fuera

- No se cambian valores en esta TASK. La implementación va en otra, una dependencia por vez, con tests.
- No se toca calibrate. La regla es que el default no espera a calibrate; si calibrate corre, rige lo medido.
- Nombres nuevos en inglés.
