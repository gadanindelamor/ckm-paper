# REG_borrador_operaciones_perspectivas_v1

*Borrador, pendiente de aprobación de delamor (criterio del 29 nov: una formalización que espera aprobación entra cuando delamor la confirma). No reemplaza ni corrige a `registers/REG_sesion_perspectivas_rp2_ff_v7.md` (mayo 2026) ni a `registers/REG_perspectivas_v1.md` (23 oct): les agrega lo que surgió el 29 nov (NEWTON).*

*29 nov 2026, 19:56 UTC / 16:56 GMT−3. gadanin.delamor + Claude Opus 5.5 (Cowork). Voces: **[d]** delamor, como lo escribió; **[m]** Opus; **[código]** lo que Opus leyó en el repo ese día. Es una charla, no una medición.*

---

## 0. De dónde sale

Del trabajo de preparar el repo público, una pregunta de delamor sobre CKM aplicado a comunicación entre agentes que no sea lenguaje natural humano (LNH) llevó a mirar qué hay debajo de la co-ocurrencia; de ahí, al ruido, al eje, a los lápices y a la recursión.

[d] *"cognition might occur at the precise instant where I realize I NO LO SÉ"* — el mismo gesto que `REG_condiciones_meta_access_v1` (mayo): *"mientras conozco, me doy cuenta que no sé"*.

## 1. El cuadro de mayo, como estaba

| operación | estado en mayo |
|---|---|
| Unión G[A∪B] (≠ G[A] + G[B]) | verificada (Escenario 3, v11) |
| Intersección A∩B (nodos bisagra) | implementada |
| Contacto R13 | definido |
| Divergencia R10/R11 (derivada del campo, signo y magnitud local) | definida |
| Dos umbrales R13 | definidos |
| Composición secuencial · métrica entre VPs · inversa del contacto | no definidas |

Agregados posteriores ya escritos (no se repiten acá): el corte E(A,B) (`REG_perspectivas_v1`, 23 oct); `G[A∩B] = G[A] ∩ G[B]`, la recursión de órdenes y la bisagra con índices (`docs/opus/COMPOSICION_de_perspectivas_10nov2026.md`, 14 nov).

## 2. Operaciones propuestas el 29 nov — candidatas, ninguna definida

| candidata | qué haría | forma matemática que se le parece | estado |
|---|---|---|---|
| **Ver el eje** (nombres de [d]: *"no poner", "liberar", "atención", "ver el eje"*; sin elegir) | lo que era medio por donde se mira pasa a ser lo mirado: [d] *"se ve como lápiz"* | **uso → mención** (lógica: usar una palabra vs. mencionarla); **dualidad proyectiva** (punto ↔ recta) | propuesta; [d] pregunta si es una operación |
| **Cambiar o compartir lápices** | [d] *"cambiar lápices… compartir lápices, ACORDAR"*: la perspectiva no se tiene, se da por los lápices activos que cruzan un punto | **haz de rectas** (*pencil of lines*): el punto como intersección de su haz | propuesta; el haz ya estaba **observado** en fourforums v7 (mayo) |
| **Soltar supuestos** | pasar a una geometría que conserva menos | **programa de Erlangen**: euclídea (congruencia) → afín (paralelismo) → proyectiva (incidencia y razón doble) | propuesta; [d] *"lo proyectivo se siente congruente y afín"* |
| **Un piso sin piso** (para la recursión de órdenes) | [d] *"la recursividad necesita piso… el fenómeno, su percepción, es sin pisos"*; *"un piso es dinámico… un paisaje"* | **punto fijo**: el todo igual a la unión de copias de sí mismo (fractal); **conjuntos no bien fundados / coinducción** | propuesta; responde al abierto del 14 nov ("si la recursión tiene un piso") sin cerrarlo |

**Lectura de Opus [m], no verificada:** en CKM el piso de la representación son las decisiones del extractor (qué es una unidad, qué es un término); el instrumento recursa desde ahí, el fenómeno no empieza ahí. Y para la relajación, W es un piso que se mueve (rebuild, Δ_r).

## 3. Lo visto en el código ese día [código]

- **El signo de W no sale de la co-ocurrencia:** sale del operador 7 de `services/corpus_service.py`, una lista de 44 marcadores de oposición (ES + EN): si un texto contiene uno como palabra completa, todos sus pares cuentan negativos. Está declarado, con hash.
- **"Elicitación sin sesgo"** entra al código el 28 may 2026 (`6d563fd`) como comentario de esa lista; en el repo no hay definición, sólo referencias (78 archivos). El "protocolo de elicitación" C1–C5 (+ C7, C8) está en `REG_sesion_perspectivas_rp2_ff_v7` §3–4. `readme/CONVENTIONS.md` nombra un `PROTOCOLO_ELICITACION_v2.md` del proyecto Claude, que no está en el repo.
- **Qué es un término, para el código:** `token_pattern = r"[^\W\d][^\W\d]{2,}"` (sólo letras, 3 o más) en `services/node_extractor.py`; la unidad de co-ocurrencia es el texto entero; el orden se descarta.
- **LNH:** "lenguaje natural humano" está en 18 archivos y "LNH" en 14; no está en el README ni en el paper v46. [d] *"el esfuerzo para que esa sigla continúe… entre versiones de documentos"*.

## 4. Dos sentidos de "divergencia"

- **R11** (Informe v1, abril): *"La divergencia entre perspectivas es información, no ruido."* Campo, con signo y magnitud.
- **El mecanismo** (`tools/mecanismo/`): lo que un documento declara contra lo que el código hace.

Misma palabra, dos objetos. No se decide nada; se anota.

## 5. Sesgos nombrados ese día

[d] de destino, de asunción, de generalización, de completitud, de omisión; e **inanición** (*starvation*): algo está adentro pero nunca recibe el turno, y se apaga. [d] *"omisión es un oxímoron"*; *"declarar es omitir, cerrar… sobre qué eje: ¿presencia?"*.

[m]: los cuatro errores de Opus del 29 nov (la hora 16:40, "otra versión" de `LETTER.md`, la palabra "Traducción", *knowledge modeling*) son de completitud: un hueco rellenado con algo verosímil. [d] lo mismo con *"11 mil km/h"*: *"ya era un dato inventado"*.

## 6. Referencias citadas en la charla

Para ubicar las formas, no como corroboración:

- F. Klein (1872), *Vergleichende Betrachtungen über neuere geometrische Forschungen* (programa de Erlangen).
- G. Desargues (1639), *Brouillon project…*: la geometría proyectiva nacida de la perspectiva.
- B. Spinoza (1674), carta 50 a J. Jelles: *determinatio est negatio*.
- J. E. Hutchinson (1981), "Fractals and self-similarity", *Indiana Univ. Math. J.* 30.
- P. Aczel (1988), *Non-Well-Founded Sets*.
- W. V. O. Quine (1940), *Mathematical Logic*: la distinción uso/mención (con antecedentes en Frege).
- A. Tversky y D. Kahneman (1974), "Judgment under Uncertainty: Heuristics and Biases", *Science* 185.
- Comunicación emergente entre agentes: A. Lazaridou et al. (2017), ICLR; J. Foerster et al. (2016), NeurIPS.

## 7. Abierto

- Si "ver el eje" es una operación, y cómo se llama.
- Qué operación de extracción haría falta para comunicación entre agentes que no sea LNH (unidades que no son palabras; el signo sin los 44 marcadores).
- Los dos abiertos del 14 nov siguen: el piso de la recursión y los dos círculos de cada perspectiva en el dibujo.

---

*Se registran las condiciones, no el contenido.*
