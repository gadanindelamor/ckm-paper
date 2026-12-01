# FICHAS_elementos_ckm_v1

*Copia hecha por Opus el 10 nov 2026 desde `antropic/ckm___memories/FICHAS_elementos_ckm_v1.md` (archivo del 6–7 oct, en la PC de delamor, fuera del repo), para que Code la tenga como base del glosario de objetos del texto 30. El original no se tocó. El trabajo de fichas se abandonó después del 7 oct: esta copia es traza, no se actualiza.*

*6 oct 2026. Pedido de delamor: "y así con cada elemento importante". Redacta Claude Opus 5.5 (Cowork).*
*Ficha por elemento. Para cada uno: de dónde viene, qué hace según el código, a qué se aplica, en qué régimen vive, dónde está ubicado, y si el nombre dice lo que hace.*
*Solo va lo que ya se leyó en la traza o en el código (el 5 y el 6 oct). Lo que falta buscar dice **a buscar**: no se completa de memoria.*

---

## Plantilla

| campo | |
|---|---|
| **A quién sirve** | si es un servicio: a quién y qué le da (delamor: "services son servicio a alguien") |
| **Origen** | primera aparición en la traza (doc, fecha, con quién) |
| **Definición** | la definición textual más reciente que tiene autoridad |
| **Qué hace (código)** | archivo:línea |
| **Se aplica a** | su dominio de interpretación, y las transferencias con su estado |
| **Régimen** | W estática (foto) / W dinámica / los dos |
| **Ubicación** | dónde está: en la puerta, al costado (se consulta), adentro de un ciclo |
| **Nombre ≠ función** | si el nombre dice algo que el elemento no hace (Babel) |
| **Abierto** | |

---

## 1. Gatekeeper (portero) — completa (6 oct)

| campo | |
|---|---|
| **A quién sirve** | **No es un servicio** (DEFS v14). Es un criterio que se consulta. |
| **Origen** | Informe v4 (abril 2026, Sonnet 4.6, "Conversación Abril 2026"): *"Filtro previo (portero): función binaria de validación rápida. Aprueba o rechaza ingreso de un nodo."* Criterios pendientes (R15) del v4 al v11. |
| **Definición** | Informe v16 §19 (abril): *"Un nodo N es admitido al grafo CKM si y solo si se cumplen C1–C4."* DEFS v14 (delamor): *"no es un servicio… No tiene instancia, estado ni ciclo de vida: es un criterio… su dominio son las declaraciones de capacidades."* |
| **Qué hace (código)** | `process/initial_static_model/core.py` L293 `gatekeeper()`: evalúa C1–C4 y devuelve el resultado sin tocar σ. L342 `admit()`: además prende el nodo en σ, y eso no le corresponde. `mcp_adapter.evaluate` L111 usa solo `gatekeeper()`. |
| **Se aplica a** | **Nació** sobre nodos-concepto del grafo (v16: COCO, perspectiva, AWARENESS…). Desde el 8 jul (`f313e03`) también sobre capacidades MCP. DEFS v14 declara su dominio en **declaraciones** (el dominio de M.M) y llama "transferencia" a los conceptos. La traza dice el orden inverso: nació en conceptos. |
| **Régimen** | W estática (foto). |
| **Ubicación** | **Al costado:** es un juez al que se consulta. **No va en la puerta** (delamor). La DEFS v14 propone un SLA *"Gatekeeper → CorpusService: evalúo antes de que el nodo entre"* que lo pondría en la puerta, y eso choca. |
| **Nombre ≠ función** | **Sí, doble.** "Gatekeeper/portero" nombra una puerta, y "admitir/admisión" (v16, DEFS, `AdmissionResult`, `admitted`, `admit()`, `transit_admit()`) nombra dejar entrar. Lo que hace es dar una **sentencia: válido / no válido, con fundamentos**. No abre puertas ni admite. |
| **Abierto** | ¿Se renombra o queda como nombre histórico? · `admit()` y `task_mode` guardan estado · De qué está hecha W en el dominio de M.M: de declaraciones (circular) o de la traza. |

---

## 2. COCO

| campo | |
|---|---|
| **A quién sirve** | A los agentes del canal: les manda la señal de temperatura (TOO_COLD / NOMINAL / TOO_HOT; ahora también UNKNOWN). Informe v28: *"STOP y TEMP_SIGNAL se envían a los agentes usando la Highway Network de IAP."* En el IAID era otra cosa: el registro donde los devices publican sus capacidades. |
| **Origen** | IAID (jul 2024): *"common collective unconsciousness (COCO)… a registry ledger where any device… can publish its behavior capacities."* En el código: `coco.py`, *"Collective COCO-Regulator, ex thermostat, ex registry (BE Framework)"*. Nace dentro de CorpusService el 13 ago (`b0311a8`). |
| **Definición** | DEFS v14: *"El regulador. Nace con W al momento del rebuild, opera sobre ese espacio congelado."* Paper v26 4.6: *"a field regulator, not a field observer."* |
| **Qué hace (código)** | `services/coco.py`: `observe()` calcula D_ckm y `frac_rec`, y clasifica la zona (L575). Si corresponde, comprime `Δ_r_compresiones ← α·Δ_r_compresiones` (el operador de compresión, "operadorstop"). |
| **Se aplica a** | El campo del corpus, por intermedio de Δ_r de Monitor, que COCO lee y no escribe. |
| **Régimen** | W dinámica. |
| **Ubicación** | **Adentro de un ciclo.** Hoy está partido: CorpusService lo crea en cada rebuild y Monitor se queda con la instancia vieja (dos COCO). delamor: *"COCO es con Monitor… aspectos de lo mismo."* |
| **Nombre ≠ función** | En el IAID, COCO era el **registro** de declaraciones (donde M.M decide). Hoy es un **regulador** que comprime. El nombre cruzó de un objeto a otro: "ex registry". |
| **Abierto** | `TASK_monitor_coco_ciclo_orbita_v1` · El vacío pasa como "stable" (L575) y `frac_rec = 1.0` sin baseline (L268) · Su baseline, ¿sobre W sola o sobre W + Δ_r? |

---

## 3. MonitorService

| campo | |
|---|---|
| **A quién sirve** | A quien quiera ver cómo evoluciona la interacción: devices y personas del canal. Lo expone la tool MCP `get_monitor_state`. Informe v28: *"Monitoreo de dinámica y evolución de interacciones."* |
| **Origen** | **a buscar.** |
| **Definición** | DEFS / paper: *"impartial observer; sole writer of Δ_r_pares; blind to regulation by object separation."* |
| **Qué hace (código)** | `services/monitor_service.py`: por cada texto, `evaluate` (σ declarado) → `_relax` (**una sola fase**, por la paridad de max_iter=200) → `_rejected_pairs` → `Δ_r_pares`. `_invalidar_si_W_cambio` (L258) resetea según la causa: "N", "nodos" o "pesos". |
| **Se aplica a** | Textos del canal y del corpus. |
| **Régimen** | W dinámica. |
| **Ubicación** | Adentro de un ciclo. Nota sin optar ("nopta"). |
| **Nombre ≠ función** | No. Observa y no regula. |
| **Abierto** | Fase única versus órbita (tres clases: aceptado / expulsado / torsión) · Ciclo de vida común con COCO. |

---

## 4. CorpusService

| campo | |
|---|---|
| **A quién sirve** | A los otros servicios: les entrega W. No le da nada directamente a los participantes. **a confirmar con delamor.** |
| **Origen** | `services/` desde el 28 may (`6d563fd`), con `min_texts`. |
| **Definición** | Paper v26 4.8: *"stateful; accumulates texts and builds W from co-activations."* |
| **Qué hace (código)** | `ingest` (L94): suma textos y, si hay `min_texts`, **reconstruye W en cada ingest**, salvo con `rebuild_suspendido=True`, que es como lo usa el canal vivo (`ckm_monitor.py` L64). En `_rebuild` crea a COCO (L293–295). |
| **Se aplica a** | Textos. |
| **Régimen** | Fases propias del corpus (acumulación / evaluación). Produce W dinámica. |
| **Ubicación** | **La puerta de W**, junto con NodeExtractor: por ahí entra lo que cambia W. |
| **Nombre ≠ función** | El nombre es correcto, pero hace algo que no le toca: crea a COCO. delamor: *"es un atrevido… que deje en paz a COCO."* |
| **Abierto** | Hoy hay dos extremos: rebuild con cada texto, o W congelada para siempre. No existen las mesetas con saltos. `should_rebuild` da la señal, pero nadie la usa. |

---

## 5. NodeExtractor

| campo | |
|---|---|
| **A quién sirve** | A CorpusService (los pares) y a MonitorService (σ de cada texto). Es interno. |
| **Origen** | **a buscar.** |
| **Definición** | Paper v26 4.8: *"stateless, no LLM… It decides which nodes exist."* DEFS v14: *"elicitación de lo que existe, no un criterio de admisión."* |
| **Qué hace (código)** | `accumulate` (pares que coocurren) y `evaluate` (σ sobre nodos conocidos). Top_k con regla de desempate por precedente (REG_seleccion_nodos_desempate_v1). |
| **Se aplica a** | Textos → términos. |
| **Régimen** | Corta en el rebuild: es uno de los cuatro lugares donde lo estructural se vuelve topológico. |
| **Ubicación** | La puerta de W: decide quién tiene fila. Los que quedan fuera del borde son los escondidos. |
| **Nombre ≠ función** | **a revisar.** |
| **Abierto** | Registrar quién quedó justo afuera del borde en cada rebuild. · **Matiz (7 oct, ver abajo).** |

### NodeExtractor — abierto para explorar (7 oct 2026, delamor + Opus)

*Estado: **propuesto**, no verificado. delamor: "aún no" y después "ahora sí: dejalo anotado, para ser explorado junto a todo lo que sucede luego de NodeExtractor en ese contexto".*

- **Extrae formas, no significados.** Usa TF-IDF con stopwords y bigramas, sin stemming ni lematización (`node_extractor.py`, `_vectorizer`). El error va en las dos direcciones:
  - **separa lo que es uno:** las familias y los parientes ("error" / "errar") y las traducciones ("UNKNOWN" / "desconocido") terminan como nodos distintos y sin relación. Si además no co-ocurren, W tampoco los relaciona;
  - **junta lo que son dos:** la polisemia ("desconocido" como persona y como lo que no se sabe) queda en un solo nodo.
- **"El error es al errar, al señalar"** (delamor). La separación no está en las palabras, la hace quien señala. El parentesco existe en el campo y W no lo ve, como los escondidos.
- **UNKNOWN ≠ desconocido:** "desconocido" es impersonal y suena a propiedad del objeto. UNKNOWN, en el CKM, es un estado del que observa ("no lo sé", "sin medición").
- **Pregunta LaSalle (propuesta):** ¿un término es elemento del conjunto invariante máximo de su familia de palabras? Hoy no: NodeExtractor no tiene una dinámica con función de Lyapunov (la selección es estática: top_k más desempate por precedente). LaSalle aparece en el CKM sobre σ en W (DEFS v5/v14: atractor ∈ L, con actualización asíncrona). **Posible exploración:** iterar corpus → nodos a lo largo de los rebuilds, con la memoria que da el desempate por precedente. Los términos que sobreviven a todos los rebuilds serían algo parecido a un conjunto invariante de ese mapa. Para llamarlo LaSalle hace falta una función que no crezca a lo largo de las iteraciones, y esa función todavía no existe.
- **Contexto de exploración:** todo lo que pasa *después* de NodeExtractor (el borde y los escondidos, los rebuilds, la coocurrencia y la ausencia de coocurrencia, los cuatro cortes de estructural a topológico) se explora junto con esto, no por separado.

---

## La familia `services/`: ¿da servicio a alguien? (6 oct)

*delamor: "services son servicio a alguien." Se revisaron uno por uno los archivos de `services/`, leyendo el docstring de cada uno y la fecha de su primer commit.*

| archivo | desde | ¿a quién sirve? | ¿servicio? |
|---|---|---|---|
| `monitor_service.py` | 28 may | a quien observa el canal (`get_monitor_state`) | **sí** |
| `firma_ckm.py` | 8 jul | a cualquiera que verifique (`get_firma`) | **sí** |
| `coco.py` | 5 jun (proto) | a los agentes del canal (temp_signal) | **sí** |
| `corpus_service.py` | 28 may | a los otros servicios (les entrega W) | interno |
| `node_extractor.py` | 28 may | a Corpus y a Monitor | interno |
| `w_version.py` | 8 jul | a Firma: *"Requerido por Firma_CKM"* | interno |
| `landscape_engine.py` | 15 sep | a COCO y Monitor: *"rutinas compartidas… funciones puras"* | **no: es biblioteca** |
| `ckm_landscape_config.py` | 15 sep | *"Todavía no la consume ningún servicio"* | **a nadie (hoy)** |
| `gatekeeper_c1.py` | 15 sep | se consulta; DEFS v14: *"el Gatekeeper no es un servicio"* | **no: es criterio** |
| `analytics.py` | (3 oct, último cambio) | a quien analiza: clustering, jerarquía, P4 | **no: es análisis** |
| `cluster_frontier_density.py` | 11 sep | *"función propuesta para analytics.py"* | **no: es propuesta** |
| `behavior_graph.py` | 1 ago | grafo de comportamiento en paralelo a W (POC, caso 0.15) | **a confirmar** |

**Lo que se ve.** De los doce archivos de `services/`, **tres dan servicio a alguien de afuera** (Monitor, Firma y COCO), y los tres llegan a los participantes por el canal. Otros tres son internos y sirven a los servicios. Los demás no son servicios: una biblioteca, un contrato que nadie consume, un criterio, análisis y una propuesta. El nombre de la carpeta dice "servicio" y adentro hay de todo. Es otro Babel.

---

## Principio (delamor, 6 oct)

*"No forcemos a que VersionManager tenga definición con sentido en, por ejemplo, el Modelo W estática. No va a tenerlo."*

Un elemento puede **no tener sentido** en un régimen. En ese caso la ficha dice **"no aplica"**. No se le inventa un papel.

*"No forzar objetos en modelos de W."* Los modelos son sobre W: estática o dinámica. Los objetos del instrumento (servicios, firmas, señales, operadores) **no se reparten** entre esos modelos. Cada ficha dice qué hace el objeto y qué necesita. Si necesita que W cambie, se anota como dato, no como pertenencia.

---

## 6. Firma_CKM

| campo | |
|---|---|
| **A quién sirve** | A **cualquiera** que quiera verificar que algo ocurrió en presencia del campo, sin tener que confiar en nadie. Tool MCP `get_firma`. *"La verificación es abierta. El corpus es público."* |
| **Origen** | **Informe v28 §42.2 (jun 2026, Sonnet 4.6):** *"Concepto emergido en la misma sesión. Certifica **traza** — no contenido del evento."* En código: `c91b280` (8 jul, sesión 46, junto con W versioning). Antes, en `b4e9516` (25 jun), solo como nombre. |
| **Por qué** | **Para resolver la confianza circular de una CA** (Informe v28): *"CA: confía en mí porque alguien más confió en mí. Cadena de confianza delegada. Círculo. Firma del Corpus: esto ocurrió en presencia de este campo… No pide confianza — presenta evidencia estructural. La verificación es abierta."* Es la pregunta de TRUST (¿la confianza es transitiva?), contestada con traza en lugar de cadena. |
| **Qué es** | `{sha256(W_momento), D_ckm(t), temp_signal, n_agentes, timestamp, sha256(Δ_r acumulado)}`. Sin contenido, sin texto, sin nombres no declarados. |
| **M.M** | *"Si un agente declara que una interacción ocurrió con Firma_CKM X — y X no existe en el registro del corpus — murió. Sin castigo. Como consecuencia estructural."* **Es el lugar donde M.M muerde en la traza:** una declaración (de interacción) se verifica contra el registro. |
| **Régimen** | W dinámica. **No aplica en W estática**, porque una foto no tiene traza que firmar. |
| **Ubicación** | Al costado: registra la forma del campo en un momento y no interviene. Paper v26: *"analogous to a notary, not a Certificate Authority."* |
| **Dependencias** | COCO (temp_signal), MonitorService (D_ckm), W versionado. **WVersionManager nace para que Firma pueda existir.** |
| **Nombre ≠ función** | No: firma, y nada más. |
| **Abierto** | `temp_signal` decía NOMINAL por ausencia; desde `c06db07` dice UNKNOWN · La verificación se describe como "verificación estructural abierta" (Informe v30). |

---

## Cronología de apariciones (git y primer Informe que lo nombra)

*Se encontró el 6 oct con `git log -G` y un grep en los Informes v1–v32. Es la primera aparición encontrada; puede haber antecedentes en conversaciones que no quedaron escritas.*

| elemento | primer código | primer Informe |
|---|---|---|
| Portero / Gatekeeper | `c864f53` 11 may (CKM v25) | v4 (abr) "portero"; v16 (abr) C1–C4 |
| W_mixta | `c864f53` 11 may | v27 |
| MonitorService, CorpusService, NodeExtractor, D_ckm, Δ_r | `6d563fd` 28 may (`services/`) | Monitor v28 · Corpus v30 (§50 "Definiciones de cierre") · NodeExtractor v29 · D_ckm v27 · Δ_r v29 |
| COCO (thermostat) | proto `28ec9de` 5 jun; `COCOThermostat → COCO` en `a45aa35`, 10 ago | v27–v28 (Informe v1, abr: COCO del IAID como "consciencia colectiva", R07, R11) |
| Firma_CKM | `b4e9516` 25 jun (nombre); `c91b280` 8 jul | v28 §42.2 |
| W versioning (WVersionManager) | `c91b280` 8 jul | v30 |
| N_eff | `5fdd6e2` 8 sep | — (en REG, no en Informes) |
| SALAMANCA | `ecebbcb` 13 ago (META_REG) | v32 §65 |
| Néel | `9c32030` 20 sep | v32 §64.3 |
| CKMLandscapeConfig | **a buscar** (ningún resultado con `class CKMLandscapeConfig`) | — |

**Lo que se ve.** Monitor, Corpus, NodeExtractor, D_ckm y Δ_r aparecen **en el código (28 may) antes que en los Informes** (v27–v30, jun–jul). En esos casos el código es el origen, y "qué es y por qué" hay que buscarlo en los REG y en los commits de mayo, no en los Informes.

---

## Pendientes de ficha

Δ_r (pares / compresiones) · D_ckm / D_masa_cuencas · N_eff · c(S) · Δ · W_mixta · WVersionManager · CKMLandscapeConfig · SALAMANCA · Néel · el operador de compresión de COCO · `stop_signal` · M.M.

Se completan **de a uno**, con delamor, leyendo la traza de cada uno antes de escribir.

- **El criterio de elicitación se registra junto a las observaciones, en JSON** (delamor, 7 oct). Leído en el código (`main` local):
  - **Hoy no se registra.** El estado JSON de `CorpusService` lleva `n_nodes`, `min_texts`, `w_sha` y `rebuild_suspendido`, **pero no el criterio con el que se extrajeron los nodos**: `top_k`, `ngram_max`, el conjunto de stopwords (no tiene versión ni hash), `token_pattern`, `TOL_EMPATE` y la regla de desempate por precedente.
  - Consecuencia: dos W con el mismo `w_sha` se pueden comparar; dos W extraídas con criterios distintos **no se distinguen en la traza**. El criterio es la mano que señala, y hoy no deja huella.
  - **Abierto [delamor]:** dónde vive. ¿En la Config como **declarado** (es una decisión, no una medición, y determina las filas de W), o en un bloque propio del JSONL?
