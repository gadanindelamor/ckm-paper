# N_eff, calibrate y los signos de W: dos estimadores, dos criterios, y la pregunta de fondo — 3 nov 2026 (Opus 5.5, con delamor)

*Dos partes. **Parte I:** cómo se estima N_eff (plug-in y Simpson). **Parte II:** cómo decide `calibrate` si separa (el colapso y el máximo), y la pregunta que de verdad importa. **Parte III:** de dónde salen los signos de W, y qué es matemática y qué es extracción. **Parte IV:** otras maneras de pesar las órbitas, y lo que apareció al mirar las tres partes juntas. El nombre del archivo es el de la Parte I, que se escribió primero.*

*Conversación del 3 nov 2026. Nada de esto está implementado: es lo que se entendió, y una propuesta.*

<br>

---
---

# PARTE I — N_eff: dos estimadores del inverso de Simpson

**Qué se leyó y qué no.** Se leyó `services/landscape_engine.py` entero en la copia del proyecto claude.ai (31 oct 2026), no en el repo. Si el repo cambió después, este documento no lo sabe. De la Config y del panel se leyeron los tests (`tests/test_un_solo_muestreo_para_los_tres.py` y `tests/test_neff_y_frontera.py`, 2 nov), no el código de `ckm_landscape_config.py`. El driver `experiments/simpson_en_las_curvas.py` no se leyó.

---

## 1. "Simpson" nombra dos cosas

- **El índice de Simpson** es la cantidad que se quiere medir: Σpᵢ², con pᵢ la probabilidad verdadera de que una corrida caiga en la órbita i. Su inversa, 1/Σpᵢ², es lo que el repo y el paper llaman **N_eff**.
- **El estimador de Simpson** (Simpson, 1949) es una de las maneras de estimar esa cantidad a partir de las corridas.

El repo calcula el índice de Simpson con otro estimador, el plug-in. El índice es el mismo y la forma de estimarlo cambia.

## 2. Las dos fórmulas

**N_eff = 1 / S**

S es lo que da la suma. Hay dos maneras de calcularla.

Los símbolos:
- n: el número de corridas (n_runs);
- cᵢ: cuántas de esas corridas cayeron en la órbita i.

---

**S plug-in** (el repo)

  S = Σᵢ (cᵢ / n)²  →  N_eff = 1 / Σᵢ (cᵢ / n)²

En la fórmula, donde va la probabilidad verdadera, que no se conoce, se "enchufa" la frecuencia observada, cᵢ/n. Es lo más directo, pero tiene sesgo: al elevar al cuadrado, cada corrida queda emparejada consigo misma, y eso suma de más. Su esperanza es

  E[S] = Σpᵢ² + (1 − Σpᵢ²) / n.

Entonces S sale grande de más, y N_eff sale chico de más. Si cada órbita aparece una sola vez, S = 1/n y N_eff = n: da exactamente el número de corridas.

---

**S Simpson**

  S = Σᵢ cᵢ(cᵢ − 1) / (n(n − 1))  →  N_eff = n(n − 1) / Σᵢ cᵢ(cᵢ − 1)

Cuenta sólo los pares de corridas *distintas* que cayeron en la misma órbita. Así ninguna corrida se empareja consigo misma, y en promedio S da exactamente Σpᵢ²: es insesgado (Simpson, 1949). Es la versión con respaldo matemático. Su inversa, N_eff, reduce el sesgo pero no lo anula, porque 1/x no es lineal. Si cada órbita aparece una sola vez, S = 0, y N_eff no se puede calcular: no hay medición, y la fórmula lo dice en lugar de inventar un número.

---

## 3. Dónde está hoy cada una

- **El plug-in está en `landscape_engine.py`**, repartido en dos funciones: `basin_masses` cuenta las corridas por órbita y devuelve las fracciones (*"masas / masas.sum()"*), y `n_eff` hace *"1.0 / np.square(masas).sum()"*.
- **El estimador de Simpson no está en `landscape_engine.py`.** Según el paper (v36 §4.3.1), se usa en `experiments/simpson_en_las_curvas.py` para medir el sesgo del plug-in: 0,010–0,018 a n = 200, y 0,002–0,004 a n = 1000.
- **Un detalle de diseño:** `n_eff` recibe sólo las fracciones. El estimador de Simpson necesita los conteos cᵢ y n, y con fracciones solas no se puede calcular.

## 4. Lo que se propone

1. **Las dos, en `landscape_engine.py`.** Por el espíritu del engine corresponde: es donde se escriben una sola vez las rutinas del paisaje que comparten Monitor, COCO y `calibrate` (`relax_orbit`, `basin_masses`, `count_attractors`, `n_eff`, `d_ckm`). Agregar no es reemplazar: `n_eff`, el plug-in, queda como está. Para que exista la de Simpson, `basin_masses` tiene que poder dar también los conteos, o n. Se implementa cuando estén resueltos los bordes (§5).
2. **Usar una u otra se decide y se declara.** El lugar es `CKMlandscapeConfig`, donde hoy se declaran `sampling_mode`, `n_runs` y `seed`, una sola vez para los tres casos. Si un caso usa otro valor, lo declara con `declared_by`, y queda en la traza (v39 §6.7). El estimador sería un campo más, por ejemplo `estimador_n_eff: "plugin" | "simpson"`, con las mismas reglas.
3. **Cada número dice con qué estimador salió.** El patrón ya existe para D_ckm: cada panel lleva `D_ckm_forma: "masa_log"` en `condicion_W`. Con N_eff sería lo mismo. Así un número plug-in de antes y un número Simpson de después no se confunden, porque cada uno trae su fecha y su forma.
4. **En `calibrate`, el mismo estimador en las dos puntas.** La condición "separa si y sólo si N_eff(W) > N_eff(W_colapso)" (v39 §6.5) vale con cualquiera de los dos estimadores, siempre que se use el mismo en λ = 0 y en λ = 1. Si cada punta se calcula con uno distinto, el margen deja de significar algo.
5. **Combinarlas es otro paso.** Puede venir después. La forma más simple es que el panel muestre las dos, una al lado de la otra, sin decidir todavía cuál manda.

## 5. Los bordes: el mismo patrón les da forma

1. **El borde de Simpson pasa a ser una ausencia declarada.** Cuando no se puede calcular (todos los cᵢ = 1, o n = 1), el número es `None`, con su estimador y su causa, por ejemplo "simpson: ninguna órbita alcanzada dos veces". Es la regla que ya siguen `d_ckm`, que devuelve `None` con N_eff₀ ≤ 1, y `calibrate`, que distingue "no se pudo medir" de "medí y dio cero".
2. **El borde del plug-in queda a la vista, en vez de escondido.** En ese mismo caso, el plug-in da N_eff = n, que parece una medición y es el techo. El panel ya trae la señal `saturacion.N_eff_sobre_n_runs` (`test_neff_y_frontera.py::test_panel_lleva_senal_de_saturacion`). Con el estimador declarado al lado, ese n se lee como lo que es.
3. **Hacia abajo ya está previsto.** Si N_eff llega como `None`, `d_ckm` devuelve `None`, y `calibrate` ya tiene el estado `no_calibrado` con la causa `d_ckm_no_medible`.

**Lo que queda por resolver de los bordes es poco:** escribir esas causas, y verificar que cada `None` se propague con su estimador por Monitor, COCO, `calibrate` y el panel.

## 6. Quién decide qué

- **Que las dos fórmulas existan en el engine, con la ausencia declarada en los bordes:** es una propuesta. No cambia ningún número del instrumento; lo implementaría Code en el Codespace, con un test que calcule a mano las dos sobre conteos fijos.
- **Cuál usan Monitor, COCO y `calibrate`:** decide delamor. Cambia N_eff, D_ckm, los umbrales y los márgenes, y los números anteriores quedan fechados como plug-in.
- **Si se combinan, y cómo:** más adelante, y lo decide delamor.

## 7. Relación con el review de Kimi del v39

- **M2:** el sesgo del plug-in está medido y no se aplica. La §4 de este documento es una manera de aplicarlo sin reemplazar nada.
- **M3:** con N = 146, N_eff = n_runs (el techo). Con el estimador de Simpson, ese caso deja de dar un número y da "no se puede medir", con su causa.
- **M1** (la validación bajo la medida uniforme y el instrumento bajo `sample_s0`) es otro tema y no se trata acá.

## Referencia
Simpson, E. H. (1949). Measurement of diversity. *Nature*, 163, 688.

<br>

---
---

# PARTE II — `calibrate`: dos criterios para "separa", y la pregunta de fondo

**Qué se leyó.** `services/calibrate.py` entero, en el repo, el 2 nov 2026. Los números vienen de lo que ya está medido: la v36 §4.3.1 (la cota y las 14 W), la v36 §6.4 / v39 §7.4 (los márgenes exactos) y la tabla de la §9 de `REVISION_DEFS_v20_OP_N_neel_salamanca_criterios_30oct2026.md`. No se calculó nada nuevo, salvo la cota de la §5, que es aritmética.

---

## 1. La pregunta de fondo

La pregunta no es si `calibrate` separa o no separa. Es esta (delamor, 3 nov: *"¿no es ESA la pregunta que nos inquieta?"*):

> **Si las W reales suelen caer por debajo de F(N), ¿sirve el colapso como punto de comparación para darle umbrales a COCO?**

---

## 2. Los dos criterios

**Criterio del colapso** (el de hoy)

  separa ⇔ d(λ = 1) − d(λ = 0) > 0    umbral = la mitad de ese salto

Equivale a N_eff(W) > F(N). La pregunta que hace es: **¿esta W es más diversa que el colapso?** Es una propiedad de W sola y tiene forma cerrada. **Para decidir, no depende de la grilla de λ:** usa sólo las dos puntas. Los puntos del medio se registran, nada más.

---

**Criterio del máximo** ("el promedio del máximo")

  separa ⇔ d_max > 0    umbral = d_max / 2

Mira todo el camino de W hacia el colapso y toma el punto donde más cae la diversidad; el umbral queda a la mitad entre 0 y ese máximo. La pregunta que hace es: **¿empujar a W hacia el colapso le hace perder diversidad en algún punto del camino?** Depende del interior del camino, no tiene forma cerrada y depende de la grilla de λ.

Tiene un sesgo declarado: d_max es el máximo de cuatro estimaciones con ruido, y un máximo así tiende a salir alto por azar. Con n_runs = 200, puede dar "separa" sólo por ruido.

---

**No compiten.** Hacen preguntas distintas, y pueden convivir, cada una con su nombre, como los dos D_ckm. Habría tensión sólo si se quisiera que una sola palabra, "separa", dijera las dos cosas. En los datos (tabla de la §9 de la REVISION), coinciden en el intento 2, en el 4, en el origen del 5 y en `6c16bb08`, y difieren en dos W del intento 3: con el máximo separarían, y con el colapso no.

---

## 3. La grilla de λ

Con el criterio del colapso, la grilla no decide nada. En `calibrate.py`, el margen usa `curva[0]` y `curva[-1]`, y `frac_rec_min` también sale sólo de las dos puntas. Los puntos 0,25, 0,5 y 0,75 van a `condiciones.curva`, y de ahí salen `d_max`, `lambda_de_d_max` y `curva_monotona`: se registran, pero no deciden.

Se calculan por tres razones:
- **el patrón**, *"extremos + lambda"*, que es de delamor (10 oct) y que Code no cambió por su cuenta;
- **para ver la forma de la curva:** *"Sin la curva, el margen es un número sin de dónde salió"*;
- **un uso que todavía no existe:** `escala_desde_traza` (CP4), que el código *"no usa para nada más"*.

Cuestan tres de las cuatro llamadas a `count_attractors` que hace cada calibración (la de λ = 0 se reusa). El único criterio que usaría esa grilla es el del máximo.

---

## 4. Lo que calibrate hace, y por qué no es un problema del instrumento

`calibrate` hace lo que dice la matemática: separa si y sólo si N_eff(W) > F(N). La suite fija los dos lados (v39 §6.5): separa en una W con tensión y no separa en una W que ya es el colapso.

**Un matiz que vale para los dos criterios:** el instrumento no calcula N_eff exacto, lo estima con n_runs corridas. La decisión real es "N_eff estimado de W > N_eff estimado del colapso", y F(N) es su contraparte exacta. Pueden no coincidir: en `bdb98f5b` el estimado dio "separa" (+0,011) y el exacto, "no separa" (−0,065). El ruido afecta a los dos criterios, y al del máximo más.

Entonces que casi ninguna calibración haya separado en los vivos no dice que calibrate falle. Dice que esas W tenían N_eff por debajo de F(N). Es un dato sobre esas W y sobre el texto que las produjo (el M4 de Kimi llega a lo mismo).

---

## 5. El colapso de calibrate no es el piso de la diversidad

- **El extremo de calibrate** (todos los pesos iguales y positivos) da F(20) = 2,612 bajo la medida de referencia.
- **El piso real** lo da la cota de §4.3.1: N_eff ≥ 1/(κ² + (1 − κ)²/2), con κ la masa de las órbitas autoconjugadas. Cuando κ es chica, ese piso es casi **2**: una órbita y su espejo, σ y −σ, con la misma masa. El extremo queda **por encima** del piso, porque con N par los estados balanceados agregan órbitas chicas.
- **Las 14 W de la serie 2 estaban cerca del piso, no del colapso.** Su N_eff exacto va de 2,025 a valores por debajo de F(20) (`bdb98f5b`: 2,4638), y su κ, de 0,004 a 0,008. Con esos κ, la cota da entre **2,016 y 2,032**, así que la W de N_eff 2,025 está prácticamente sobre la cota. No se verificó qué κ corresponde a cada W. Casi toda la masa está en una sola órbita y su espejo: son paisajes **más colapsados** que el "colapso" de referencia. Por eso no separaban: se les preguntaba si eran más diversas que algo que ya era más diverso que ellas.
- **El docstring de `extremo_colapso` lo esconde.** Dice *"N_eff → 1"*, y quien lo lee cree que el extremo es el mínimo. Bajo la medida de referencia no lo es.

---

## 6. Lo que queda abierto

> **¿Contra qué tiene que medirse W para que COCO reciba un umbral con sentido, si el extremo elegido no es el extremo de la diversidad?**

No tiene respuesta en este documento. Es de diseño, y la decide delamor: el patrón es suyo (*"el colapso es λ = 1 por construcción"*).

**Lo que falta medir** (anotado el 30 oct, sigue sin correr): el d exacto de cada punto de la grilla, por enumeración, para las 16 W, para ver qué diría el criterio del máximo sin ruido. Es un texto para Code.

<br>

---
---

# PARTE III — Los signos de W: qué es extracción y qué es matemática

**Qué se leyó.** `services/corpus_service.py`, l.495–551 (la construcción de W), y `tests/test_declaracion_ejecutable.py::test_op6_cada_par_cuenta_1_por_unidad`, en el repo, el 3 nov 2026.

---

## 1. "El signo de W" son los signos de W

W es una matriz, y cada entrada tiene su signo. "El signo de W" mezcla tres niveles:

1. **El signo de cada texto, s(u):** uno por texto.
2. **El signo de cada entrada, Wᵢⱼ:** uno por par de nodos.
3. **"El signo de W":** el conjunto de todos los anteriores, el patrón de +, − y 0 de la matriz. En rigor son **los signos de W**. Cuando el paper dice *"the Source of the Sign"* (§5.1), habla de dónde salen los negativos.

La W mixta es la W que tiene entradas de los dos signos.

---

## 2. La función SIGNOS_de_W()

**Componente 1 — el signo de cada texto**

  s(u) = −1 si u tiene un marcador de oposición (palabra completa, NFC, minúsculas); +1 si no

Con `force_w_pos`, s(u) = +1 siempre. **Cada texto pesa 1**, sea largo o corto.

---

**Componente 2 — la suma por par**

  pos_ij = cantidad de textos con s(u) = +1 donde aparecen i y j juntos
  neg_ij = cantidad de textos con s(u) = −1 donde aparecen i y j juntos
  raw_ij = pos_ij − neg_ij

**Cada par cuenta 1 por texto**, aunque las dos palabras se repitan muchas veces en él: el test fija que "violencia armas" repetido 20 veces da 1, no 20. El TF-IDF no entra en W, sólo elige los nodos.

---

**Componente 3 — la normalización**

  W_ij = raw_ij / max |raw|,  W_ii = 0

Es una sola normalización, global, con rango [−1, +1].

---

## 3. Cómo encajan los tres componentes

- **El signo de Wᵢⱼ queda decidido en el componente 2:** es el signo de pos_ij − neg_ij. Depende de si los dos nodos aparecieron juntos en más textos sin marcador o con marcador.
- **La normalización no cambia ningún signo:** divide todo por el mismo número positivo. Cambia sólo los tamaños relativos.
- **Los triángulos frustrados no dependen de la normalización:** dependen sólo de los signos del componente 2, y esos, sólo de los marcadores del componente 1.
- **El signo es del texto entero:** un solo "pero" en un texto largo vuelve negativos todos los pares de ese texto.

---

## 4. Qué es extracción y qué es matemática

**El signo de cada texto no es una función matemática del campo: es extracción.** Lo decide el operador 7, con una lista de marcadores escrita a mano. Es un procedimiento declarado del productor (§4.1.6 del paper; `DECLARACION_extraccion_W_v2.md`).

**Lo que se hace con los signos, una vez que están, sí es matemática.** Un triángulo i, j, k está frustrado si

  signo(Wᵢⱼ) · signo(Wⱼₖ) · signo(Wᵢₖ) < 0  [balance estructural; Harary, 1953]

El producto se hace sobre las aristas de W, no sobre el σ de los nodos. σ entra en el porqué: una arista está satisfecha en un estado σ si Wᵢⱼ·σᵢ·σⱼ > 0, y al multiplicar las tres

  (Wᵢⱼσᵢσⱼ)(Wⱼₖσⱼσₖ)(Wᵢₖσᵢσₖ) = (Wᵢⱼ Wⱼₖ Wᵢₖ) · σᵢ² σⱼ² σₖ².

Como cada σ² = 1, el resultado no depende de σ. Si es negativo, **ningún estado puede satisfacer las tres aristas a la vez**: eso es la frustración.

**Entonces la matemática es correcta, y opera sobre un signo que puso la extracción.** Si el signo no representa lo que se cree, la cuenta sigue bien hecha, y lo que cambia es de qué habla.

---

## 5. Una nota de extracción: "sub"

El patrón de tokens, `[^\W\d][^\W\d]{2,}`, exige al menos tres letras y toma la palabra entera. Probado el 3 nov:

| texto | tokens |
|---|---|
| `substring` | `substring` |
| `sub` | `sub` |
| `sub-tema` | `sub`, `tema` |
| `sub_tema` | `sub_tema` |

"sub" no está entre las 703 stopwords. En un texto formal sólo aparece como prefijo, pegado, y nunca sale suelto. En una interacción, una abreviatura o un fragmento se escribe solo, y el patrón lo toma como cualquier palabra; si se repite en al menos dos textos (`min_df = 2`) y queda entre los top_k, llega a nodo. El extractor no distingue palabra de fragmento. Esa distinción depende del tipo de texto, y es del productor (delamor: *"es EXTRACCIÓN"*).

<br>
<br>

---
---
---
---

<br>

# PARTE IV — Lo que la masa no tiene en cuenta, y qué se cuenta como "uno"

*Esta parte no es como las otras. No describe código ni propone nada: registra lo que apareció al mirar las tres partes juntas, en la conversación del 3 nov, sin forzarlo (delamor: *"no importa definir"*). Son observaciones, no conclusiones.*

---

## 1. El tercer tema: otras maneras de pesar las órbitas

delamor, 3 nov: *"volumen, densidad, trayectorias que caen… OTRA POSIBILIDAD… Ojo, se puede hacer así, o bien ojo, acá no estamos teniendo en cuenta tal cosa"*. Lo que se ve en el código, sin proponer nada:

- **Ojo, la medida.** La masa depende de cómo se sortean los estados de partida: con la banda [0,3; 0,7] de `sample_s0` da una cosa, y con todo el espacio, el volumen, da otra. La validación de §4.3.1 da *"exact basin volumes under the uniform measure"*, y el instrumento mide masas bajo `sample_s0`. En el colapso con N = 20 difieren un 11,4 %. Es el M1 de Kimi.
- **Ojo, las fases.** Una órbita de período 2 cuenta como una sola cuenca, se llegue por una fase o por la otra (`basin_masses` agrupa por órbita). Es una decisión, no la única posible.
- **Ojo, lo que tardan en caer.** `relax_orbit` devuelve la `cola`, los pasos hasta entrar en la órbita, y `basin_masses` la descarta. La masa cuenta *a dónde* cae cada trayectoria, no *cómo* ni *cuánto tarda*.
- **Ojo, por dónde pasan las trayectorias.** La masa cuenta sólo el punto de partida. No cuenta los estados que atraviesan las trayectorias en el camino, que sería algo como una densidad.
- **Ojo, la forma de la cuenca.** `basin_distance` mide cuántos cambios hacen falta para que un estado salte de cuenca, o sea, qué tan cerca está de la frontera. N_eff no lo usa.
- **Ojo, la profundidad.** La energía de cada atractor, la función de Lyapunov que garantiza la convergencia (LaSalle), tampoco entra.

Cada una sería otra manera de pesar las órbitas. La masa de cuenca usa sólo la primera.

<br>

---
---

## 2. Qué se cuenta como "uno"

En las tres partes aparece la misma pregunta:

- **En N_eff (Parte I),** el plug-in cuenta cada corrida emparejada consigo misma, y Simpson cuenta sólo los pares de corridas distintas.
- **En los signos de W (Parte III),** cada texto cuenta como uno, y un solo "pero" decide el signo de todos sus pares.
- **En las masas (Parte IV, §1),** cada punto de partida cuenta como uno, sin importar el camino, lo que tarda ni por dónde pasa. Y en la Parte II, "el colapso" se tomó como el extremo, cuando no es el mínimo.

En cada caso lo matemático está bien hecho, y lo que se elige es la unidad que se cuenta. Esa elección no siempre está a la vista.

delamor: *"es la línea trazándose entre la ciencia y el instrumento… el sesgo de 'contar' llenando espacios de 'medir'"*.

<br>

---
---

## 3. "Se comporta como un conteo"

Está escrito así en dos lugares:
- **en el paper**, v36 §4.3.1: *"N_eff behaves as a count — the number of effectively occupied basins — but converges as a mass"*;
- **en el docstring de `n_eff`**: *"Se comporta como un conteo (k órbitas de igual masa → k) pero converge como una masa"*.

La virtud que se le atribuye a la medida es que se lee como un conteo: se la valida por lo mucho que se parece a aquello que vino a reemplazar. El 5 oct el proyecto pasó del conteo de atractores a la masa de cuencas, de contar a medir, y adentro de la masa todavía quedan conteos: cada corrida, cada texto, cada punto de partida.

<br>

---
---

## 4. Las cuencas imaginadas

N_eff no cuenta cuencas reales. Cuenta cuencas *imaginadas*: dice cuántas cuencas **iguales** harían falta para dar la misma Σm². Si da 2,4, el paisaje "es como" 2,4 cuencas del mismo tamaño, y en el campo no hay ninguna cuenca de ese tamaño. El "uno" con que se cuenta es una cuenca ideal que no existe.

Lo mismo aparece en los otros dos temas:
- **el colapso** es todos los pesos iguales: otra igualdad construida, que se tomó como el extremo y no lo es;
- **en los signos**, cada texto vale uno: los textos se vuelven iguales entre sí para poder sumarlos.

En los tres, para medir algo desigual se lo traduce a unidades iguales que uno mismo construyó, y después se lee el resultado como si hablara del campo.

*No se sabe si es eso. Es lo que apareció quedándose ahí.*

<br>

---
---
---
---
