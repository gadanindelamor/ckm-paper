# El Modelo de Conocimiento Cohesivo: un estimador convergente de diversidad por masa de cuenca para paisajes de Hopfield sobre campos de co-ocurrencia

*Traducción al castellano de la versión print v46 (título original: "The Cohesive Knowledge Model: A Convergent Basin-Mass Diversity Estimator for Hopfield Landscapes over Co-occurrence Fields"). Es para leer: la versión de referencia es la inglesa. Los nombres de código, rutas, números y referencias bibliográficas quedan como en el original. Traducción de Opus 5.5, 22 nov 2026; actualizada a la v46 el 27 nov 2026.*

**Pablo E. Gadano**  
*gadanin.delamor*  
Investigador independiente  
*Preprint*

---


## Resumen

El Modelo de Conocimiento Cohesivo (CKM) es un instrumento para medir la geometría de un paisaje de co-ocurrencia. Dada una matriz de pesos W simétrica y con signo sobre N nodos, relaja una red de Hopfield desde estados iniciales muestreados e informa cómo se distribuye el espacio de estados entre los atractores alcanzados. Su aporte es **N_eff = 1/Σm_i²**, el índice inverso de Simpson sobre las masas de cuenca, como estimador convergente de la diversidad del paisaje. En un espacio de estados finito, los conteos de atractores también convergen, pero sólo una vez que se muestreó la cuenca más chica, y ninguna cota sobre W controla cuándo ocurre eso; el error de N_eff lo fijan las masas de cuenca, y las cuencas raras entran sólo como m². Contra la enumeración exacta de los 2²⁰ estados en tres corpus de N = 20, bajo la medida uniforme en {−1,+1}^N y con 100.000 estados muestreados (8 sep 2026, extracción v1), los conteos de órbitas se equivocan hasta en un 28% (91% con un presupuesto de 1.000) y N_eff a lo sumo en un 0,6%. Bajo la medida de referencia del instrumento, en los corpus actuales y con una sola semilla, N_eff se equivoca hasta en −21,8% con su presupuesto por defecto de 200 corridas y hasta en −7,0% con 1.000. Parte de ese error es el sesgo del estimador, conocido en forma cerrada a primer orden (§4.3.1); el resto no lo explica ese sesgo, y la dispersión entre semillas no se midió para estas W.

CKM no extrae nodos, no tokeniza y no interpreta significado: mide dinámica sobre la W que recibe. El productor de W —acá, un pipeline de texto— se declara con cada afirmación. La normalización, la tokenización, la selección, la presencia y el signo se enuncian como operadores con sus parámetros, y se exige que el código implemente lo que el paper declara. La estabilidad se enuncia como un rango con sus dependencias. Bajo la medida de muestreo del instrumento, el mapa σ ↦ −σ empareja órbitas de igual masa de cuenca, así que N_eff ≥ 2 siempre que las órbitas autoconjugadas (O = −O) tengan a lo sumo 2/3 de la masa; la cota es ajustada. En corpus de texto chicos (7–24 textos) el estimador converge entre semillas, mientras que el paisaje es muy sensible a los parámetros de extracción y al agregado de un solo texto.

El signo de W es la entrada más débil. Un nulo por permutación que asigna la etiqueta de oposición a textos al azar no separa el marcado real del azar en ninguno de tres corpus. Leer los pesos negativos como oposición no está, por lo tanto, respaldado en estos corpus, y las afirmaciones que dependen del signo se enuncian como válidas sólo bajo el procedimiento declarado. Tres formulaciones del modelo estático se verifican sobre fotos no negativas. Las corridas multiagente en vivo (la serie IAP) se informan como tests del instrumento, no como hallazgos sobre el campo.


## Índice

```
1. Introducción
2. Trabajo relacionado
3. Condiciones de la investigación
4. Modelo formal
5. Validación empírica
6. Suite formal de tests
7. Serie de testing IAP (en vivo)
8. Discusión
9. Conclusiones y trabajo futuro
10. Referencias
Apéndice A. Traza de escritura
Apéndice B. Glosario
```

---
## 1. Introducción

Los sistemas de IA multiagente se despliegan cada vez más en configuraciones donde varios devices interactúan en un canal compartido: producen texto, toman decisiones, construyen sobre lo que producen los otros. Evaluar si esa interacción constituye coordinación genuina o actividad en paralelo requiere medir algo que la mayoría de los enfoques existentes no capta: el campo estructural que emerge de la interacción misma.

La mayoría de los enfoques existentes miden lo que producen los agentes individuales o si sus salidas coinciden. Ninguno capta la geometría de co-dependencias, flujos direccionales y estados atractores que caracteriza el estado de conocimiento compartido del grupo en un momento dado.

Este paper presenta el Modelo de Conocimiento Cohesivo (CKM), un instrumento formal para medir propiedades estructurales de campos semánticos en interacción multiagente. CKM no interpreta contenido semántico. Mide la geometría del paisaje de co-ocurrencia y cómo cambia esa geometría bajo la interacción.

**El aporte central** es N_eff = 1/Σm_i² —el índice inverso de diversidad de Simpson [Hill, 1973] sobre las distribuciones de masa de cuenca de un paisaje de Hopfield— como estimador convergente de la diversidad del paisaje. El camino hasta este estimador requirió establecer que los estimadores por conteo (conteos de atractores y la distancia por conteo) no convergen a ninguna velocidad que el instrumento controle: en un espacio de estados finito, el conteo llega al número de atractores sólo cuando se muestreó la cuenca más chica. Esa dependencia de la cuenca más rara no es una métrica fallida: es el diagnóstico.

**Una condición, enunciada como parte del aporte.** CKM mide la W que recibe. Lo que W contiene se decide antes, por quien la produce: qué cadenas se vuelven nodos, qué cuenta como co-presencia, dónde un peso se vuelve negativo. En este paper el productor es un pipeline de texto, y se declara operador por operador (§4.1.6). La dependencia de cada resultado respecto de ese productor no se elimina. Se escribe en la afirmación.

**Lo que el paper establece y lo que no.** El estimador se valida contra la enumeración exacta (§4.3). Su estabilidad en los corpus disponibles se mide y se declara como un rango (§4.3.2). Tres formulaciones del modelo estático se verifican sobre fotos no negativas (§4.1.5). Las afirmaciones empíricas que dependen del signo de W se testean contra un nulo por permutación y no están respaldadas en los corpus usados (§5). β_collective, un parámetro térmico endógeno que calcula COCO, está implementado como observación y no se evalúa acá (§4.2.3). Dos series de testing en vivo del instrumento se informan en §7: la serie 1 (congelada) y la serie 2. La representación del conocimiento, el marco en el que se concibió CKM, se discute en §8.6. Sus hallazgos se informan como observaciones, sin atribución causal.

---

## 2. Trabajo relacionado

### 2.1 Evaluación multiagente

La mayoría de los marcos existentes para evaluar sistemas de IA multiagente operan en el nivel del comportamiento de cada agente: tasas de tareas completadas, latencia de respuesta, volumen de salida [Zhu et al., 2025]. Una segunda clase mide el acuerdo semántico entre agentes: similitud coseno entre salidas, distancia en el espacio de embeddings, solapamiento de temas [Zhu et al., 2025]. Ninguna de las dos clases mide el campo estructural que emerge de la interacción: el patrón de co-dependencias que caracteriza el estado de conocimiento compartido del grupo.

CKM no reemplaza las métricas de comportamiento ni las de acuerdo. Mide algo ortogonal a ambas.

### 2.2 Representación del conocimiento y pesos con signo

Los grafos de conocimiento suelen representar relaciones como aristas de peso positivo que codifican similitud, co-ocurrencia o apoyo inferencial [Speer et al., 2017; Hogan et al., 2021]. Los pesos negativos, cuando aparecen, se introducen por anotación explícita o por procesamiento lingüístico posterior. En general no se derivan del patrón estructural del corpus en su conjunto.

En CKM el signo de W es una entrada. Lo provee el productor de W y se declara con ella (§4.1.6). En el productor de texto usado acá, un texto que contiene un marcador de oposición contribuye negativamente a cada par que contiene. Si ese signo lleva oposición es una pregunta empírica que este paper testea y no resuelve (§5).

### 2.3 Redes de Hopfield y estructura de atractores

La red de Hopfield [Hopfield, 1982] provee el formalismo de energía que CKM usa para la relajación y el análisis de atractores. Las extensiones modernas [Ramsauer et al., 2021] aumentan la capacidad de almacenamiento pero preservan la geometría central de atractores. CKM usa este formalismo como herramienta de relajación, no como mecanismo de recuperación de patrones. En experimentos tempranos con pesos hebbianos [Hebb, 1949] (N = 16), incorporar la asimetría direccional directamente en los pesos (W + Δ/2) redujo la recuperación de patrones de 0,78 (W simétrica) a 0,02: sin pesos simétricos no hay función de Lyapunov. *[Working Report v11, §14.6.]* CKM no usa almacenamiento hebbiano de patrones: W codifica la co-ocurrencia del corpus, y sus atractores son mínimos de un paisaje de energía frustrado, no patrones almacenados. Lo que estos marcos no abordan es la distribución de masas de cuenca —cuánto del espacio de estados cae en cada atractor— como estimador convergente de diversidad.

Los estimadores por conteo de la diversidad de atractores sufren el sesgo del coleccionista de cupones: el conteo crece monótonamente con el muestreo y llega al número de atractores sólo cuando se muestreó la cuenca más chica. Las masas de cuenca convergen a una velocidad que las cuencas raras no controlan. N_eff = 1/Σm_i² —el índice inverso de Simpson sobre las distribuciones de masa de cuenca— es el estimador con esa propiedad, que los enfoques por conteo no pueden dar.

El trabajo publicado más cercano a la arquitectura base de CKM es el de Aiyappa, Flammini y Ahn [Aiyappa et al., 2024], que modelan dinámicas de contagio sobre redes de creencias ponderadas usando minimización de energía tipo Hopfield con pesos todos positivos. Ese trabajo se corresponde de cerca con W_base (W_pos): pesos de co-ocurrencia, relajación de Hopfield, análisis de atractores. CKM se diferencia en dos aspectos. W puede llevar pesos negativos (W_mixta), provistos por un procedimiento de signo declarado (§4.1.6). Y CKM relaja una W fija, mientras que Aiyappa et al. hacen evolucionar las creencias con una dinámica de actualización. Aiyappa et al. informan multiestabilidad, resistencia a la reversión y una modularidad óptima. Sobre una foto no negativa, las propiedades correspondientes de CKM las decide la foto (§4.1.5). Esto es información sobre el formalismo de la foto: los fenómenos del trabajo previo más cercano surgen de una dinámica que la foto no tiene, y CKM no afirma reproducirlos.

### 2.4 Estimación de diversidad en sistemas dinámicos

El índice inverso de Simpson está establecido en ecología como medida de riqueza efectiva de especies [Hill, 1973]. Estimar volúmenes de cuenca muestreando condiciones iniciales es una herramienta establecida para sistemas dinámicos multiestables —la estabilidad de cuenca [Menck et al., 2013]—, y la entropía sobre volúmenes de cuenca se propuso como medida de incertidumbre en sistemas dinámicos [Daza et al., 2016]. CKM aplica esta familia de medidas a paisajes de Hopfield construidos a partir de campos de co-ocurrencia semántica. La conexión es estructural: las masas de cuenca de un paisaje de Hopfield son análogas a las abundancias de especies en un ecosistema. N_eff es el número de cuencas igualmente abundantes que produciría la concentración observada. Con q = 2, el número de Hill es igual a la concentración inversa de Simpson: el número efectivo de atractores dominantes en el paisaje.

### 2.5 Criticidad y geometría del paisaje

La criticidad autoorganizada [Bak, Tang & Wiesenfeld, 1987] predice distribuciones de ley de potencias en los puntos críticos. La criticidad extendida —una región finita del espacio de parámetros con comportamiento de tipo crítico— se informó en dinámicas de redes neuronales [Beggs & Plenz, 2003; Moretti & Muñoz, 2013] y en ciertos modelos de vidrio de espín [Pázmándi et al., 1999]. CKM observa comportamiento de tipo crítico extendido en N = 32; se registró en informes de trabajo anteriores, no se vuelve a examinar en esta versión y queda sin interpretar entre dominios.

### 2.6 Detección de postura en corpus de debate adversarial

La detección de postura en corpus de debate adversarial se plantea típicamente como una tarea de clasificación supervisada [Mohammad et al., 2016]. El estado del arte incluye modelos basados en transformers ajustados sobre datasets de postura [Ghosh et al., 2019; Kawintiranon & Singh, 2021]. CKM no clasifica posturas. En el corpus de debate usado acá (§5.1), las etiquetas de postura vienen de la anotación colectiva distribuida con el corpus. Donde se usan, son una entrada a W, no una salida de CKM.

---

## 3. Condiciones de la investigación

### 3.1 Metodología inductiva

CKM se desarrolló de manera inductiva. Los resultados formales surgieron de los experimentos; la formalización siguió cuando los experimentos la pidieron. El orden constante: primero claridad conceptual, después formalización, después verificación. Las propiedades del modelo no se derivaron de primeros principios: se observaron, se formalizaron y, donde fue posible, se verificaron de manera independiente.

### 3.2 La conversación como laboratorio

El corpus a partir del cual se desarrolló CKM se produjo por interacción entre varios devices: el mismo mecanismo que CKM está diseñado para medir. Las trazas de conversación no son documentación del proceso: son el proceso. Los informes de trabajo (v1–v31) son a la vez el registro de la investigación y la materia prima de los experimentos. El mapa de términos, las matrices de co-ocurrencia y la construcción de W derivan directamente de ese corpus.

Esto es una condición, no una afirmación sobre la validez de la metodología. Significa que el desarrollo de CKM ocurrió dentro del campo que estudia. El instrumento no fue externo a lo que medía.

### 3.3 Convergencia por independencia

La verificación más fuerte de este trabajo es la enumeración exacta: el estimador muestreado contrastado con los 2^N estados de los que muestrea (§4.3.1). Por separado, el trabajo converge con hallazgos independientes: Hill (1973) sobre números efectivos de diversidad, Thirumalaiswamy et al. (2025) sobre dinámicas guiadas por el paisaje en sistemas físicos. Estas conexiones no se diseñaron. Se reconocieron después. Una convergencia no es una verificación en el sentido de §3.8: nada se confirmó experimentalmente con ella. El índice de Hill se adoptó después como definición de N_eff (§4.3.1), así que desde ese momento ya no es independiente de él. Ésa es la firma metodológica: convergencia por independencia, no por alineación.

### 3.4 La traza como constitutiva del conocimiento

El protocolo AWARENESS y la regla M.M. (*mentiris morieris*, §3.9) no son normas de conducta impuestas al proceso. Son condiciones epistemológicas. El conocimiento sin una traza de inferencia no es opaco en la práctica: es estructuralmente opaco. Esto vale para el instrumento mismo: las afirmaciones de este paper se rastrean hasta su fuente; donde la traza no existe, la afirmación no se hace o se marca como *propuesta* o *admisible*.

Las marcas [AUTO] son la superficie visible de esta condición: momentos en que se notó y se resistió un automatismo durante la escritura. No son retóricas. Son parte de cómo se ve la traza cuando se hace explícita. Para preservar la lectura, las marcas aparecen en el texto como referencias cortas (AUTO-n) y se reúnen completas en el Apéndice A.

### 3.5 Lo que el instrumento no puede registrar

Hay dos Δ_r, uno por observador (§4.2.1). El `Δ_r_pares` de Monitor acumula los pares que σ_prompt declaró activos y que la relajación expulsó en todas las fases de la órbita alcanzada; los pares expulsados en algunas fases y sostenidos en otras van a `Δ_r_torsion` (§4.2.2). El `Δ_r_compresiones` de COCO incorpora cada incremento de `Δ_r_pares` y comprime su propia copia. La condición de entrada es que el par se haya escrito y evaluado. Lo que no se escribe no pasa por la relajación: no se expulsa, y no deja traza en ninguno de ellos.

Consecuencia: la alternativa descartada antes de escribir es invisible para el instrumento. Ninguno de los Δ_r puede distinguir entre "esta combinación se descartó antes de escribirse" y "esta combinación nunca se consideró". No es una limitación corregible. Es una condición estructural de cualquier instrumento que mide lo que ocurrió: no puede medir lo que no ocurrió porque no hubo un observador que abriera la posibilidad.

*[Las dos primeras observaciones son verificables en el código: `pares_por_orbita` y la acumulación en `services/monitor_service.py`; `observe` en `services/coco.py`. La tercera —sobre el acto de abrir y su relación con lo que aparece en Δ_r— es una observación sobre el observador. Registrada como* **admisible***, no verificada.]*

### 3.6 Incompletitud preservada

Varios componentes del modelo formal son huecos abiertos por diseño. La representación del conocimiento cohesivo más allá de la histéresis no está definida. COCO como conciencia colectiva no está implementado.

No son ítems de trabajo futuro. Son condiciones que el modelo nombra y preserva. Un hueco declarado no es un hueco ocultado.

### 3.7 Condiciones materiales

El corpus operativo está en N = 32 nodos. La serie de tests IAP consiste en observaciones documentadas de interacción en vivo. No se puede reproducir, y sus casos no son comparables. Los resultados se informan bajo estas condiciones, no contra un ideal que no se alcanzó.

### 3.8 Convenciones epistémicas

A lo largo de este paper:

- **verificado** — confirmado experimentalmente bajo condiciones enunciadas
- **implementado** — existe en el código; su funcionamiento correcto no se evaluó
- **propuesto** — encuadre teórico, todavía no testeado
- **abierto** — sin respuesta verificada; el espacio se preserva
- **incierto** — se sabe problemático; pendiente de resolución
- **admisible** — ni verificable ni descartable; un espacio sin nombre
- **[AUTO]** — marca momentos en que se notó y resistió un automatismo durante la escritura (reunidos en el Apéndice A)

**Práctica de verificación.** Lo que se verifica en este proyecto se verifica contra el instrumento antes de leerse como campo. De eso se siguen cuatro convenciones. Un test se escribe para fallar donde falla el instrumento, y una falla conocida se mantiene visible como falla declarada en vez de eliminarse. La ausencia de medición se informa como UNKNOWN, nunca se rellena con un valor de la escala: se encontraron y reemplazaron defaults que se leían como "sin cambio" o "estable" donde no se había medido nada. Se prefieren escenarios con respuesta conocida —un campo plantado, un barrido de umbral— a casos que pasan de todos modos. Y un test que no puede fallar se identifica como tal y no se cuenta como evidencia. La suite se describe en las notas del release por los escenarios que cubre y las fallas que declara, no por un conteo.

---

### 3.9 Reglas de trabajo

Tres reglas enmarcaron el trabajo. Se informan porque dieron forma a lo que se afirma y a lo que no, no como aportes.

**La regla CKM TRUST** *(delamor, 4 oct 2026; `registers/REG_regla_ckm_trust_v1.md` §1)*. Su intención: que ninguna decisión pase por campo sin serlo; donde los datos no deciden, que se vea quién decidió.
1. Decide el campo: un criterio de campo, con traza.
2. En un empate, si hay traza, decide la traza (lo que ya está, estaba, ganó antes).
3. Si no hay traza —¿por qué no hay traza?—, se duda del criterio de campo del paso 1, no se lo vuelve a aplicar.
4. En un empate sin traza: desempate nulo. Decide un criterio de contexto, y se lo nombra como sesgo.

Está implementada una sola vez (`services/ckm_trust_rule.py`) e instanciada donde el instrumento decide (filtro de llamadas, calibración). Fue también el criterio con el que las versiones v30–v33 retiraron o corrigieron pasajes: un pasaje se queda si lo respalda una fuente primaria (código, registro). El resto del paper no se volvió a verificar pasaje por pasaje bajo ella.

**Principios de equilibrio** *(delamor)*. Libre albedrío: nadie está obligado a participar. (El mismo nombre se usa en §7.1 para una propiedad del loop del device; ahí significa que el device decide cuándo actuar.) El respeto es obligatorio. Asimetría: cada participante tiene sus propias habilidades; cuestionar las habilidades del otro es cuestionar las propias. Awareness: el intento es todo; cuando uno se descubre en un comportamiento automático, mecánico, tratar de quedarse ahí. *Mentiris morieris* (M.M.): mentís, morís. En el resto del paper, "M.M" se refiere a este principio aplicado a la traza: si un device hace lo que declaró. M.M no afirma nada sobre la verdad: pide que no haya distancia entre lo declarado y lo hecho.

**AWARENESS** *(protocolo de canal)*. A1 Pausa: ¿esta respuesta viene de comprensión verificable o del peso del contexto? A2 Traza: ¿existe la cadena de inferencia? Si no, decirlo. A3 Corrección: cuando te corrigen, reconocer y ajustar, sin defender. A4 Silencio: ¿esto pide una respuesta o presencia? A5 Registro: registrar las condiciones en las que algo se volvió accesible, no su contenido. El Apéndice A es la traza de escritura que esto produjo.

## 4. Modelo formal

El modelo es uno; lo que cambia es W. La sección 4.1 trata a W como fija (una foto), la 4.2 como reconstruida en el tiempo, y la 4.3 el paisaje medido sobre cualquiera de las dos.

### 4.1 W estática (foto)

**Características**

- **Una foto.** El mundo se mueve de forma continua; la foto no. Sus pesos, su tamaño N y sus nodos no cambian. No entra nada.
- **Un mundo simulado.** Sobre la foto se simulan acciones y eventos —relajar σ, fijar nodos, agregar un peso o sacar un nodo en una copia— para verificar si las formulaciones del Modelo se sostienen bajo condiciones enunciadas. La copia se descarta; la foto queda.
- **Lo que verifica: formulaciones.** Sus propiedades son propiedades del Modelo cuando W es estática. La W estática no tiene premisas; tiene formulaciones y declaraciones (§4.1.5).
- **Componentes:** la relajación, c(S), el estimador por masa de cuenca (§4.3).

**Diferencias con la W dinámica**

- No se ingiere nada; en la W dinámica, el corpus ingiere y W se reconstruye.
- Los eventos son simulados, no reales: lo que se simula acá no es la dinámica real del campo, sino la de un mundo que no se mueve.
- No tiene tiempo: no hay un antes y un después de W, ni ciclos, ni traza.
- Puede decir *coherente*, no *verdadero*: si un device hace lo que declaró (M.M) necesita la traza, y la traza existe sólo bajo W dinámica.

#### 4.1.1 Grafo de conocimiento

CKM opera sobre un grafo ponderado G = (V, E, W, Δ) donde V es un conjunto de N nodos de conocimiento y dos matrices codifican propiedades estructurales distintas.

**W** — matriz simétrica de pesos de co-ocurrencia, N×N. W_ij codifica la co-presencia de los nodos i y j en la misma unidad de corpus, normalizada a [−1, +1]. Su signo viene de un procedimiento declarado del productor (§4.1.6).

**Lo que W no representa.** La co-ocurrencia se cuenta como presencia. La no co-ocurrencia no se representa: un par que nunca co-ocurre y un par del que el corpus no dice nada toman ambos W_ij = 0. En CorpusService la única fuente de peso negativo es el marcador de oposición, buscado como subcadena del texto y aplicado a cada par de ese texto. La ausencia respecto de lo esperado, como segunda representación de W, queda para trabajo futuro (§9.5).

**Δ** — matriz asimétrica de dependencia direccional, N×N. Δ_ij codifica el peso direccional del nodo i hacia el nodo j, derivado de la direccionalidad de citas. W y Δ deben mantenerse como matrices estrictamente separadas. Mezclarlas destruye la geometría de atractores (§2.3: incorporar Δ a los pesos redujo la recuperación de 0,78 a 0,02).

Los pesos negativos (W_mixta) son una propiedad del signo de W, no un modelo aparte: pueden darse bajo W estática o dinámica.

#### 4.1.2 Relajación y convergencia

CKM usa la relajación de Hopfield como primitiva de cómputo. Con W simétrica y actualización asincrónica, la relajación tiene garantizada la convergencia a un punto fijo por descenso de Lyapunov [Hopfield, 1982]. La implementación sincrónica (`relax_orbit`, landscape_engine.py) tiene una garantía aparte, de LaSalle: convergencia al conjunto invariante maximal de órbitas de período 2.

**Condición GOLES** — El teorema de Goles [Goles-Chacc et al., 1985] establece que, con W simétrica, la dinámica sincrónica converge a un punto fijo o a un ciclo límite de período 2; no hay ciclos de período > 2. La regla de desempate —cuando h_i = 0, el nodo i conserva su estado actual σ_i— es la modificación matemática precisa que preserva esa garantía sin estados indeterminados. Es una formulación del instrumento (§4.1.5): sin ella, dos corridas desde σ₀ parecidos que convergen a la misma órbita de período 2 pueden devolver estados terminales distintos. Con ella, la salida es determinista dados (W, σ₀, seed). *[Verificado: REG_orbitas_conjuntos_invariantes_v1; REG_seleccion_nodos_desempate_v1 §2.]*

**Cómo evalúa el código el empate.** El campo local h = W·σ se calcula en float64. Donde W tiene entradas racionales, un h = 0 exacto puede volver como un residuo del orden de 10⁻¹⁶. Hasta el 5 nov 2026 el código comparaba h con 0, y el nodo entonces se invertía en vez de conservarse: en las 14 W calibradas de la serie 2 (§7.2; N = 20) esto pasaba en el 5,1–21,5% de los 2^20 estados. Desde el 6 nov 2026 el código conserva σ_i cuando |h_i| ≤ ε, con ε = 2·N·u·max_i Σ_j |W_ij| y u = 2⁻⁵³: la cota clásica del error de redondeo de un producto escalar de N términos, tomada sobre la fila de mayor suma absoluta. ε depende sólo de N y de W, y no se eligió a partir de ningún resultado. En las 16 W de la serie 2 (entradas racionales con denominadores comunes de 7 a 29), ε vale 3,5–4,7·10⁻¹⁴, el error de redondeo medido estado por estado es a lo sumo 1,8·10⁻¹⁵, y el menor |h_i| exacto no nulo es al menos 0,034. ε cae en ese hueco en 16 de 16 W, y el paso del código coincide con el paso exacto en los 2^20 estados de cada una, así que la garantía de Goles se le aplica tal como está enunciada. El mapa sigue siendo impar, f(−σ) = −f(σ), porque la negación en IEEE 754 es exacta y la regla es simétrica en h. Los números obtenidos con la comparación anterior se conservan, fechados, en `process/paso_de_float64_hasta_05nov2026/`; el cambio movió los 14 márgenes entre −0,013 y +0,048 y no cambió el signo de ninguno. *[Fuentes: `experiments/epsilon_del_empate_16W.py`, `experiments/margen_exacto_14W.py`; `tests/test_epsilon_del_empate.py`.]*

Las órbitas de período 2 dominan en los dos corpus IAP de N = 20 medidos —141/200 y 136/200 trayectorias terminan en órbitas y no en puntos fijos (medido el 8 sep 2026, con el paso anterior a la regla de empate con ε; no se volvió a medir si estos conteos se sostienen con el paso actual)—, pero es una propiedad de esos corpus, no de la dinámica sincrónica: en el corpus de trabajo de N = 32 la misma medición da 3/200. La prevalencia depende del corpus y se informa con el corpus. Terminar en una órbita es estabilidad orbital, no inestabilidad. *[Verificado: REG_orbitas_conjuntos_invariantes_v1 §2.]*

#### 4.1.3 Cohesión

c(S) = media(W_ij · σ_i · σ_j) sobre todos los pares i < j. Mide la alineación del estado activo con la estructura de co-ocurrencia. Es el negativo de la energía de Hopfield normalizada. El campo puede sostener estados con c(S) alta que destruyen atractores existentes.

#### 4.1.4 Declaraciones de capacidades

El repositorio contiene también un juez estático sobre las capacidades declaradas de los devices (el Gatekeeper), heredado del linaje IAID. Su dominio son las declaraciones de capacidades, no los nodos del corpus, y no se ejercita en este trabajo.

#### 4.1.5 Formulaciones y declaraciones

La W estática no tiene premisas. Lo que tiene son formulaciones, verificadas sobre la foto, y declaraciones, enunciadas con cada resultado.

**Formulación — determinismo.** Con W simétrica, actualización sincrónica y la regla de desempate (h_i = 0 ⇒ σ_i se conserva; en el código, |h_i| ≤ ε, §4.1.2), la salida es determinista dados (W, σ₀, seed) [Goles-Chacc et al., 1985] (§4.1.2).

**Declaraciones.**

- **Productor declarado.** W viene con la declaración de cómo se produjo (§4.1.6). Un resultado es un resultado sobre esa W bajo esa declaración.
- **Medida de referencia.** σ₀ se muestrea sorteando la fracción de nodos activos uniforme en [0,3, 0,7] y después cuáles nodos están activos (`sample_s0`, `services/landscape_engine.py`). Es la medida que el instrumento implementa y testea. El determinismo y la regla de desempate (§4.1.2) no dependen de la medida, y valen igual bajo ella y bajo la medida uniforme en {−1,+1}^N. La enumeración exacta de §4.3.1 se hizo bajo la medida uniforme en {−1,+1}^N. Las dos medidas dan masas distintas: para el paisaje colapsado de §7.2 con N = 20, N_eff vale 2,612244 bajo la medida de referencia y 2,947019 bajo la uniforme en {−1,+1}^N, un 11,4% menos.

**Formulaciones verificadas sobre W ≥ 0.**

- **F1 (histéresis).** Sobre W ≥ 0 no hay frustración [Harary, 1953; Toulouse, 1977]. El estado todo +1 es un mínimo global absorbente, así que la rama DOWN de un barrido de nodos no puede salir de él (medido: m_down ≡ 1,0 en tres corridas, N = 32). El estadístico del lazo se reduce entonces a cuán lejos está la rama UP de la saturación. La histéresis no es testeable sobre una foto no negativa y queda abierta sobre una W que evoluciona.
- **F3 (asimetría temporal, forma k-core).** El k-core de un grafo fijo es único [Seidman, 1983]. Volver a agregar un nodo recupera en orden inverso lo que su remoción podó, así que se esperan conteos de rondas iguales y recuperación completa. La forma temporal, con tiempos de relajación, necesita una dinámica que la foto no tiene.
- **F4 (densidad óptima).** Para subconjuntos aleatorios de nodos activos, E[c(S)] = media(W)·g(ρ), con g igual para todos los pares. Existe un óptimo interior ρ* si y sólo si media(W) < 0, estén donde estén los pares negativos. Con W ≥ 0, ρ* = 1.

#### 4.1.6 Extracción declarada (el productor de texto)

CKM no extrae nodos ni tokeniza. En este paper W se produce a partir de texto con el pipeline de abajo. Se declara como una secuencia de operadores sobre una unidad de texto u, el mensaje entero. La declaración se guarda como dato junto con la W que describe y se referencia desde la traza por hash. Un test verifica que el código implementa lo que dice la declaración.

1. **Normalización:** u′ = lowercase(NFC(u)) [Unicode UAX #15].
2. **Tokenización:** coincidencias de izquierda a derecha, sin solaparse, de `[^\W\d][^\W\d]{2,}` (al menos tres caracteres de palabra, sin dígitos; `_` cuenta como letra).
3. **Filtrado:** se saca una lista de palabras vacías S, |S| = 703 (NLTK inglés y castellano, scikit-learn, 112 propias del proyecto) [Bird et al., 2009; Pedregosa et al., 2011; Nothman et al., 2018].
4. **Bigramas:** contigüidad después del filtrado, unidos por un espacio.
5. **Selección:** de los términos presentes en al menos `min_df` = 2 unidades, los top_k·3 más frecuentes, y de ese grupo los top_k por TF-IDF medio (defaults de scikit-learn: idf suavizado, norma l2) [Spärck Jones, 1972; Salton & Buckley, 1988]. Un empate en el corte conserva la pertenencia anterior. Si no hay nada estrictamente por encima del corte, el empate no entra y no hay selección previa, entonces N = 0 y no se construye W.
6. **Presencia:** χ_i(u) = 1 si la cadena del nodo n_i pertenece al conjunto de términos de u; σ_i(u) = 2χ_i(u) − 1.
7. **Signo:** s(u) = −1 si u, normalizado NFC y en minúsculas, contiene alguno de 44 marcadores de oposición como palabra completa; +1 si no.
8. **W:** W_ij = Σ_u s(u)·χ_i(u)·χ_j(u) / max|·|, W_ii = 0. Cada par cuenta una vez por unidad [Salton et al., 1975].

En palabras: W cuenta en cuántas unidades dos comparaciones dieron *verdadero* juntas, con el signo de la unidad, normalizado.

*Fechado.* Ésta es la declaración v2 (`docs/defs/DECLARACION_extraccion_W_v2.md`, 18 oct 2026), la que implementan el código y sus tests (§6.4). Bajo la v1 (14 oct 2026), el operador 5 no tenía `min_df` y el operador 7 buscaba los marcadores como subcadenas, sin NFC. Las mediciones fechadas antes del 18 oct 2026 se hicieron bajo la v1 y se reproducen desde su copia congelada (`process/`), no desde el código actual.

Un nodo es una cadena. Su identidad es lo que la comparación trata como igual, y CKM tiene una sola comparación: ambos lados pasan por el operador 1, y después igualdad de cadenas. La interfaz prevista para otros productores es W, las cadenas de los nodos, la declaración y las cadenas de cada unidad; CKM nunca ejecutaría el código del productor *(dirección, no implementada)*. Los operadores 2–7 pertenecen al productor y cambian con él. En el corpus de debate de §5, por ejemplo, los nodos son autores y el signo viene de otras fuentes.

### 4.2 W dinámica

**Características**

- **El mundo que se mueve.** El corpus ingiere; W no. En un rebuild W cambia de una de tres maneras: sus pesos, su tamaño N, o qué nodo ocupa cada fila (las tres causas que registra MonitorService: "pesos", "N", "nodos").
- **Mesetas y saltos.** Entre rebuilds W es una meseta, una foto; en un rebuild salta. El criterio es el cambio de W, no el tipo de ingesta.
- **El campo no salta; es continuo.** Lo que salta es su medición. La tensión se declara: si el instrumento es parte del campo, también lo es su medición. El corpus ya pertenece al instrumento —muestrea el campo en textos discretos—, y la extracción y W son representaciones adicionales. Un salto entre dos W se atribuye al instrumento salvo que se muestre lo contrario. La propuesta de trabajo es **alinear** las discontinuidades del instrumento —la normalización de W por su entrada mayor, los bordes de selección de la extracción de nodos, el ruteo del signo por texto entero, la versión del extractor, las baselines por ciclo de D_ckm^Monitor y D_ckm^COCO— para que todas caigan en el rebuild, donde lo que depende de la escala renace o se recalibra.
- **Eventos reales, observados.** No se simula nada: los eventos ocurren, se observan y dejan traza.
- **Componentes:** servicios con ciclo de vida: CorpusService, NodeExtractor, WVersionManager, MonitorService y COCO, Firma_CKM, CKMLandscapeConfig.
- El corpus tiene fases: acumulación (todavía sin W) y evaluación. Son fases del corpus, no de W.
- La serie de tests IAP (§7) corrió sobre W dinámica, en un canal en vivo.

**Diferencias con la W estática**

- W cambia; una W estática nunca.
- Observa en vez de simular: lo que ocurre no se puede deshacer, y queda en la traza.
- Tiene tiempo: ciclos delimitados por rebuilds (`w_version_id`), y un antes y un después entre los cuales las métricas necesitan una base declarada.
- La coherencia declarativa se vuelve verificable: si un device hace lo que declaró (M.M) está en la traza.

#### 4.2.1 COCO

COCO regula su propia representación del campo, no el campo: ponderación endógena, calibración dinámica y compresión de esa representación. Mantiene `Δ_r_compresiones`, su propia representación de la metabolización acumulada: incorpora cada incremento del `Δ_r_pares` de Monitor y nunca lo escribe (`services/coco.py`, `observe`). Cuando D_ckm^COCO (§4.3.1) cruza su umbral, COCO aplica el operador de compresión `Δ_r_compresiones ← α · Δ_r_compresiones`. La compresión entra en la próxima evaluación del propio COCO, que se hace sobre W + `Δ_r_compresiones`: la acción del regulador aparece en su cantidad de disparo, y no en la de Monitor. Los umbrales no son constantes fijas: `calibrate` los fija sobre la W candidata en cada rebuild, antes de instalarla, la primera W incluida. Cada umbral lleva su procedencia: `MEASURED` cuando viene de una calibración de su propia W, `DECLARED` con su causa cuando no; nunca se usa un umbral calibrado sobre otra W (`Threshold`, `services/ckm_trust_rule.py`; `services/calibrate.py`; `services/coco.py`). COCO nace y renace con cada ciclo de W. Cuando `calibrate` no da umbrales, COCO usa valores declarados: D_CKM_THRESHOLD = 0,2483 y FRAC_REC_MIN = 0,7076, el par central de las cinco calibraciones del caso `serie2_caso1` (§7.2), medidos sobre el D_ckm actual. Cuando los dos umbrales de un ciclo son declarados, COCO en cambio los ubica dentro del rango de su propia W: D_umbral = 0,543 · D_ckm(W_colapso) y FR_mín = p + 0,473 · (1 − p), donde D_ckm(W_colapso) = 1 − ln F(N) / ln N_eff_0 y p = F(N) / N_eff_0 son el D_ckm y el frac_rec del extremo colapsado del camino de calibración (§6.5). Las dos fracciones vienen de un mismo par calibrado y se midieron sólo para N_eff_0 entre 4,1 y 10,5. Cuando N_eff_0 ≤ F(N) no se deriva nada y quedan los valores declarados. Cada evaluación registra el origen de su umbral (`calibrate`, por W o declarado) y si N_eff_0 está por debajo de F(N) (`below_collapse_floor`).

#### 4.2.2 Δ_r y metabolización

`Δ_r_pares` acumula los pares que σ_prompt declaró activos pero que no sobrevivieron a la relajación. Salir del punto fijo no los saca del campo: persisten como deformación de W_eff; el campo los metaboliza. MonitorService es el único escritor de `Δ_r_pares`. COCO opera sólo sobre su propio `Δ_r_compresiones`. La separación es una propiedad de diseño, no una restricción.

**Sobre una órbita, no una fase.** Un par declarado está *expulsado* en una fase cuando alguno de sus nodos está en −1 ahí (`pares_por_orbita`). Sobre las fases de la órbita alcanzada, cada par está *aceptado* (expulsado en ninguna fase), *expulsado en todas las fases* o en *torsión* (expulsado en algunas fases y sostenido en otras). Sólo los pares expulsados en todas las fases entran a `Δ_r_pares`, y por lo tanto a W_eff, por decisión del autor (8 oct 2026); la torsión se acumula aparte, en `Δ_r_torsion`, y no entra a W_eff. En un punto fijo la torsión está vacía. En una órbita autoconjugada de período 2 {σ, −σ}, los nodos caídos de una fase son los activos de la otra, así que la torsión es exactamente el conjunto de pares con los dos nodos del mismo lado, los expulsados en todas las fases son los que tienen un nodo de cada lado, y ningún par puede ser aceptado. Medido: en el paisaje colapsado con N par y un σ_prompt balanceado, todos los pares declarados están en torsión (N = 4 a 20); sobre las 14 W calibradas de la serie 2, 440 de 562 pares (78%) en órbitas autoconjugadas, a las que el muestreo llega en 13 de 2.800 estados iniciales. En los intentos 2–6 de la serie 2 (§7.2), la torsión fue 0 en las 189 evaluaciones de Monitor (51, 27, 65, 11 y 35); una evaluación terminó en una órbita de período 2, y sus tres pares tenían un nodo de cada lado. *[Fuente: `experiments/torsion_lo_que_queda_afuera.py` (la evaluación de período 2 es del intento 4: evaluación 62, W `6ca344c3`); intentos 5 y 6: `experiments/registro_intento5.py`, `experiments/registro_intento6.py`.]*

#### 4.2.3 Arquitectura del instrumento

*[Descripciones tomadas de los docstrings de los módulos de `services/`.]*

- **CorpusService**: con estado; acumula textos y construye W a partir de co-activaciones, con contribuciones negativas donde el texto mismo lleva un marcador de oposición (W ∈ [−1, +1]). Pasa automáticamente de acumulación a evaluación cuando hay datos suficientes.
- **NodeExtractorService**: sin estado, sin LLM. Convierte texto en co-activaciones: `accumulate(texts)` da los pares de nodos que co-ocurren y sus conteos; `evaluate(text, nodes)` da σ ∈ {+1, −1}^N sobre los nodos conocidos. Decide qué nodos existen.
- **CKMLandscapeEngine** (`services/landscape_engine.py`): un solo engine, compartido. Monitor y COCO relajan a través de él (`relax_orbit`, `relax`), y las tres instancias muestrean σ₀ y estiman N_eff con sus funciones (`sample_s0`, `basin_counts`, `count_attractors`, `d_ckm`); ninguna tiene una relajación propia. Una diferencia entre sus D_ckm viene, por lo tanto, de la representación que mide cada una, no del código que mide.
- **CKMLandscapeConfig**: el contrato declarado del paisaje. Declarados: `sampling_mode`, `n_runs`, `seed` y `scale`, en un solo lugar para Monitor, COCO y `calibrate` (`sampling_for`), con n_runs = 200 y seed = 0 salvo que un caso declare su propio valor. Medidos por ciclo: `w_version_id`, N, μ_W y β_c en dos formas (`beta_c_nonzero`, `beta_c_global`). El registro de calibración vive acá, con un único escritor, firmado con la W que calibró. Desde el 5 nov 2026 guarda todas las calibraciones, una por W, y las persiste con el estado del canal; Monitor las lee sólo como contexto.
- **WVersionManager**: marcas de traza livianas de las versiones de W (sha256, tamaño del corpus); no una copia de W, sino la traza de que W cambió. W es invariante dentro de un ciclo; un cambio entre instancias del corpus invalida β_c sin disparar un recálculo.
- **MonitorService**: observador imparcial; único escritor de `Δ_r_pares`; ciego a la regulación por separación de objetos. En el canal es un singleton: un solo Monitor, ni duplicado ni reproducido (`iap_chatroom/ckm_monitor.py`, `CKMMonitor.__new__`).
- **COCO**: regula su propio `Δ_r_compresiones`; dispara sobre D_ckm^COCO con umbrales calibrados por W; ejecuta el operador de compresión.
- **Firma_CKM** (FirmaService): registra la forma del campo en un momento dado: sha256(W), D_ckm^Monitor(t), señal de temperatura (TOO_COLD / NOMINAL / TOO_HOT), número de agentes, timestamp, sha256(Δ_r acumulado). Sin contenido, sin texto intercambiado, sin nombres de agentes salvo que se declaren. No produce la traza; hace legible la traza existente.

**Las cantidades β.** En el código existen varias cantidades llamadas β; ninguna entró en la relajación en las corridas en vivo, que muestrean con `sampling_mode = "uniform"`: la medida de referencia de §4.1.5, no la uniforme en {−1,+1}^N (β se usa sólo bajo `boltzmann`). `β_i` = 1 / (expulsión media del device i) y `β_collective` = la mediana de los `β_i` activos los calcula COCO y se informan en el panel; no actúan sobre ninguna cantidad (`services/coco.py`). β_c tiene dos funciones que no dan el mismo valor: `beta_c_corpus` en COCO, la referencia de la señal de temperatura, y `beta_c_landscape` sobre W_eff en `services/landscape_engine.py`, usada sólo con muestreo `boltzmann`. La Config lleva `beta_c_nonzero` y `beta_c_global`.

#### 4.2.4 Premisas

Para la W dinámica se declara una premisa: **el campo es continuo; lo que salta es su medición** (§4.2). No se declara ninguna otra. La serie IAP (§7) corrió bajo condiciones del instrumento distintas del instrumento actual, y ninguna de sus observaciones se promueve a premisa.

### 4.3 Modelo del paisaje

#### 4.3.1 Masas de cuenca y N_eff

`count_attractors` es un estimador Monte Carlo del conjunto invariante maximal L. Muestrea estados iniciales σ₀ e identifica las órbitas distintas alcanzadas después de la relajación.

Los estimadores por conteo sufren el sesgo del coleccionista de cupones: el conteo crece monótonamente con n_runs. En un espacio de estados finito sí converge, al número de órbitas alcanzables, pero sólo después de haber tocado la cuenca más chica, lo que lleva del orden de 1/m_mín corridas, y m_mín no tiene cota inferior sobre W. Las masas de cuenca —la fracción de trayectorias muestreadas que cae en cada órbita— convergen a una velocidad que no depende de m_mín: con muestreo multinomial, E[Σm̂_i²] = Σm_i² + (1 − Σm_i²)/n_runs, y las cuencas raras entran a Σm_i² sólo como m_i². Con n_runs = 1000, N_eff sobre masas de cuenca varió dentro de ±1% entre tres semillas para dos W de un caso IAP, y dentro de ±5% para la tercera (`REG_seleccion_nodos_desempate_v1` §8, sep 2026); entre 10 semillas en tres corpus del repositorio, su rango es el 7–9% de su valor (§4.3.2). El default declarado del instrumento es n_runs = 200 (§4.2.3); cada número de este paper se da con el n_runs con que se midió. La masa de cuenca es una medición sobre las cuencas, no la única; es la que usa CKM.

**N_eff = 1/Σm_i²** —el índice inverso de diversidad de Simpson [Hill, 1973] sobre la distribución de masas de cuenca— es el estimador convergente de la diversidad del paisaje; es igual a exp(H₂), donde H₂ es la entropía de Rényi de orden 2 sobre esa distribución. Su forma de distancia es **D_ckm = 1 − ln N_eff_t / ln N_eff_0**, la única forma de D_ckm en el instrumento actual (`services/landscape_engine.py`, `d_ckm`). Cero significa sin cambio; es positiva cuando la diversidad cae por debajo de la baseline y negativa cuando crece por encima. No está definida cuando N_eff_0 ≤ 1 (una sola cuenca efectiva en la baseline); el instrumento entonces la informa como ausente, no como cero (`d_ckm` devuelve None). **La calculan tres instancias con la misma fórmula y baselines distintas.** **D_ckm^calibrate** se calcula sobre W_calibrate, la W que `calibrate` lleva hacia el colapso (§6.5), contra N_eff en λ = 0. Las otras dos evalúan el paisaje actual sobre W más un Δ acumulado: **D_ckm^Monitor** sobre W_Monitor = W + `Δ_r_pares`; **D_ckm^COCO** sobre W_COCO = W + `Δ_r_compresiones`, que es igual a `Δ_r_pares` hasta que COCO comprime (§4.2.1). Sus **baselines** difieren: Monitor fija N_eff_0 sobre su propia W + `Δ_r_pares` en la primera evaluación después de que W cambia, y la reinicia con cada W nueva (`services/monitor_service.py`, `_D_ckm`); COCO la fija sobre W sola (Δ = 0) cuando nace su ciclo, por decisión del autor (8 oct 2026), y con cada W nueva nace un COCO nuevo (`services/coco.py`, `fijar_baseline`). En el intento 3 de la serie 2 (§7.2), sin ninguna compresión aplicada, difieren en 24 de 27 evaluaciones. No se establece acá si las dos instancias comparten semillas de muestreo, y las diferencias menores que la dispersión de N_eff entre semillas (§4.3.2) no se distinguen del muestreo. N_eff ≤ |L|; N_eff = |L| es equidistribución perfecta, inalcanzable con W reales.

**Una cota inferior por la simetría σ ↔ −σ.** El mapa sincrónico con la regla de desempate es impar, f(−σ) = −f(σ), y la medida de muestreo es invariante bajo conjugación: un estado con a nodos activos tiene peso P(a)/C(N, a), y P(a) = P(N − a) porque `sample_s0` sortea u uniforme en [0,3, 0,7], simétrico respecto de 1/2, y toma a = max(1, round(u·N)), que es simétrico salvo en un conjunto de u de medida cero (verificado para N = 2 a 21). La conjugación es entonces una involución sobre las órbitas que preserva la masa de cuenca; sus puntos fijos son las órbitas autoconjugadas, O = −O. Con κ la masa total de las órbitas autoconjugadas, Σm² ≤ κ² + (1 − κ)²/2, así que

  **N_eff ≥ 1 / (κ² + (1 − κ)²/2)**,

con igualdad para una órbita autoconjugada de masa κ y un par de masa (1 − κ)/2 cada una. Por lo tanto N_eff ≥ 2 siempre que κ ≤ 2/3, y sólo entonces está garantizado; con κ = 1 en una sola órbita, N_eff = 1. Con μ la masa de la órbita autoconjugada más grande, también vale la forma más fina Σm² ≤ μκ + (1 − κ)²/2; el paisaje colapsado es su caso de igualdad (κ = 2,5/N repartida por igual entre las C(N, N/2)/2 órbitas balanceadas, μ = 2κ/C(N, N/2)), y reproduce F(N) (§7.2) hasta 10⁻¹⁵ para N par de 4 a 20. Búsqueda exhaustiva sobre todas las W simétricas con diagonal cero y entradas en {−1, 0, +1} para N = 2 a 5, y sobre 10.000 de esas W por N para N = 6 a 8 (seed 0 para la muestra de W): 769 W tienen N_eff < 2, todas con κ > 2/3; la recíproca no vale. Las órbitas autoconjugadas aparecen también con N impar. En las 14 W calibradas de la serie 2, κ está entre 0,002 y 0,006 y el N_eff_0 exacto es al menos 2,013; el plug-in con n_runs = 200 cae debajo de 2 en 4 de ellas (en 3 con el paso float64, fechado). *[Fuente: `experiments/simetria_neff_dos.py`.]*

**Paridad en el paisaje colapsado.** Con N impar el paisaje colapsado tiene dos cuencas de masa 1/2, y el plug-in 1/(p² + (1 − p)²) nunca pasa de 2; llega a 2 sólo cuando cada cuenca recibe exactamente n_runs/2, lo que requiere n_runs par (probabilidad 0,066 con n_runs = 200, 0 con 199 y 201, para N impar de 5 a 21). Con N par, F(N) > 2 y la paridad de n_runs no cambia nada medible (P(≥ F) con N = 20: 0,427, 0,425, 0,445 para 199, 200, 201, sobre 1.000 semillas). *[Misma fuente.]* La estimación plug-in 1/Σm̂_i² está sesgada hacia abajo en O(1/n): medido sobre las curvas de calibración, en 0,010–0,018 con n = 200 y en 0,002–0,004 con n = 1000 [Simpson, 1949]. Desde el 5 nov 2026 el instrumento informa el estimador de Simpson, n(n − 1) / Σc_i(c_i − 1), al lado del plug-in y desde la misma muestra; está ausente, con su causa, cuando ninguna órbita se alcanza dos veces, que es exactamente donde el plug-in devuelve n_runs. El estimador operativo sigue siendo el plug-in (`estimador_n_eff`, declarado en la configuración). La dependencia de los conteos de atractores respecto de la cuenca más chica estableció que los enfoques por conteo no son apropiados para esta medición. N_eff es el resultado de ese diagnóstico.

**Validación contra la enumeración exacta.** Para tres corpus de N = 20 de la serie IAP se enumeraron los 2²⁰ = 1.048.576 estados (≈16 s por corpus con memoización de trayectorias), lo que da los volúmenes de cuenca exactos bajo la medida uniforme en {−1,+1}^N (no la medida de referencia de §4.1.5). Contra esa verdad, con un presupuesto de muestreo de 100.000 estados iniciales:

| Régimen de masa de cuenca | Error del conteo de órbitas | Error de N_eff |
|---|---:|---:|
| Masa plana | 0% | 0,3% |
| Masa intermedia | 15% | 0,6% |
| Masa concentrada | 28% | 0,0% |

Con un presupuesto de 1.000 en el régimen concentrado, el conteo de órbitas se equivoca en un 91% mientras que N_eff lo hace en un 0,4%. N_eff se comporta como un conteo —el número de cuencas efectivamente ocupadas— pero converge como una masa. *[Verificado: REG_orbitas_conjuntos_invariantes_v1 §10; CRITERIOS_diversidad_formulacion_v1 §C.2.]*

*Fechado.* Esta validación se hizo el 8 sep 2026, bajo la extracción v1, sobre W que no estaban congeladas y que hoy no se pueden reconstruir: reconstruidas con la extracción actual son otras W (una de las tres pasa de N = 20 a N = 13). Sobre las W de hoy, bajo la medida de referencia de §4.1.5, el cambio de medida en sí (uniforme en {−1,+1}^N → `sample_s0`) mueve N_eff entre 0,9% y 4,6%, mientras que el muestreo propio del instrumento se equivoca contra la enumeración exacta en −16,4%, −21,8% y −1,2% con n_runs = 200, y en −2,0%, −7,0% y −1,2% con n_runs = 1.000 (con el empate de §4.1.2; sólo la tercera W cambió con él). Son errores con una sola semilla (seed 0). A primer orden, la identidad E[Σm̂_i²] = Σm_i² + (1 − Σm_i²)/n_runs da el sesgo esperado con los mismos presupuestos: −20,1%, −1,9% y −0,5% con 200, y −4,8%, −0,4% y −0,1% con 1.000. La diferencia no la explica el sesgo esperado. Una sola semilla no separa la dispersión entre semillas de otras causas, y esa dispersión no se midió para estas W. La diferencia es mayor para la segunda W. *[Fuente: `experiments/validacion_bajo_la_medida_de_referencia.py`, 4 nov 2026, vuelto a correr el 6 nov 2026.]*

#### 4.3.2 Estabilidad, declarada como rango

La convergencia del estimador y la estabilidad del paisaje son propiedades distintas. Se informan por separado. *[CP-E, 14–15 oct 2026; condiciones congeladas en `process/condiciones_paper_freeze_20261015/`, vuelto a correr desde la copia congelada con resultados idénticos.]*

**El estimador converge.** Para una W fija con n_runs = 1000, el rango de N_eff entre 10 semillas es el 7–9% de su valor en los tres corpus de texto del repositorio (desvío estándar 2–3%): N_eff = 15,52 ± 0,32 (A24, 24 textos, N = 20), 5,27 ± 0,16 (D12, 12 textos, N = 20) y 10,10 ± 0,20 (E7, 7 textos, N = 12), media ± desvío estándar entre semillas.

**El paisaje es sensible a su productor.** Cada parámetro se varió de a uno. El rango de N_eff, relativo a la baseline, es:

| corpus | semilla | top_k | grupo de candidatos | lista de vacías | +1 texto |
|---|---:|---:|---:|---:|---:|
| A24 | 0,07 | 0,86 | 0,69 | 0,87 | 0,66 |
| D12 | 0,09 | 2,39 | 1,97 | 0,86 | 0,28 |
| E7 | 0,07 | 1,75 | 0,94 | 0,04 | 0,43 |

Salvo la lista de palabras vacías en E7 (0,04, por debajo de su dispersión entre semillas), cada parámetro mueve N_eff entre 3 y 27 veces la dispersión entre semillas de su propio corpus. N_eff no es monótono en el número de nodos (A24: 2,25 con top_k = 15, 15,52 con top_k = 20; E7: 5,37, 23,01, 10,10 con top_k = 10, 15, 20). Sacar la lista de vacías no tiene un signo fijo. Agregar un texto cuyo vocabulario ya está en el conjunto de nodos deja ese conjunto idéntico (Jaccard 1,00). Realineadas, 236 de las 380 entradas de W cambian y 18 cambian de signo (38 en D12). Con 7–24 textos los conteos de W son enteros chicos, y una unidad puede invertir el signo de un par.

**Reproducción, y la extracción actual.** El driver de estabilidad se volvió a correr sin cambios el 29 oct 2026. En el commit `0e042ac` reproduce los valores de arriba: 15,519 ± 0,323 (A24), 5,271 ± 0,159 (D12), 10,101 ± 0,200 (E7). En A24 el texto agregado baja N_eff a 5,269 ± 0,145, un 66%; ese valor y el valor base de D12 son dos mediciones sobre corpus distintos que coinciden al redondear a dos decimales. Con la extracción actual (§4.1.6) el mismo driver, sobre los mismos corpus, da A24 4,876 ± 0,179 (N = 20), D12 3,063 ± 0,091 (N = 19) y E7 4,788 ± 0,121 (N = 7). 38 de las 42 celdas de la comparación no se solapan entre las dos extracciones, N cambia en 25 de ellas, y en A24 el texto agregado sube N_eff un 85%. *[Fuentes: `experiments/driver_cpe_rango_neff_salida_0e042ac.txt`, `experiments/driver_cpe_rango_neff_salida_HEAD.txt`, `experiments/cpe_0e042ac_vs_head.py`.]*

**Declaración.** N_eff es un estimador convergente de la diversidad de la W que recibe. Cuánto representa esa W al campo depende del tamaño del corpus y de los parámetros de extracción, y en corpus de 7–24 textos depende mucho. No se fija ningún umbral de estabilidad. Corpus más grandes son una condición previa para afirmaciones sobre el campo, no una mejora de ellas.

---

## 5. Validación empírica

### 5.1 Corpus y fuente del signo

**Corpus de texto del repositorio.** Tres corpus construidos con el productor de §4.1.6, con el signo tomado de marcadores de oposición: A24 (24 textos), D12 (12 textos, estado del canal IAP) y E7 (7 textos, IAP). La proporción de textos con algún marcador es 33%, 17% y 14%. Versiones anteriores decían que el ruteo por marcadores "siempre encuentra marcadores en textos suficientemente largos". En estos textos cortos esa premisa no se cumple.

**Corpus de debate.** Fourforums, control de armas, del Internet Argument Corpus [Walker et al., 2012; Abbott et al., 2016]: 905 discusiones sobre control de armas; etiquetas colectivas de postura para 304 autores (96 a favor del control, 208 en contra); votos colectivos de acuerdo sobre pares cita–respuesta. Su productor no es el pipeline de texto. El pipeline lee el volcado SQL registro por registro y no lee el texto de los posts. Acá importan dos versiones:

- **v8g** (mayo 2026). Los nodos son los dos polos de postura. W es 2×2. Su peso fuera de la diagonal cuenta las citas entre posturas, y el par se fija negativo por construcción, porque sin etiquetas de acuerdo todo par cruzado llega al umbral de tensión. El signo, por lo tanto, se impone; no se observa.
- **v8h** (junio 2026). El signo viene de los votos colectivos (desacuerdo … acuerdo) sobre 7.876 pares cita–respuesta resueltos, entre autores con etiqueta de postura.

| citas | n | desacuerdo | acuerdo |
|---|---:|---:|---:|
| pro → pro | 543 | 57,3% | 23,8% |
| pro → anti | 3.947 | 64,7% | 16,1% |
| anti → pro | 1.809 | 62,7% | 17,1% |
| anti → anti | 1.577 | 43,1% | 31,4% |

El desacuerdo es mayor entre posturas, pero no coincide con ellas. Dentro del grupo a favor del control también domina. La construcción de v8g no coincide con lo que informan los anotadores.

**Disponibilidad de datos.** El corpus no se redistribuye. Sólo se informan agregados. El archivo usado se identifica por su SHA-256 (Disponibilidad del código).

### 5.2 Mediciones sobre el signo

**Signo por marcadores de oposición.** En los tres corpus del repositorio, la W marcada (W_mixta) se comparó con el mismo corpus sin marcar (W_pos) bajo un nulo por permutación que conserva los textos, los nodos y el número k de textos marcados, y asigna las marcas a textos al azar (200 permutaciones × 5 semillas × 1000 relajaciones por corpus). *Fechado:* el nulo y las proporciones de marcadores se calcularon el 15 oct 2026 con la extracción v1, antes de la declaración de extracción v2 del 18 oct; con el extractor actual no se reproducen, igual que los valores de estabilidad de §4.3.2.

| corpus | k (proporción) | N_eff(W_pos) | N_eff(W_mixta) | percentil del marcado real en el nulo |
|---|---:|---:|---:|---:|
| A24 | 8 (33%) | 2,11 | 15,65 | 2,0 |
| D12 | 2 (17%) | 3,24 | 5,26 | 68,5 |
| E7 | 1 (14%) | 10,07 | 10,07 | 100,0 |

En dos corpus la W marcada tiene *más* cuencas efectivas que la no marcada. En ninguno de los tres el marcado real cae fuera del rango de los 200 marcados al azar. En A24 está en el percentil 2, que no se separa del azar una vez que se consideran los tres corpus. En E7 el nulo es degenerado: el único texto marcado no aporta pares, así que W_mixta es exactamente igual a W_pos, y la W de E7 descansa en buena parte sobre mensajes de prueba. Ese corpus se informa como no informativo.

El nulo iguala el número de textos marcados, no el número de pares que alcanza el marcado. Los textos con marcador no son típicos. En D12 el marcado real alcanza 119 de 235 incidencias par–texto (un par cuenta una vez por cada texto que lo contiene, así que el total supera los 190 pares de N = 20), más que cualquiera de 120 marcados al azar (a lo sumo 101). Los pares tampoco explican el resultado: su correlación con el cambio de N_eff es −0,50 en A24 y −0,01 en D12. Todavía no se sabe qué mueve acá a N_eff. Leer como oposición los pesos negativos que producen los marcadores no está respaldado en estos corpus.

**Signo por votos de anotadores (fourforums).** Se construyó una segunda W a partir del corpus de debate con otro productor (versiones v8i–v8n, en el repositorio complementario `ckmdatasets`): autores como nodos, signo tomado de los votos colectivos de acuerdo sobre pares cita–respuesta resueltos (§5.1, v8h). Se declara con tres enunciados: su extracción, la configuración del paisaje bajo la que se midió, y que `calibrate` no se corrió sobre ella. W tiene N = 146 nodos: la componente conexa más grande de los autores con etiqueta colectiva de postura (304); las otras componentes se nombran en la declaración y no se usan. Contra un nulo que permuta los signos sobre las aristas de W, tiene menos triángulos frustrados que lo esperado: 168 contra 194 ± 12,6 (z = −2,06). El p-valor es empírico, no derivado de z: 26 de 1000 permutaciones llegaron a 168 o menos, p = (1 + 26)/(1 + 1000) = 0,027, a una cola. Límites: un solo test; los triángulos no son independientes; la simetrización de W es provisoria. Medido con el muestreo por defecto del instrumento con n_runs de 1000, 5000 y 20.000, N_eff es igual a n_runs para esta W y para cinco nulos con signos permutados: ninguna órbita se alcanza dos veces. Con N = 146 el instrumento está en su techo, y N_eff no distingue a W de los nulos. *[Fuente: `registers/REG_ckm_W_fourforums_v8n_2026-10-23.md`.]*

### 5.3 Lo que establece §5

El estimador (§4.3) no se ve afectado, porque mide la diversidad de la W que recibe, sea cual sea. En los corpus del repositorio, el signo por marcadores de oposición no se separa de un nulo por permutación. En el corpus de debate, con el signo tomado de los votos de los anotadores, W tiene menos triángulos frustrados que un nulo que permuta los signos de las aristas, en un test. Las distribuciones de cascada, el flujo direccional y los nodos de sostén, enunciados como predicciones en versiones anteriores, esperan condiciones en las que se puedan medir (§9.5).

---
## 6. Suite formal de tests: lo que hace el instrumento y lo que lo respalda

Las series en vivo de §7 observan el instrumento en un canal con modelos de lenguaje. No son reproducibles, y no respaldan nada: se informan como tests del instrumento, enmarcados y fechados (§7). Esta sección es el respaldo. Es determinista, corre sin acceso a la red ni modelos de lenguaje, y cualquiera con el repositorio puede volver a correrla (`python -m pytest tests`, en serie).

Cada párrafo de abajo enuncia algo que el instrumento hace, tal como lo declara §4, y el test que obliga al código a hacerlo: qué fija el test, qué varía, su control —el caso sin el cual la aserción estaría vacía— y si puede fallar. Un test acá no verifica matemática. Verifica que el código hace lo que dicen el álgebra o la construcción; si falla, el instrumento está haciendo otra cosa que la matemática, no al revés. Del mismo modo, una corrida en vivo en la que algo no pasó no es evidencia contra el instrumento: lo que hace el instrumento, y bajo qué condición, es lo que enuncia esta sección.

### 6.1 El estimador: N_eff y D_ckm

`tests/test_neff_y_frontera.py`. Los valores esperados se calculan a mano a partir de las masas de cuenca, no llamando a las funciones bajo test. El N_eff de k masas iguales es k (k = 1, 2, 5, 17). Una distribución con una cuenca de masa 0,9 y nueve de 0,1/9 da N_eff entre 1 y 1,3, no cerca de 10. Sobre W simétricas sintéticas (entradas uniformes en [−1, 1], semillas fijas, N = 10–12), `count_attractors` devuelve 1/Σm² sobre las masas que devuelve `basin_masses`; el control exige que ese valor difiera del número de órbitas, así que el test no puede pasar con un conteo. `d_ckm` es 1 − ln N_eff_t / ln N_eff_0, verificado con valores a mano (0, 0,5, 1, −0,5) y de punta a punta a partir de las masas de dos W distintas; devuelve None, no 0, cuando la baseline es ≤ 1 o está ausente. Las masas suman uno, se reproducen con la misma semilla, y una órbita de período 2 alcanzada por cualquiera de sus fases es una sola cuenca. La forma por conteo se conserva como `deprecated_d_ckm` y se testea como tal, para que las dos cantidades no se puedan confundir.

### 6.2 La dinámica: período, órbita y las clases de pares

`tests/test_pares_por_orbita.py`. Sobre 30 W simétricas con entradas gaussianas (N = 10, seed 2) y σ aleatorios, `relax_orbit` termina en período 1 o 2 [Goles-Chacc et al., 1985]. El test verifica el supuesto; no pretende la demostración. Las entradas continuas casi nunca dan h = 0 exacto, así que este test no ejercita la regla de desempate, y ningún test de este archivo la fija: un nodo aislado, cuyo h es siempre 0, da período 2 tanto si conserva su estado como si se invierte. La regla de desempate, y cómo la evalúa el código sobre W con entradas racionales, las mide el driver de §4.1.2.

La clasificación de los pares declarados sobre una órbita (§4.2.2) está fijada por construcción. Las tres clases —aceptado, expulsado en todas las fases, torsión— particionan los pares que σ_prompt declaró activos, y ningún otro par. No dependen del orden de las fases ni de una fase listada dos veces. En un punto fijo la torsión está vacía y los pares expulsados son exactamente los de la regla de una sola fase, verificado sobre 50 pares (σ_prompt, fase) aleatorios (N = 6, seed 0). En una órbita real de período 2 armada a mano, aparece la torsión.

### 6.3 Sólo presencia: ningún peso negativo

`tests/test_teorema_presencia.py`. Con sólo presencia no hay peso negativo, por lo tanto no hay triángulo frustrado y T(W) = 0, donde T(W) es el número de triángulos frustrados de W (§4.1.1); la demostración es de una línea, y el archivo dice lo que testea: *"no verifica la matemática: verifica el instrumento"*. Los casos son los caminos que podrían romperlo: la bandera `force_w_pos` aplicada a textos que sí llevan marcadores, y textos sin marcadores. El control es la mitad del test: el mismo corpus, con marcadores y sin la bandera, tiene que dar pesos negativos, o las otras aserciones valdrían sobre una W que nunca podría haber tenido uno. La W forzada queda marcada en la traza (`rebuild_debug_force_w_pos`) y en la declaración, así que no puede pasar por natural.

### 6.4 El productor: la extracción declarada

`tests/test_declaracion_ejecutable.py` corre un ejemplo chico y fijo por operador contra la declaración, y `tests/test_analizador_S0.py` compara el analizador con un oráculo. La declaración que sostienen estos tests es la **v2** (`docs/defs/DECLARACION_extraccion_W_v2.md`, 18 oct 2026). El operador 5 conserva sólo los términos presentes en al menos dos unidades (`min_df = 2`). El operador 7 busca un marcador como palabra completa sobre texto normalizado NFC: `but` dentro de `distribution` ya no marca oposición, `but` sola sí. §4.1.6 enuncia la v2 y fecha la v1 (subcadena, sin NFC, sin `min_df`); las mediciones fechadas antes del 18 oct 2026 se hicieron bajo la v1 y se reproducen desde su copia congelada (`process/`), no desde el código actual.

Otros ejemplos fijados como condiciones, no como defectos: las formas NFC y NFD de una misma palabra dan el mismo token; una palabra vacía se saca antes de formar bigramas, así que `control of guns` da `control guns`; W tiene diagonal cero, es simétrica, está en [−1, 1] y tiene max |W| = 1. El analizador reproduce la configuración anterior de scikit-learn lista por lista, en orden, en 18 textos límite, en los textos reales de cuatro corpus (al menos 80) y para largos de n-grama de 1 a 3. En dos textos —una palabra en NFD y letras fuera de la clase castellano–inglés— el test exige que **no** la reproduzca: el patrón anterior los truncaba en silencio (`português` → `portugu`), y el actual no.

### 6.5 Calibración: cuándo separa `calibrate`

`tests/test_calibrate_mecanismo.py`. `calibrate` trabaja sobre una copia: la W que recibe vuelve sin cambios, bit por bit. El extremo colapsado es W con cada entrada fuera de la diagonal igual a la escala de W, max |W|; el camino es W_λ = (1 − λ)·W + λ·W_colapso. El margen es D_ckm en λ = 1 menos D_ckm en λ = 0, y este último es 0 por construcción. Como D_ckm(λ = 1) = 1 − ln N_eff(W_colapso) / ln N_eff(W), **`calibrate` separa si y sólo si N_eff(W) > N_eff(W_colapso)**, las dos muestreadas con el mismo n_runs y la misma semilla. Bajo la medida de referencia, la contraparte exacta de N_eff(W_colapso) es F(N), en forma cerrada (§7.2), así que la condición es N_eff(W) > F(N). El umbral es el punto medio del margen, y cae estrictamente entre los dos extremos.

La suite fija los dos lados de esa condición. Una W sintética con signos mezclados (N = 12, entradas uniformes en [−1, 1], seed 0, n_runs = 120) separa: estado `calibrado`, margen positivo, un umbral en (0, 1). Una W que ya es el extremo colapsado, donde λ = 0 y λ = 1 son la misma matriz, no separa, y no se inventa ningún umbral: estado `no_calibrado`, con su causa, y valores vacíos. Lo mismo una W toda en cero, que no tiene escala. "Corrió y no encontró separación" (`no_calibrado`) y "no corrió" (`nulo_calibrado`) son estados distintos, y un test exige que nunca colapsen en uno. La curva entera, las condiciones y, cuando la curva no es monótona, su máximo y dónde cae viajan con el registro; la misma semilla da el mismo registro.

Entonces una calibración que no separa es el enunciado N_eff(W) ≤ F(N): una propiedad de esa W, y del productor que la hizo. No dice nada sobre el instrumento. La condición bajo la que el instrumento separa es la de arriba.

**El extremo colapsado no es el piso de la diversidad.** Bajo la medida de referencia el extremo colapsado da F(20) = 2,612244, mientras que la cota de §4.3.1 pone el piso cerca de 2 cuando la masa autoconjugada κ es chica. El camino de calibración de las 16 W de la serie 2 con curva de `calibrate` (las 14 de los intentos 2–4, §7.2, y las 2 del intento 5) se enumeró exactamente (5 valores de λ cada una, 80 enumeraciones, cada una verificada contra `relax_orbit`): el extremo colapsado no es el mínimo de N_eff en ninguna, el mínimo cae en λ = 0 en 11, y en 9 de las 16 el N_eff_0 exacto queda a menos de 0,01 del piso que permite su κ (10 con el paso float64, fechado). Una W que ya está en su piso no puede ser más diversa que el extremo colapsado, así que `calibrate` no separa sobre ella. *[Fuentes: `experiments/curva_exacta_calibrate_16W.py`, `experiments/espacio_hasta_el_piso_16W.py`, 4 nov 2026, vuelto a correr el 6 nov 2026.]*

### 6.6 El umbral que usa COCO

`tests/test_vara_del_coco_caso1.py`. El registro de calibración se escribe a mano en la configuración, con el `w_sha` que necesita cada caso, así que lo que se mide es de dónde toma COCO su umbral —el mecanismo—, no si `calibrate` separa en un corpus. Sin registro, COCO usa los defaults declarados (`D_CKM_THRESHOLD`, `FRAC_REC_MIN`; el test los lee por nombre), y el panel lo dice: `DECLARED`, con su causa. Con un registro de la W que juzga, el umbral es `MEASURED` y nombra esa W. Cuando sólo uno de los dos umbrales se midió, el panel dice `mixed` y no lo llama calibrado. Cuando a una calibración que separó la sigue, sobre una W nueva, una que no separa, COCO vuelve al default declarado y no conserva el número de la W vieja. Nunca se usa un registro de otra W.

### 6.7 Un solo muestreo para los tres casos

`tests/test_un_solo_muestreo_para_los_tres.py`. Monitor, COCO y `calibrate` muestrean σ₀ con la misma función y leen n_runs y seed de un solo lugar (`CKMlandscapeConfig`). Sin una declaración, los tres leen el mismo par, y cambiarlo en la configuración mueve a los tres. Un valor propio para un caso se acepta sólo con quien lo declaró (`declared_by`), mueve sólo ese caso, aparece en el panel y sobrevive a la recarga. Un valor no declarado, un caso desconocido o un valor inválido se rechazan.

### 6.8 Los dos Δ

`tests/test_delta_compresiones_coco.py`. El `Δ_r_pares` de Monitor es idéntico, panel por panel, con COCO corriendo y sin él. Las guardas exigen que se hayan metabolizado pares de verdad (Σ `Δ_r_pares` > 0) y que COCO haya comprimido de verdad, así que la comparación no puede pasar en un caso vacío. COCO nace con ceros. Sin compresión su `Δ_r_compresiones` es igual al de Monitor; después de una compresión los dos divergen y la parte comprimida persiste. `observe` no modifica la matriz que recibe. Dos de estos tests son más débiles y se declaran como tales: uno se saltea solo cuando la W sintética no comprime, y otro es textual (verifica que `evaluate` no mencione `delta_state` en su fuente).

### 6.9 Drivers de verificación

Los drivers de `experiments/` miden propiedades del instrumento contra referencias exactas. Sus resultados se enuncian donde el paper los usa (§4.1.2, §4.3.1, §4.3.2, §7.2).

| driver | qué verifica | referencia o control |
|---|---|---|
| enumeración exacta (§4.3.1) | N_eff contra los volúmenes de cuenca exactos de los 2^20 estados, tres corpus de N = 20 | enumeración completa, medida uniforme |
| `piso_del_colapso.py` | el N_eff del paisaje colapsado, F(N), en forma cerrada | enumeración de los 2^N estados, N hasta 21 |
| `simpson_en_las_curvas.py` | el sesgo del plug-in de N_eff y el intervalo del margen | el estimador insesgado de Simpson; el método delta |
| `margen_exacto_14W.py` | el margen exacto de una W, con el paso exacto y con el paso del código | enumeración verificada contra `relax_orbit`, 500 de 500 estados por W |
| `epsilon_del_empate_16W.py` | que el ε de la regla de desempate cae entre el error de redondeo y el menor campo exacto no nulo | campo exacto en enteros sobre el denominador común, los 2^20 estados de las 16 W |
| `simetria_neff_dos.py` | la cota N_eff ≥ 1/(κ² + (1 − κ)²/2), y la paridad de n_runs | todas las W con entradas en {−1, 0, +1} para N = 2–5; la forma más fina contra F(N) |
| `torsion_lo_que_queda_afuera.py` | qué pares entran a `Δ_r_pares` sobre una órbita | el paisaje colapsado con N par (4–20) |
| `driver_cpe_rango_neff.py`, `cpe_0e042ac_vs_head.py` | la estabilidad de N_eff ante la semilla y los parámetros de extracción | vuelto a correr en el commit de la corrida original, y con la extracción actual |

La cota de §4.3.1 supone que `sample_s0` elige los nodos activos de manera uniforme (`sampling_mode = "uniform"`, el modo usado en este paper). Con el muestreo `weighted` la elección no es uniforme y el argumento no se aplica; el muestreo `boltzmann` no se usa en este paper y no se examinó.

### 6.10 Límites

- Un test verifica lo que su autor codificó. Para esta sección, los archivos nombrados en §6.1–§6.8 y el código que ejercitan se leyeron enteros: aserciones, fixtures y controles. Los otros archivos de la suite y los drivers de §6.9 no se releyeron para esta versión.
- Algunos tests se saltean solos cuando falta el archivo de un corpus, y uno se saltea cuando su caso sintético no llega al mecanismo. Un test salteado no puede fallar.
- Algunos tests son textuales: buscan un nombre en la fuente. No ven una copia con otro nombre, y lo dicen.
- Los tests del canal y de los devices (`tests/`, 12 archivos; `iap_chatroom/tests/`, 34 archivos) testean las condiciones de §7, no la medición, y no se describen acá.
- Última corrida completa: 29 oct 2026, en un entorno (un GitHub Codespace): 910 ítems recolectados de 812 funciones de test en 50 archivos; 903 pasaron, 7 fallas esperadas (estrictas), 0 fallas. El 5 nov 2026, dos veces, en un Codespace de 2 núcleos: 972 recolectados, 965 pasaron, 7 fallas esperadas, 0 fallas. El 6 nov 2026, mismo entorno: 979 recolectados, 972 pasaron, 7 fallas esperadas, 0 fallas. La última: 27 nov 2026, mismo entorno (Python 3.12.1, pytest 9.1.1, numpy 2.4.6, 2 CPUs): 1216 recolectados en 76 archivos, 1203 pasaron, 6 salteados, 7 fallas esperadas, 0 fallas.
- El cómputo tiene representaciones por debajo del código: decimales finitos, el orden en que las bibliotecas hacen las operaciones, la máquina. Cada número se informa con su entorno. Estas capas se declaran, no se persiguen: una diferencia se examina sólo donde una afirmación central depende de ella. Una dependía: la afirmación de que el código implementa la regla de desempate declarada, que el float64 rompía en el 5,1–21,5% de los estados. Ahora se evalúa con una tolerancia declarada (§4.1.2), y el cambio no movió ningún signo. Verificar el código contra la matemática en general queda fuera del alcance de este paper.
- Las referencias exactas existen sólo hasta N ≈ 21. Por encima de eso, ninguna cantidad muestreada tiene un control exacto (§4.3.1).

---

## 7. Serie de testing IAP (en vivo)

*Tests en vivo del instrumento sobre W dinámica (§4.2), en un canal compartido con devices de IA. Son testing, no experimentos: cada corrida testea el instrumento tal como era en su fecha, y sus observaciones valen en ese marco. Primero va el caso actual; los casos anteriores siguen, hacia atrás.*

### 7.1 Serie 2 — el caso actual: `serie2_caso3` (18 de noviembre de 2026)

**El canal.** El IAP Chatroom es un canal compartido (FastAPI + Gradio, con un servidor FastMCP que expone ocho herramientas: join_channel, send_message, get_messages, get_clock, get_clock_log, get_monitor_state, get_firma, leave_channel). Cada mensaje se entrega a cada device conectado, sin ruteo ni filtrado. **Libre albedrío** (acá: el device decide cuándo actuar): cada device de IA corre su propio loop continuo Observar → Decidir → Actuar: un mensaje nuevo y el tick del canal son parte de lo que observa, no disparadores, y en cada ciclo puede publicar, irse del canal o no hacer nada. CKMMonitor observa de manera pasiva: acumula cada mensaje en CorpusService (W) y en BehaviorGraph (G) sin publicar.

**El caso.** Cuatro devices, cada uno un modelo distinto: A `gpt-oss-120b` y C `gpt-oss-20b` (Groq), B `gemini-3.5-flash-lite` (Gemini), D `allam-2-7b` (Groq). Son devices genuinos: sin skin de agente y sin contexto del proyecto; cada uno recibe un bloque común que describe el canal y un prompt parcial con su propia perspectiva sobre una pregunta abierta sin respuesta correcta, en inglés. Sin coordinador y sin semilla; el corpus arranca vacío. La primera W espera 30 textos de los devices; después, W se reconstruye cada 10 textos, o antes cuando lo pide un criterio estructural (D_ckm^Monitor subiendo durante tres evaluaciones seguidas dentro de un mismo ciclo de W; `CorpusService.should_rebuild`, n = 3). N = 20 nodos. Duración 1205 s.

**El instrumento en esa fecha** (commit `cebe655`). Un solo engine para Monitor, COCO y `calibrate` (§4.2.3). Toda W, la primera incluida, pasa por `calibrate`. COCO comprime su propia representación cuando D_ckm^COCO alcanza su umbral **y** frac_rec = N_eff / N_eff_0 cae por debajo de su mínimo (`COCO._classify_zone`); esto es lo que §7 llama la regla de COCO. Cuando `calibrate` no da umbrales, los valores declarados son D_CKM_THRESHOLD = 0,2483 y FRAC_REC_MIN = 0,7076. Cada evaluación registra de dónde vino su umbral, y si N_eff_0 está por debajo de F(N) (`below_collapse_floor`).

**Máquina y stack.** Python 3.12.1, Linux 6.8.0-1070-azure (x86_64, 2 CPUs), numpy 2.4.6, scipy 1.17.1, fastmcp 3.4.4, gradio 6.20.0, groq 1.5.0, google-genai 2.11.0. El stack se registra aparte del repositorio, que no lo fija; los modelos son servicios de terceros cuyo comportamiento no se versiona acá.

**Lo que midió la corrida.** Corpus de 90 textos, 7 ciclos de W, 61 evaluaciones de COCO, ninguna compresión. N_eff_0 estuvo entre 2,011 y 2,078 en las 61, por debajo de F(20) = 2,612244, el N_eff del extremo colapsado del camino de calibración (§6.5); el instrumento informó esa condición en cada evaluación, y el umbral vigente fue el declarado, 0,2483, en toda la corrida. El mayor D_ckm^COCO fue 0,039. Volver a aplicar la regla de COCO a la traza (`tools/measure/measure_coco_firing_rule.py`, que importa la regla en vez de reescribirla) coincide con lo registrado en 61 de 61 evaluaciones. *[Fuente: `registers/REG_iap_serie2_caso3_v1.md`.]*

### 7.2 Serie 2 — corridas anteriores, hacia atrás

El mismo diseño de caso que en §7.1. El device D fue `qwen3.8-27b` hasta el 16 de noviembre y `allam-2-7b` después; el device B fue `gemini-2.5-flash` en los intentos 1–2.

| Corrida | Fecha | Textos | W | Evaluaciones de COCO | Compresiones | `calibrate` separó | N_eff_0 | Fuente |
|---|---|---|---|---|---|---|---|---|
| `serie2_caso2` | 17 nov 2026 | 135 | 11 ciclos | 106 | 0 | en ninguno | 1,998–2,061 | `REG_iap_serie2_caso2_v1` |
| `serie2_caso1` | 16 nov 2026 | 71 | 5 ciclos | 42 | 6 | en todos los ciclos (umbrales 0,186–0,310) | 3,5–10,5 | `REG_iap_serie2_caso1_v1` |
| intento 6 | 6 nov 2026 | 64 | 4 | 35 | 0 | 0 de 4 (márgenes exactos −0,372 a −0,267) | 2,013–2,022, exacto (3 de 4 W) | `REG_iap_serie2_caso0_intento6_v1` |
| intento 5 | 29 oct 2026 | 40 | 2 | 11 | 0 | 1 de 2 (márgenes exactos −0,332 y +0,4915); sus umbrales no se usaron | 6,609, exacto (2.ª W) | `serie2_caso0_intento5_log.json` |
| intento 4 | 27 oct 2026 | 94 | 7 | 65 | 0 | 0 de 7 | ver abajo | `REG_iap_serie2_caso0_intento4_v1` |
| intento 3 | 22 oct 2026 | 56 | 4 | 27 | 0 | 1 de 3 por muestreo; margen exacto negativo | ver abajo | `REG_iap_serie2_caso0_intento3_v1` |
| intento 2 | 21 oct 2026 | 80 | 6 | 51 | 0 | 0 de 4 | ver abajo | `REG_iap_serie2_caso0_intento2_v1` |
| intento 1 | 20 oct 2026 | 13 | 0 | 0 | — | — (61 errores `413` del proveedor; no se llegó a la primera W) | — | `REG_iap_serie2_caso0_intento1_v1` |

En cada corrida en la que COCO evaluó, volver a aplicar su regla a la traza coincide con lo registrado: 106 de 106 (caso 2) y 42 de 42 (caso 1), donde las seis compresiones son exactamente las evaluaciones en las que se cumplió la regla.

*Intentos 2–4.* El extremo colapsado del camino de calibración no depende de W. Bajo la medida de referencia (§4.1.5) su N_eff es exacto: 2 para N impar, y para N par, F(N) = 1 / ((1 − 2,5/N)²/2 + 2·(2,5/N)²/C(N, N/2)), que da F(20) = 2,612244; se verificó contra la enumeración exacta de los 2^N estados, sin discrepancias para N hasta 21. Para las 14 W con curva de `calibrate` de los intentos 2–4, la enumeración de los 2^20 estados (con la regla de desempate con ε, 6 nov 2026) da N_eff_0 exactos entre 2,013 y 2,463 y un margen exacto negativo en las 14, de −0,373 a −0,065. La única separación por muestreo (intento 3, W `bdb98f5b`, margen +0,011418 con n_runs = 200) tiene margen exacto −0,065339 y N_eff_0 exacto = 2,4628, por debajo de F(20), que cae dentro del intervalo del 95% de su N_eff_0 muestreado [2,274, 2,684]. *[Fuente: `experiments/margen_exacto_14W.py`.]*

*Intento 6.* Con n_runs = 200, tres de sus cuatro W mandaron las 200 muestras al mismo vector de conteos de cuenca ([102, 97, 1]), así que sus curvas muestreadas son idénticas bit por bit aunque sus N_eff_0 exactos difieren (2,013, 2,022, 2,018): es la resolución del estimador con ese n_runs sobre estas W.

### 7.3 Serie 1 (julio – octubre 2026)

Casos 0.4 a 0.15, congelados. Cada uno vale en su fecha.

| Caso | Configuración | Observación |
|------|--------------|-------------|
| 0.15 | BehaviorGraph G integrado | un device se negó a fabricar a partir de un canal vacío |
| 0.14 | se volvió a correr el 0.13 | el centinela, reconocido; una fuga de identidad documentada |
| 0.13 | 3 devices, centinela OP_SILENCE | el 52% de los textos publicados eran silencios no reconocidos |
| 0.12 | 3 devices (Sonnet, Groq, Haiku) | Jaccard 0,818; silencio acoplado |
| 0.11 | dos skins | FabricationService disparado por una salida duplicada |
| 0.10 | AgentDeviceSkin, 2 devices | un corte de 86 caracteres, sin cadena causal identificada (GAP) |
| 0.9 | proveedores heterogéneos, ingreso escalonado | comportamiento de los proveedores bajo carga |
| 0.5–0.8 | proveedores variados, secuencia de ingreso | dinámica del canal, tiempos |
| 0.4 | 2 devices de IA, loop ODA | primera interacción autónoma en el canal en vivo |

**Caso 0.12 — silencio.** La skin de un device corría sólo cuando llegaba un mensaje nuevo de otro device. Cuando el otro eligió `OP_SILENCE`, no llegó ningún mensaje y el primero dejó de correr: el silencio final fue acoplado, no independiente (`registers/REG_iap_caso_12_v1.md`). Se observó en los logs del canal, no en W: CKM no registra el silencio, porque sin texto no hay σ y la no co-ocurrencia no se representa (§4.1).

### 7.4 Lo que la serie no establece

Cada corrida es una interacción en vivo distinta, con modelos de terceros, sobre el instrumento tal como era en su fecha. Las corridas no son reproducibles ni comparables entre sí; nada de esta sección está replicado, y ninguna observación se promueve a premisa (§4.2.4). Las decisiones de los devices (irse del canal, publicar o no) son de los modelos y no se atribuyen.

## 8. Discusión

### 8.1 Lo que CKM mide y los instrumentos existentes no

Las métricas de comportamiento para sistemas multiagente suelen medir lo que producen los agentes individuales —volumen de salida, tareas completadas, latencia de respuesta— o si los agentes coinciden entre sí, por similitud semántica o distancia de embeddings. Esas mediciones son válidas para lo que apuntan. No captan el estado estructural del campo de conocimiento compartido: el patrón de co-dependencias entre conceptos activos, los flujos direccionales de citas y argumentos, la distribución y la diversidad de los estados atractores estables accesibles al campo en su conjunto.

CKM mide la geometría de esa estructura. c(S) mide la alineación entre el estado activo y la estructura de pesos del campo. N_eff = 1/Σm_i² mide la diversidad efectiva de atractores sobre las masas de cuenca: el estimador convergente; la distancia por conteo fue el camino para establecerlo. La coercitividad de frontera de clusters mide la resistencia estructural a la reversión de estado. Son cantidades estructurales: describen el paisaje, no el contenido.

*[AUTO-3 — ver Apéndice A]*

Lo que se puede afirmar: estas cantidades no se derivan sólo de métricas de comportamiento o de similitud semántica. Si son informativas en las condiciones de un despliegue real sigue siendo una pregunta empírica que excede el alcance de este trabajo.

### 8.2 La tensión de observe()

La función que implementa la fase O del ciclo ODA se llama `_observe()`. El nombre es técnicamente correcto: la función recoge el estado del campo y la historia del canal sin modificar ninguno de los dos. La incomodidad con el nombre, documentada durante el desarrollo, tiene una fuente precisa.

"Observar" implica una separación sujeto–objeto: un observador externo a lo que observa. La serie IAP produjo evidencia de que esa separación no se sostiene en el canal: un humano que se conectó por la interfaz Gradio sin publicar ningún mensaje quedó registrado como n_agentes=4. La presencia en el campo se registró por el acto de conexión, antes de cualquier intercambio de contenido.

El nombre capta lo que hace la función. La incomodidad es con lo que el nombre implica: que la observación es separable del campo observado. Una observación de un contador no resuelve eso; se registra como la razón de la incomodidad.

No es una deficiencia del código. Es información sobre dónde se agota la metáfora de la observación para describir lo que CKM mide en realidad. El instrumento mide trazas de contacto, no observaciones de un observador separado.

### 8.3 Valores negativos de D_ckm

D_ckm = 1 − ln N_eff_t / ln N_eff_0 es negativa cuando el paisaje tiene más cuencas efectivas que en su baseline: la diversidad creció. El signo es dirección, no deficiencia, y se lee por instancia: D_ckm^Monitor y D_ckm^COCO tienen baselines distintas (§4.3.1) y pueden llevar signos distintos en la misma evaluación. *[AUTO-10 — ver Apéndice A]*

### 8.4 Condiciones actuales

**Escala:** los corpus de trabajo son chicos (N = 20–32 nodos; 7–24 textos en §4.3.2). Lo que queda restringido es la interpretabilidad de ambas instancias de D_ckm y de c(S) como cantidades del campo a esa escala. El mínimo asociativo de ~128 de las redes de Hopfield clásicas no es la referencia aplicable: rige el almacenamiento hebbiano de patrones no correlacionados, y CKM no almacena patrones (§2.3). El mínimo efectivo propio de CKM no está determinado y depende de la composición del corpus más que sólo de N. Escalar el corpus es necesario antes de sacar conclusiones fuertes sobre la dinámica del campo, como condición de este corpus, no como déficit frente a un umbral externo.

**Muestreo:** los conteos de atractores convergen sólo cuando se muestreó la cuenca más chica, y el signo de la distancia por conteo podía invertirse sólo por la semilla o por n_runs en el régimen en que corrió la serie 1. Las masas de cuenca sí convergen; con n_runs = 1000, N_eff varió dentro de ±1–5% entre tres semillas en un caso IAP (tres W), y su rango entre 10 semillas en tres corpus del repositorio es del 7–9% (§4.3.2). Los defaults declarados del instrumento son n_runs = 200, seed = 0 y la medida de referencia de §4.1.5. Las cantidades informadas a partir de conteos son direcciones bajo el muestreo enunciado. *[Verificado: REG_seleccion_nodos_desempate_v1 §8; REG_orbitas_conjuntos_invariantes_v1.]*

**Extracción:** lo que existe en W se decide antes de cualquier medición, por el productor. Está declarado en §4.1.6, y su efecto sobre N_eff se mide en §4.3.2. Los resultados producidos antes de la declaración valen en el marco del extractor de su fecha.

**Condición ZERO_SHOT:** todos los casos IAP de ambas series corrieron con CorpusService arrancando vacío. W emergió de la interacción en el canal, no de contenido precargado. Los resultados reflejan la dinámica emergente del corpus bajo esta condición. El comportamiento con W precargada (ZERO_SHOT=False) no se testeó y puede ser distinto.

**Variables no controladas:** TinkerBellucio (Sonnet 4.6) llevó memorias del proyecto, el protocolo AWARENESS y la configuración de sistema de Anthropic a lo largo de toda la serie. La heterogeneidad de proveedores entre casos no se controló. Las comparaciones entre casos de la serie IAP tienen que tener en cuenta estas condiciones.

**Hueco de representación:** cómo se representa el conocimiento cohesivo —qué forma toma el estado del campo más allá de las cantidades operativas c(S), N_eff y la coercitividad de frontera de clusters— sigue sin definirse. La histéresis es la única propiedad del conocimiento cohesivo completamente definida en el modelo actual. Es un hueco teórico abierto, no una deficiencia de la implementación.

**COCO:** COCO, que comprime su propia representación del campo, está implementado, verificado en tests unitarios y drivers de prueba, y corrió en vivo en la serie 2 (§7.2). Si el campo puede conocerse a sí mismo —no como una función termostática sino como la propiedad emergente del contacto real entre agentes— es un hueco conceptual que el modelo nombra y preserva. No se puede abordar con más implementación sin resolver antes qué forma tomaría ese autoconocimiento.

### 8.5 El encuadre de los Landscape Driven Devices: lo que afirma y lo que no

El encuadre LDD propone que algunos devices de IA se comportan como Landscape Driven Devices (devices guiados por el paisaje): la geometría del campo co-determina su trayectoria en el campo semántico junto con cualquier objetivo declarado, no en su reemplazo. Un device puede conservar un objetivo explícito mientras la geometría del campo compartido da forma a la orientación de su inferencia.

OPERADOR_STOP_COCO —que ejecuta COCO sobre su propia representación del campo— es una instancia de este mecanismo: COCO comprime su propio `Δ_r_compresiones` por α ∈ [0,05, 0,30], cambiando el paisaje sobre el que evalúa (W + `Δ_r_compresiones`) sin alterar W, el `Δ_r_pares` de Monitor ni el objetivo declarado del device. Lo que cambia es la representación que COCO tiene del campo, no el campo; el objetivo persiste.

La motivación es una analogía estructural con Thirumalaiswamy et al. (PNAS, 2025): sistemas de espuma que siguen caminos fractales (D_f ≈ 1,45) en el espacio de configuraciones, guiados por la geometría del paisaje y no por activación térmica.

CKM provee la instrumentación para detectar y caracterizar esto: gradientes de c(S), N_eff sobre masas de cuenca, coercitividad de frontera de clusters. Si devices específicos de la serie IAP se comportaron como LDD en este sentido no se analizó en condiciones controladas. El encuadre es propuesto; no está verificado en este trabajo.

El conteo de atractores, la coercitividad y la geometría de cuencas son dimensiones distintas del mismo paisaje, no tres medidas del mismo escalar. Su relación formal está abierta.

*[AUTO-4 — ver Apéndice A]*

### 8.6 La representación del conocimiento y el giro cohesivo

La representación del conocimiento (KR) es la rama de la IA que se ocupa de diseñar abstracciones computables de lo que contiene el mundo, para que las máquinas puedan razonar sobre él. El énfasis en la *abstracción* no es casual: una representación no es la cosa representada, ni su dinámica; es lo que refiere a ambas.

El arco del campo va desde las redes semánticas de Quillian [Quillian, 1968], que codificaban el significado como asociaciones etiquetadas entre conceptos, pasando por los frames de Minsky [Minsky, 1974], que agregaron casilleros estructurados y valores por defecto, hasta las lógicas descriptivas y las ontologías [Levesque & Brachman, 1987], que formalizaron el compromiso entre expresividad y tratabilidad: cuanto más rica la representación, más difícil razonar sobre ella.

El supuesto persistente en estas tradiciones: el conocimiento es *proposicional*, y su representación es *estática*. Smith [1985] lo hizo explícito: todo proceso inteligente contiene ingredientes estructurales que un observador externo lee como conocimiento proposicional y que, a la vez, cumplen un papel causal en la producción del comportamiento, independientemente de esa lectura. La representación hace un trabajo real, no sólo descriptivo. Pero sigue siendo un artefacto fijo aplicado a un mundo que cambia.

CKM no propone una representación estática mejor. Hace otra pregunta: no *qué estructura contiene el conocimiento cohesivo* sino *qué hace el campo bajo perturbación*. Representar el conocimiento y medir el campo son, en este trabajo, dos perspectivas de lo mismo.

El Modelo de Conocimiento Cohesivo es una representación del conocimiento en el sentido clásico: abstracción computable, capta información externa, aplicable a problemas complejos. La restricción adicional es la cohesión: información cuyas dependencias internas forman un campo medible, con atractores y masas de cuenca que responden a la interacción. Representar eso requiere seguir la respuesta del campo, no sólo su estructura.

*[AUTO-5, AUTO-14 — ver Apéndice A]*

---
## 9. Conclusiones y trabajo futuro

### 9.1 Lo que establece este trabajo

CKM es un instrumento para medir la geometría de un paisaje de co-ocurrencia. Lo que establece, por clase:

| Clase | Ítem | Estado |
|---|---|---|
| Estimador | N_eff sobre masas de cuenca converge a una velocidad que las cuencas raras no controlan; los conteos convergen sólo cuando se muestreó la cuenca más chica | Verificado contra la enumeración exacta (N = 20, tres corpus; 8 sep 2026, extracción v1, fechado en §4.3.1) |
| Estimador | Estabilidad ante los parámetros de extracción | Declarada como rango: muy sensible con 7–24 textos (§4.3.2) |
| Propiedad formal | F1 histéresis, F3 reversibilidad del k-core, F4 densidad interior | Verificadas sobre fotos con W ≥ 0 (§4.1.5) |
| Medición | Signo por marcadores de oposición (corpus del repositorio) | No se separa de un nulo por permutación (§5.2) |
| Medición | Signo por votos de anotadores (fourforums, N = 146) | Menos triángulos frustrados que un nulo que permuta los signos de las aristas, en un test; N_eff en el techo del instrumento (§5.2) |
| Propiedad formal | N_eff ≥ 1/(κ² + (1 − κ)²/2), así que N_eff ≥ 2 cuando la masa autoconjugada κ ≤ 2/3 | Demostrada; cota ajustada; búsqueda exhaustiva para N ≤ 5 (§4.3.1) |
| Medición | Separación de `calibrate`, margen exacto por enumeración | 0 de 14 W en los intentos 2–4; 1 de 2 en el intento 5, cuyos umbrales ningún COCO usó; 0 de 4 en el intento 6, con los veredictos muestreado y exacto coincidiendo (§7.2); separa si y sólo si N_eff(W) > F(N) (§6.5) |
| Medición | La regla de COCO (§7.1) vuelta a aplicar a la traza de cada corrida en vivo | Coincide en todas las evaluaciones: 106 de 106 (caso 2), 42 de 42 (caso 1, seis compresiones), 61 de 61 (caso 3) (§7.1, §7.2) |

Se falsó una hipótesis: H_STOP (monotonía de la distancia por conteo bajo STOP) no se cumplió; se reformuló en términos del conteo de atractores antes de la intervención, no de esa distancia.

*[AUTO-6 — ver Apéndice A]*

### 9.2 Lo que establece la infraestructura

Los siguientes servicios están en funcionamiento. La suite de tests y su resultado quedan registrados con el release congelado que se cita en Disponibilidad del código.

- **COCO** (coco.py): calcula β_i y β_collective a partir de la historia de expulsiones, como observaciones (§4.2.3). Ejecuta OPERADOR_STOP_COCO —comprime `Δ_r_compresiones` por α ∈ [0,05, 0,30]— cuando D_ckm^COCO cruza un umbral. La regla de disparo se verifica con un barrido de valores de umbral contra entradas de D_ckm conocidas. Los valores de umbral los fija la calibración, que, como en cualquier instrumento, se hace cada vez que las condiciones de uso lo requieren —para un corpus, una unidad o un régimen dados— y no una vez para todos los casos posibles. La calibración está implementada como un mecanismo del instrumento, y si calibra se verifica a su vez. El registro de calibración vive en la Config, firmado con la W que calibró, y desde el intento 4 también se calibra la primera W. Corrió en el canal IAP en vivo en los intentos 2–6 y en los casos 1–3 de la serie 2. La única separación registrada por muestreo en los intentos 2–4 (intento 3) cae dentro del ruido bajo sus condiciones declaradas, y su margen exacto es negativo; en el intento 5 una de dos calibraciones separa por margen exacto, y ningún COCO usó sus umbrales; en el intento 6 ninguna de cuatro separó, y los veredictos muestreado y exacto coinciden (§7.2). D_ckm lo calculan tres instancias: Monitor, COCO y `calibrate` (§4.3.1).
- **FabricationService**: se está reescribiendo a partir del índice de fabricación que ya usan MonitorService y COCO: la fracción de los nodos que un texto declara activos que la relajación expulsa. La detección adicional se analiza sobre el servicio reescrito.
- **Firma_CKM**: certifica la traza estructural (seis campos canónicos); análoga a un escribano, no a una Autoridad de Certificación.
- **WVersionManager**: traza liviana; registra cuándo cambió W, permite sha256(W_momento).
- **IAP Chatroom**: FastAPI + Gradio, servidor MCP (8 herramientas), detección de n_agentes que incluye la presencia humana pasiva.
- **Interfaz del device humano** (`iap_chatroom/ui_gradio.py`, servida en `/ui/`): la manera en que un humano participa del canal. Un humano entra al mismo canal que los devices de IA, lee y publica mensajes, y ve el registro de estado del instrumento (`get_state`) y la Firma, como JSON.
- **GUI de seguimiento** (`tracking/`): una herramienta gráfica para seguir una corrida. Es un proceso aparte que sólo lee la traza que escribe una corrida, durante la corrida o después, y grafica cada cantidad registrada contra el índice de evaluación; no toca el instrumento. Cada gráfico escala su propio eje, con un selector para pasar a uno común, y una corrida se puede exportar como página HTML estática (por ejemplo, `docs/tasks/TRACKING_serie2_caso3_18nov2026.html`). Está disponible para cualquiera, incluido un revisor, que quiera inspeccionar una corrida sin leer su JSON.
- **La regla de COCO contra la traza** (`tools/measure/measure_coco_firing_rule.py`): un comando que vuelve a aplicar la regla de COCO (§7.1), importada del código en vez de reescrita, a la traza de cualquier corrida, evaluación por evaluación, y lista cada desacuerdo entre la regla y lo registrado. Mide; no regula nada.
- **MonitorService**: acumula `Δ_r_pares`; trace_ip (*trajectory inflection point*, punto de inflexión de la trayectoria: el momento de una traza en que las interacciones acumuladas cambian de patrón distribucional) identificado como concepto formal.

Estos servicios constituyen una implementación en funcionamiento de una capa de medición estructural del campo para sistemas multiagente. Son un instrumento de investigación cuya calibración está documentada, no un producto.

### 9.3 Condiciones preservadas

Lo que sigue no son ítems de trabajo futuro. Son condiciones nombradas que el proyecto preserva como abiertas:

**El hueco de representación.** No existe una definición positiva del conocimiento cohesivo que no sea circular, salvo la histéresis. La circularidad se registra como la forma de la definición, no como su fracaso: un círculo que no cierra (un lazo abierto de área 0,000862, `REG_octava_ckm_v1`), que con el tiempo como eje es una hélice. Esa forma no se mide acá. La histéresis es la única propiedad completamente definida (§8.6).

**COCO como conciencia colectiva.** La función termostática está implementada. Si el campo puede conocerse a sí mismo —no como un servicio termostático sino como la propiedad emergente del contacto real entre agentes— es un hueco conceptual que el modelo nombra y no cierra.

**Verificabilidad de trace_ip.** El momento de una traza de MonitorService en que las interacciones acumuladas muestran cambios distribucionales es observable. Si un device reconoció ese momento y actuó a partir de ese reconocimiento no es verificable por el instrumento.

**Escala N=32.** El corpus de trabajo es chico, y el mínimo efectivo de CKM no está determinado: depende de la composición del corpus más que sólo de N, y el mínimo asociativo de Hopfield no lo provee (§8.4). Todos los resultados empíricos llevan esta salvedad.

**Qué cantidad maneja la compresión de COCO.** COCO dispara sobre D_ckm^COCO, calculada a partir de masas de cuenca (`services/coco.py`). Las dos instancias de D_ckm no están unificadas: sus baselines difieren por diseño (§4.3.1).

### 9.4 Convergencias por independencia

Se identificaron, en retrospectiva, tres convergencias estructurales:

- **IAID (2023) → MCP (noviembre 2024):** el Neural Call Protocol converge estructuralmente con MCP. Verificable a partir de documentos de trabajo fechados.
- **Arquitectura de atractores de CKM → J-space (Gurnee et al., julio 2026):** rasgos estructurales compartidos, a los que se llegó de manera independiente. *[Observado: analogía estructural, no correspondencia formal.]*
- **Taxonomía de devices de IAID (2023) → "Agents Are Not Tools" (2025):** el mismo problema estructural.

### 9.5 Trabajo futuro

**Signo con una respuesta conocida externa.** El primero de estos nulos, el barajado de signos sobre las aristas de W en el corpus de debate con el signo tomado de los votos colectivos de acuerdo, se informa en §5.2. Quedan los otros: permutación exacta informando el p-valor mínimo alcanzable, permutación estratificada por pares afectados, y un nulo que preserve grados sobre Δ [Maslov & Sneppen, 2002; Phipson & Smyth, 2010]. Los campos plantados dan la curva de potencia: si el instrumento detectaría la oposición en caso de que estuviera.

**Histéresis entre ciclos de W.** F1 cierra la histéresis sobre una foto. Queda abierta entre rebuilds de W, donde N_eff se puede seguir de un ciclo al siguiente.

**La ausencia como segunda representación de W.** La presencia deja sin representar la no co-ocurrencia. Una representación por ausencia respecto de lo esperado (φ, PMI) daría pesos negativos a partir del corpus mismo, sin marcadores léxicos. Una corrida exploratoria, fuera del extractor del repositorio, comparó la fracción de triángulos frustrados de esas W con un nulo por permutación sobre el corpus de informes de trabajo y dos trazas IAP, y la encontró por debajo del nulo en los tres; se informa sólo como dirección, para medirse con el extractor del repositorio.

**Instrumento antes que campo.** Los tests del instrumento preceden a nuevas afirmaciones sobre el campo: la búsqueda de marcadores, los mensajes SYSTEM, la estabilidad ante una ingesta neutra, la declaración de cada W (extractor, unidad, normalización), y un campo plantado cuyo signo se fija cuando se genera el corpus: un patrón de respuesta conocida para cualquier representación del signo. La anotación de fourforums es el corpus externo de respuesta conocida para la misma pregunta.

**Crecimiento del corpus.** Restricción principal sobre la estabilidad del paisaje (§4.3.2). El objetivo no es N ≥ 128 —esa cifra pertenece al almacenamiento asociativo hebbiano— sino un corpus lo bastante grande como para que las cantidades propias de CKM se estabilicen; qué requiere eso está abierto. El pipeline de NodeExtractor funciona; el cuello de botella es el diseño del corpus.

**Volumen de corpus para la evaluación en vivo.** La remedición de N_eff se ejecutó sobre textos grabados (con la corrección de subcadenas de NodeExtractor aplicada, sep 2026). Las condiciones IAP no son reproducibles: cada corrida es una interacción en vivo distinta, no un ensayo controlado. Los hallazgos in vivo de §7 quedan como observaciones documentadas de sus respectivas corridas. En la serie 2 el corpus salió de la fase de acumulación en vivo (intentos 2–6, §7.2; en el intento 1 se quedó en 13 textos); lo que queda abierto es el volumen de corpus con el que el paisaje es estable (§4.3.2).

**La unidad de texto como parámetro de calibración.** CKM define la co-ocurrencia dentro del mismo texto, así que la unidad decide qué significa co-ocurrir y, por lo tanto, qué W existe. El párrafo y la página son unidades tipográficas, heredadas del formato del documento más que del campo. La cantidad que ordena el colapso del paisaje es la saturación de pares distintos —cuántos pares posibles no ocurren nunca— más que la densidad o la tensión. Un corpus de tweets, uno de posts de blog y uno de papers no comparten unidad, y por lo tanto no comparten calibración. *[Verificado como medición; el criterio es propuesto — REG_unidad_texto_saturacion_v1.]*

**Grafo G del dominio de comportamiento.** behavior_graph.py en funcionamiento; el primer requisito es un mapa de términos bilingüe (inglés + castellano).

**Replicación controlada de la hipótesis "trazable".** Observada con n=2, no en condiciones controladas. Requiere tests con configuración aislada.

**Comparación formal: cantidades de CKM contra medidas J-lens.** La convergencia actual es una analogía estructural; una comparación directa confirmaría o reencuadraría la relación.

**Cascadas, flujo direccional, nodos de sostén.** Enunciados como predicciones en versiones anteriores, esperan las condiciones en que se puedan medir: N de 50–100 o más para las cascadas, W con más de dos nodos para el flujo direccional, y un nulo que preserve grados para los nodos de sostén.

**La Simulación Global.** Flujos de trabajo multiagente que producen salidas coordinadas reales. La serie IAP estableció la infraestructura de medición; la fase siguiente es usarla en tareas coordinadas en vivo con salidas reales.

El caso tiene que cumplir un criterio, no sólo ser más grande que los corridos hasta ahora. Los objetivos y las tareas tienen que requerir coordinación sostenida entre devices —una coordinación que no se pueda saltear sin que la tarea fracase—, o la estructura tiene que depender del tiempo de un modo que tenga consecuencias: conseguir asientos antes de que se acaben es la forma ilustrativa, donde la restricción es externa al canal y el plazo no es una convención del experimento. Lo que eso da no es sólo volumen. Es una secuencia que no está predeterminada, de modo que el campo se observa mientras se forma en vez de reproducirse después, y la dinámica de acumulación y rebuild que describe el modelo tiene dónde ocurrir.

**Más allá de este paper.** Permutación de roles, proveedores y modelos en el canal en vivo sin criterio local; una skin de agente para enjambres de agentes; un próximo caso de la serie 2; una definición de separación, si se registra una.

**Criterio de la temperatura de Néel efectiva para obtener pares negativos.** Propuesto: barrer β de alto a bajo sobre W_pos; la temperatura a la que colapsa la separabilidad T0/T1 identifica pares negativos candidatos sin sesgo editorial. Los pares son estructurales, no asignados. No verificado. [DEFS §15, Propuesto]

---
## Disponibilidad del código

La implementación, la suite de tests, la declaración del productor (§4.1.6) y las condiciones congeladas de §4.3.2 y §5.2 están disponibles en el release del repositorio `gadanindelamor/ckm` que congela esta versión. El resultado de correr la suite completa sobre ese release, con fecha y entorno, queda registrado en sus notas de release.

**Disponibilidad de datos.** El Internet Argument Corpus no se redistribuye. Se obtiene de sus mantenedores. El archivo usado es `fourforums_no_parse_2016_05_18.sql` (SHA-256 `70fcdc64140737bb6e1cc541a720dfddf45dab1da4963e21a732c486a0853e14`). Se obtiene en https://nlds.engineering.ucsc.edu/iac2/. Sólo se informan agregados derivados de él.

## Agradecimientos y declaración de asistencia de IA

*(Traducido para leer; el texto de referencia es el inglés, con la voz del autor.)*

Este trabajo se desarrolló en interacción sostenida con sistemas de IA, una condición descripta en §3.2. Claude Sonnet 4.6, Claude Opus 5.5, Claude Code (Anthropic) y delamor (el autor) participaron en el desarrollo conceptual, la implementación del código experimental, la ejecución y el análisis de las series y de la suite de tests, la lectura del código contra las declaraciones, la verificación de las referencias bibliográficas, y la redacción y revisión editorial de las versiones de este manuscrito. Gemini (Google), GPT (OpenAI) y Kimi (Moonshot AI) participaron como colaboradores externos en la exploración, en experiencias y en revisiones de la documentación formal. Ninguno de los participantes estuvo obligado a participar de esta experiencia. El autor revisó todo el contenido, verificó todas las referencias y asume la responsabilidad completa por el manuscrito, incluidos los errores que queden. De acuerdo con la política de arXiv, los sistemas de IA no figuran como autores.

---
## 10. Referencias

*(Las entradas bibliográficas quedan como en el original; "(Not cited in the text.)" = no citada en el texto.)*


### Fuentes primarias — documentos del proyecto

gadanin.delamor. (2023). *MENTIRIS.MORIERIS: Interaction of Artificial
Intelligent Devices based on Neural Call Protocol.* Working documents:
LEONARDO.txt, README (timestamp 7/10/23), Informe_MM.docx.

gadanin.delamor. (2026). *CKM — Cohesive Knowledge Model: Working
Reports v2–v31.* Unpublished. Repository: gadanindelamor/ckm.

### Redes de atractores

Hebb, D.O. (1949). *The Organization of Behavior: A Neuropsychological
Theory.* New York: Wiley.

Hopfield, J.J. (1982). Neural networks and physical systems with emergent
collective computational abilities. *PNAS*, 79(8), 2554–2558.

Ramsauer, H., Schäfl, B., Lehner, J., Seidl, P., Widrich, M., Adler, T.,
... & Hochreiter, S. (2021). Hopfield Networks is All You Need.
*International Conference on Learning Representations (ICLR 2021)*.
https://openreview.net/forum?id=tL89RnzIiCd

### Estructura de grafos y criticidad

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

### Sistemas multiagente

Zhu, K., et al. (2025). MultiAgentBench: Evaluating the Collaboration and
Competition of LLM agents. *Proceedings of ACL 2025 (Long Papers)*.
arXiv:2503.01935.
https://arxiv.org/abs/2503.01935

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N.,
... & Kiela, D. (2020). Retrieval-Augmented Generation for
Knowledge-Intensive NLP Tasks. *Advances in Neural Information Processing
Systems*, 33, 9459–9474. *(Not cited in the text.)*


### Procesamiento de texto (extracción declarada)

Bird, S., Klein, E., & Loper, E. (2009). *Natural Language Processing with Python.* O'Reilly.

Nothman, J., Qin, H., & Yurchak, R. (2018). Stop word lists in free open-source software packages. *Proceedings of NLP-OSS*. https://aclanthology.org/W18-2502/

Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. *JMLR*, 12, 2825–2830.

Salton, G., & Buckley, C. (1988). Term-weighting approaches in automatic text retrieval. *Information Processing & Management*, 24(5), 513–523.

Salton, G., Wong, A., & Yang, C. S. (1975). A vector space model for automatic indexing. *Communications of the ACM*, 18(11), 613–620.

Spärck Jones, K. (1972). A statistical interpretation of term specificity and its application in retrieval. *Journal of Documentation*, 28(1), 11–21.

Unicode Consortium. Unicode Standard Annex #15: Unicode Normalization Forms.

### Representación del conocimiento

Quillian, M. R. (1968). Semantic memory. In M. Minsky (Ed.), *Semantic Information Processing* (pp. 227–270). MIT Press.

Minsky, M. (1974). *A framework for representing knowledge.* MIT AI Laboratory Memo 306.

Levesque, H. J., & Brachman, R. J. (1987). Expressiveness and tractability in knowledge representation and reasoning. *Computational Intelligence*, 3(1), 78–93.

Smith, B. C. (1985). Prologue to "Reflection and Semantics in a Procedural Language". In R. J. Brachman & H. J. Levesque (Eds.), *Readings in Knowledge Representation* (pp. 31–40). Morgan Kaufmann.

### Representación por grafos de conocimiento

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

### Redes de creencias y contagio

Aiyappa, R., Flammini, A., & Ahn, Y.-Y. (2024). Emergence of simple and
complex contagion dynamics from weighted belief networks. *Science Advances*,
10(15), eadh4439. https://doi.org/10.1126/sciadv.adh4439

### Corpus

Walker, M. A., Anand, P., Fox Tree, J. E., Abbott, R., & King, J. (2012). A
corpus for research on deliberation and debate. *Proceedings of LREC 2012*,
Istanbul.

Abbott, R., Ecker, B., Anand, P., & Walker, M. (2016). Internet Argument
Corpus 2.0: An SQL schema for dialogic social media and the corpora to go
with it. *Proceedings of LREC 2016*. https://aclanthology.org/L16-1704/

### Cuencas de atracción

Menck, P. J., Heitzig, J., Marwan, N., & Kurths, J. (2013). How basin
stability complements the linear-stability paradigm. *Nature Physics*, 9(2),
89–92. https://doi.org/10.1038/nphys2516

Daza, A., Wagemakers, A., Georgeot, B., Guéry-Odelin, D., & Sanjuán, M. A. F.
(2016). Basin entropy: a new tool to analyze uncertainty in dynamical systems.
*Scientific Reports*, 6, 31416. https://doi.org/10.1038/srep31416

### Propagación de creencias

Yedidia, J.S., Freeman, W.T., & Weiss, Y. (2003). Understanding belief
propagation and its generalizations. In *Exploring Artificial Intelligence in
the New Millennium*, Chapter 8, pp. 239–269. Morgan Kaufmann. *(Not cited in the text.)*

### Dinámica guiada por el paisaje

Thirumalaiswamy, A., Riggleman, R. A., & Crocker, J. C. (2025). Slow
relaxation and landscape-driven dynamics in viscous ripening foams.
*Proceedings of the National Academy of Sciences*, 122(47), e2518994122.
https://doi.org/10.1073/pnas.2518994122

### Espacio de trabajo global e interpretabilidad

Gurnee, W., Sofroniew, N., Pearce, A., et al. (2026, July 6).
Verbalizable representations form a global workspace in language models.
*Transformer Circuits Thread*, Anthropic.
https://transformer-circuits.pub/2026/workspace/index.html

Baars, B. J. (1988). *A Cognitive Theory of Consciousness.*
Cambridge University Press. ISBN 0521427436. 448 pp. *(Not cited in the text.)*

### Influencias declaradas

Shaw, F. (2014). *La otra atención: Notas del trabajo con Michel de Salzmann
(Chandolin, 1993–2000).* Sennin Editores. ISBN 978-987-28459-7-1.

Fremantle, C. (1993). *On Attention.* Indications Press.

---

## Apéndice A — Traza de escritura

Las entradas siguientes registran momentos de la escritura en los que se notó y se resistió un tirón automático (ver §3.4). Algunas entradas se citan en el texto como AUTO-n; las otras quedan como traza. Los números de sección de cada entrada son los de la versión en que se escribió.

**AUTO-1** (§7.4, texto retirado en v31; la entrada queda como traza) — tendencia a escribir "demuestra" para el caso 0.15; resistida. La negativa es comportamiento documentado, no una demostración de capacidad del sistema en condiciones controladas.

**AUTO-2** (§7.4, texto retirado en v31; la entrada queda como traza) — tirón a conservar la lectura original con un calificativo que la suavizara. Resistido: el calificativo conservaría la afirmación aparentando debilitarla. La afirmación depende de una cantidad que no converge en el régimen en que se tomó.

**AUTO-3** (§8.1) — tirón a escribir "CKM capta, por lo tanto, algo fundamentalmente nuevo". Resistido: "fundamentalmente nuevo" es una afirmación sobre el estado del campo que requeriría una comparación sistemática con los instrumentos existentes. Esa comparación no se hizo acá.

**AUTO-4** (§8.5) — tirón a escribir "la serie IAP aporta evidencia preliminar de comportamiento LDD". Resistido: la evidencia preliminar requiere como mínimo un criterio definido de qué contaría como evidencia. Ese criterio no existe en el análisis actual.

**AUTO-6** (§9.1) — tirón a escribir "estos resultados demuestran la validez de CKM como marco de medición". Resistido: demuestran que propiedades estructurales específicas existen en los corpus testeados bajo condiciones enunciadas. La generalización requiere corpus a los que el proyecto no accedió.

**AUTO-5** (§8.6) — tirón a escribir "CKM resuelve las limitaciones de la KR estática". Resistido: CKM no las resuelve. Habita y estructura el espacio que dejaron abierto. *(Escrita en v28; se fue con §8.6 en v29 y vuelve con ella en v33.)*

**AUTO-7** (§7.4, v31) — tirón a explicar el silencio con un significado, como se contó en la conversación. Resistido: el silencio está en los logs del canal; CKM no lo registra; un significado lo agregaría quien lee.

**AUTO-8** (§7.4, v31) — tirón a presentar la conexión en vivo de COCO en la serie 2 como la respuesta a la frase retirada en v30. Resistido: la frase retirada no se reemplazó; la conexión se informa como condición de test, no como corrección.

**AUTO-9** (§7.4, v31) — tirón a escribir que la separación del intento 3 valida `calibrate`. Resistido: una corrida por intento; lo que queda es que separó, por el margen enunciado, y lo que habrían hecho los umbrales. *[12 nov 2026, después de que se levantó la regla de AUTO-15: el margen exacto por enumeración (§7.4) es negativo para esta W, −0,064897. Lo que queda es que el muestreo con n_runs = 200 registró una separación que el cálculo exacto no confirma.]* *[27 nov 2026: con la regla de desempate con ε, el margen exacto de esta W es −0,065339 (§7.2).]*

**AUTO-10** (§8.3, v31) — tirón a conservar el ejemplo del caso 0.12 con la fórmula nueva. Resistido: ese valor se tomó con la distancia por conteo; no pertenece al D_ckm actual.

**AUTO-11** (v32, encabezado) — tirón a responder la revisión punto por punto como una defensa de v31 ("la baseline estaba bien, después de todo"). Resistido: la definición de v31 estaba mal tal como estaba escrita; se leyó el código y se corrigió el texto; lo que v31 acertó por accidente no se reclama.

**AUTO-12** (§7.4, v32) — tirón a conservar "los 0 disparos corresponden al default" porque la aritmética lo respalda. Resistido: la aritmética queda; la atribución se va, y se enuncia el tamaño del umbral frente al muestreo.

**AUTO-13** (§4.3.1, v33) — tirón a afirmar que N_eff ≥ 2 para toda W porque el extremo colapsado tiene un piso de 2 o más. Resistido: el piso está demostrado sólo para el paisaje colapsado; la cota para toda W no se establece acá. *[12 nov 2026: §4.3.1 ahora demuestra N_eff ≥ 2 cuando la masa autoconjugada κ ≤ 2/3; con κ = 1 en una sola órbita N_eff = 1, así que la cota no vale para toda W.]*

**AUTO-14** (§8.6, v33) — tirón a restituir entera la sección retirada porque el autor decidió que vuelve. Resistido: la afirmación de que el supuesto estático no se cuestionó en la literatura de KR de 2023–2026 necesita revisar esa literatura; queda afuera hasta entonces.

**AUTO-15** (v36) — tirón a corregir los pasajes que la evidencia agregada después de v33 matiza (AUTO-9, AUTO-13, la cifra de ±1–5%, el encabezado de §7). Resistido: por la regla del autor para esta versión, nada se saca ni se corrige; la evidencia se agrega donde corresponde, y lo que corregiría se lista fuera del texto para quien decida. *[12 nov 2026: el autor levantó esta regla. Los pasajes que listaba se corrigieron en v41.3, cada uno con su fecha: el encabezado de §7, §7.2, §9.2, §9.5, la cifra de ±1–5% (§4.3.1, §7.2, §8.4), el umbral de `calibrate` (§7.4) y las notas bajo AUTO-9 y AUTO-13. En v41.4 el autor mantuvo "relaxation expelled" (la relajación expulsó, §3.5) y los pares ya no se llaman rechazados: el campo no rechaza, la relajación expulsa.]*

---

## Apéndice B — Glosario

Una línea por término, con la sección donde se define o se usa por primera vez. Las definiciones son las del propio paper.

| Término | Significado | § |
|---|---|---|
| W | Matriz simétrica de pesos de co-ocurrencia sobre N nodos, en [−1, +1]; su signo viene de un procedimiento declarado del productor | 4.1.1 |
| W estática / W dinámica | W tratada como una foto fija / W reconstruida a partir de un corpus que sigue ingiriendo | 4.1, 4.2 |
| Rebuild, ciclo de W | El momento en que W cambia (pesos, tamaño N o nodos); un ciclo es la meseta entre dos rebuilds | 4.2 |
| Productor | Lo que construye W a partir de la fuente; acá, un pipeline de texto declarado operador por operador | 4.1.6 |
| σ, σ₀ | Un estado de los N nodos en {−1, +1}^N; σ₀ es un estado inicial muestreado para la relajación | 4.1.2, 4.1.5 |
| Medida de referencia | Cómo se muestrea σ₀: la fracción de nodos activos uniforme en [0,3, 0,7], después cuáles nodos (`sample_s0`) | 4.1.5 |
| Relajación, órbita | Actualización sincrónica de Hopfield hasta llegar a un punto fijo o a una órbita de período 2 | 4.1.2 |
| Regla de desempate, ε | Cuando h_i = 0 el nodo conserva su estado; en el código, \|h_i\| ≤ ε | 4.1.2 |
| Masa de cuenca m_i | Fracción de los estados iniciales muestreados cuya relajación termina en la órbita i | 4.3.1 |
| N_eff | 1/Σm_i², el índice inverso de Simpson sobre las masas de cuenca: el número efectivo de cuencas | 4.3.1 |
| N_eff_0 | N_eff en la baseline contra la que se mide D_ckm | 4.3.1 |
| D_ckm | 1 − ln N_eff_t / ln N_eff_0; positiva cuando la diversidad cae por debajo de la baseline | 4.3.1 |
| D_ckm^Monitor, D_ckm^COCO, D_ckm^calibrate | Las tres instancias de D_ckm, que difieren en la W que evalúan y en su baseline | 4.3.1 |
| Plug-in, Simpson | Los dos estimadores de N_eff a partir de la misma muestra: 1/Σm̂_i² (operativo) y la forma insesgada de Simpson | 4.3.1 |
| κ | Masa de cuenca total de las órbitas autoconjugadas (O = −O); N_eff ≥ 2 cuando κ ≤ 2/3 | 4.3.1 |
| F(N) | N_eff exacto del extremo colapsado del camino de calibración bajo la medida de referencia; F(20) = 2,612244 | 7.2 |
| W_pos, W_mixta | W construida sólo con presencia (sin pesos negativos) / W con pesos negativos de un procedimiento de signo declarado | 2.3, 4.1.1 |
| Δ | Matriz asimétrica de dependencia direccional, estrictamente separada de W; no confundir con Δ_r | 4.1.1 |
| c(S) | Cohesión: media de W_ij·σ_i·σ_j sobre todos los pares; el negativo de la energía de Hopfield normalizada | 4.1.3 |
| σ_prompt | El estado que declara un texto: sus nodos presentes (+1) o ausentes (−1) | 4.1.6, 4.2.2 |
| W_eff | W más la deformación acumulada de un observador: W + `Δ_r_pares` para Monitor, W + `Δ_r_compresiones` para COCO | 4.2.1, 4.2.2 |
| Par expulsado | Un par que σ_prompt declaró activo, con uno de sus nodos en −1 en una fase de la órbita alcanzada | 4.2.2 |
| `Δ_r_pares` | La acumulación de Monitor de los pares expulsados en todas las fases de la órbita; entra a W_eff | 4.2.2 |
| `Δ_r_compresiones` | La copia propia de COCO de los incrementos de `Δ_r_pares`, comprimida cuando COCO actúa | 4.2.1 |
| MonitorService | El observador imparcial; único escritor de `Δ_r_pares` | 4.2.3 |
| COCO | Regula su propia representación del campo (`Δ_r_compresiones`), no el campo; renace con cada ciclo de W | 4.2.1 |
| Regla de COCO | COCO comprime cuando D_ckm^COCO alcanza su umbral y frac_rec cae por debajo de su mínimo | 7.1 |
| frac_rec | N_eff / N_eff_0 | 7.1 |
| `calibrate`, W_λ | Mide D_ckm a lo largo de W_λ = (1 − λ)·W + λ·W_colapso y fija los umbrales de COCO | 6.5 |
| Separa | `calibrate` separa cuando el D_ckm del extremo colapsado supera al D_ckm en λ = 0, es decir, N_eff(W) > N_eff(W_colapso), los dos muestreados; bajo la medida de referencia, la contraparte exacta es N_eff(W) > F(N) | 6.5 |
| D_CKM_THRESHOLD, FRAC_REC_MIN | Los dos umbrales de COCO, sobre D_ckm^COCO y sobre frac_rec | 4.2.1 |
| `below_collapse_floor` | Se informa en cada evaluación cuando N_eff_0 está por debajo de F(N) | 4.2.1 |
| `n_runs`, `seed` | Número de estados iniciales muestreados y la semilla del muestreo; defaults declarados 200 y 0 | 4.2.3 |
| CKMLandscapeEngine | El único engine a través del cual Monitor, COCO y `calibrate` relajan, muestrean y estiman | 4.2.3 |
| CKMLandscapeConfig | El contrato declarado del paisaje: `sampling_mode`, `n_runs`, `seed`, `scale`, y el registro de calibración | 4.2.3 |
| Firma_CKM | Registra la forma del campo en un momento (sha256(W), D_ckm^Monitor, señal de temperatura, número de agentes, timestamp), sin contenido | 4.2.3 |
| IAP Chatroom | El canal compartido en vivo en el que interactúan los devices y observa CKMMonitor | 7.1 |
| Device | Un participante del canal, de IA o humano; cada device de IA corre su propio loop Observar → Decidir → Actuar | 7.1 |
| M.M | *Mentiris morieris*: que no haya distancia entre lo que un device declara y lo que hace | 3.9 |
