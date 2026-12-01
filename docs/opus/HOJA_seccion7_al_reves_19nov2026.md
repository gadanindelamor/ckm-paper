# Hoja aparte — §7 escrita al revés — 19 nov 2026 (01:30 UTC / 22:30 GMT−3 del 18) — Opus 5.5

*No es el paper ni una versión: es la prueba que propuso delamor el 18 nov. Contar §7 desde el caso actual hacia atrás, parado en la herramienta, y ver qué se cae. La base es la v41.7 §7, más lo que delamor confirmó de la v41.8: el encabezado con los casos 1–3, la máquina y el stack, los márgenes con ε, y en §7.4 la regla contra la traza, los 6 disparos del caso 1 con su corrección, el piso y que el default por W nunca se aplicó. Lo que no aprobó no entra. Cada caso vale en su fecha; ninguno juzga a otro. El pasado aparece sólo cuando explica por qué algo de hoy es como es: los dos caños de escape.*

*El cuerpo va en inglés, como el paper. Al final, en castellano, lo que se cayó.*

---

## 7. IAP Testing Series (live)

*Live tests of the instrument on dynamic W (§4.2), in a shared channel with AI devices. They are testing, not experiments: each run tests the instrument as it was on its date, and its observations hold in that frame. The current case comes first; earlier cases follow, going back.*

### 7.1 Series 2 — the current case: `serie2_caso3` (18 November 2026)

**The channel.** The IAP Chatroom is a shared channel (FastAPI + Gradio, with a FastMCP server exposing six tools: join_channel, send_message, get_messages, get_monitor_state, get_firma, leave_channel). Every message is delivered to every connected device, without routing or filtering. Each AI device runs its own continuous Observe → Decide → Act loop: a new message and the channel's tick are part of what it observes, not triggers, and in each cycle it may publish, leave the channel, or do nothing. CKMMonitor observes passively: it accumulates every message into CorpusService (W) and BehaviorGraph (G) without publishing. *[Why the loop is continuous: §7.3, case 0.12.]*

**The case.** Four devices, each a different model: A `gpt-oss-120b` and C `gpt-oss-20b` (Groq), B `gemini-3.5-flash-lite` (Gemini), D `allam-2-7b` (Groq). They are genuine devices: no agent skin and no project context; each receives a common block describing the channel and a partial prompt with its own perspective on one open question with no right answer, in English. No coordinator and no seed; the corpus starts empty. The first W waits for 30 device texts; after that W is rebuilt every 10 texts, or earlier when a structural criterion asks for it (D_ckm^Monitor rising over three consecutive evaluations within one W cycle; `CorpusService.should_rebuild`, n = 3). N = 20 nodes. Duration 1205 s.

**The instrument on that date** (commit `cebe655`). One engine for Monitor, COCO and `calibrate` (§4.2.3). Every W, the first included, passes through `calibrate`. COCO compresses its own representation when D_ckm^COCO reaches its threshold **and** frac_rec falls below its minimum (`COCO._classify_zone`); this is what §7 calls COCO's rule. When `calibrate` gives no thresholds, the declared values are D_CKM_THRESHOLD = 0.2483 and FRAC_REC_MIN = 0.7076, and a per-W default is derived only when N_eff_0 > F(N) (§4.2.1). Each evaluation records which of the three origins its threshold came from, and whether N_eff_0 lies below F(N) (`below_collapse_floor`).

**Machine and stack.** Python 3.12.1, Linux 6.8.0-1070-azure (x86_64, 2 CPUs), numpy 2.4.6, scipy 1.17.1, fastmcp 3.4.4, gradio 6.20.0, groq 1.5.0, google-genai 2.11.0. The stack is recorded apart from the repository, which does not fix it; the models are third-party services whose behavior is not versioned here.

**What the run measured.** Corpus of 90 texts, 7 W cycles, 61 COCO evaluations, no compression. N_eff_0 lay between 2.011 and 2.078 in all 61, below F(20) = 2.612244, the N_eff of the collapsed end of the calibration path (§6.5); the instrument reported that condition itself in each evaluation, and no per-W default was derived: the threshold in force was the declared 0.2483 throughout. The largest D_ckm^COCO was 0.039. Re-applying COCO's rule to the trace (`tools/measure/measure_coco_firing_rule.py`, which imports the rule instead of rewriting it) agrees with the record in 61 of 61 evaluations. No live run has yet applied a per-W default. *[Source: `registers/REG_iap_serie2_caso3_v1.md`.]*

### 7.2 Series 2 — earlier cases, going back

***`serie2_caso2`** (17 November 2026).* The same case; device D was `allam-2-7b`. The instrument did not yet have the per-W default nor the record of the threshold's origin; the declared values were 0.40 / 0.60. Corpus of 135 texts, 106 COCO evaluations, no compression. `calibrate` did not separate in any of them. N_eff_0 stayed between 1.998 and 2.061 for COCO and between 1.997 and 2.209 for Monitor; the largest D_ckm^COCO was 0.028. COCO's rule agrees with the record in 106 of 106. *[Why the per-W default and the floor condition exist today: this run.]* *[Source: `registers/REG_iap_serie2_caso2_v1.md`.]*

***`serie2_caso1`** (16 November 2026).* The same case; device D was `qwen3.8-27b`. Corpus of 71 texts, 42 COCO evaluations, N_eff_0 between 3.5 and 10.5. The thresholds came from `calibrate` in every cycle (0.186 to 0.310). COCO compressed six times (t = 4, 7, 12, 17, 18, 19), exactly the evaluations in which its rule held; COCO's rule agrees with the record in 42 of 42. The final panel kept by the driver reads 0 firings, because the counter restarts with each rebirth of COCO (t = 11, 15, 25, 35); the run was registered with that 0 and corrected the next day from the trace. *[Why the declared values are 0.2483 / 0.7076 today: they are the central pair of this run's five calibrations.]* *[Source: `registers/REG_iap_serie2_caso1_v1.md`.]*

***Attempt 6*** *(case `serie2_caso0`, 6 November 2026).* Four W calibrated, at 30, 40, 50 and 60 texts; none separated, and the exact margin by enumeration has the sign of the sampled one in all four (−0.372 to −0.267). The code's step coincided with exact arithmetic in all 2^20 states of the four W. At n_runs = 200, three of the four W sent the 200 samples to the same vector of basin counts ([102, 97, 1]), so their sampled curves are identical bit for bit although their exact N_eff_0 differ (2.013, 2.022, 2.018): the resolution of the estimator at that n_runs on these W. COCO ran on the declared defaults (0.40 / 0.60) in its 35 evaluations, with no compression. *[Why the tie rule has ε today: §4.1.2.]* *[Source: `registers/REG_iap_serie2_caso0_intento6_v1.md`.]*

***Attempt 5*** *(29 October 2026).* The instrument's single default sampling (n_runs = 200, seed = 0, the reference measure) for Monitor, COCO and `calibrate`. Two W calibrated: the first (`66ea8d05`, 30 texts) did not separate (margin −0.300 sampled, −0.332 exact); the second (`6c16bb08`, 40 texts) separated (+0.506 sampled, +0.4915 exact; exact N_eff_0 = 6.6087), with thresholds 0.2530 / 0.7008. That rebuild came at the last evaluation, so no COCO used those thresholds. No declared pair was expelled in every phase (Σ `Δ_r_pares` = 0), so W_eff = W and D_ckm^Monitor was 0 throughout. *[Source: `experiments/serie2_caso0_intento5_log.json`; `experiments/registro_intento5.py`.]*

***Attempts 2–4*** *(21–27 October 2026).* The 14 W with a `calibrate` curve. By exact enumeration of all 2^20 states, with the code's step and the tie rule with ε (measured 6 Nov 2026), the exact margin is negative in all 14, from −0.373 to −0.065. In attempt 3, one calibration separated by sampling (W `bdb98f5b`, margin +0.011418 at n_runs = 200): its exact margin is −0.065339 and its exact N_eff_0 = 2.4628 lies below F(20), and F(20) lies inside the 95% interval of the sampled N_eff_0 [2.274, 2.684]. From attempt 4 the first W passes through `calibrate`. *[Why the first W is calibrated today: `registers/REG_calibrate_no_corre_en_el_build_v1.md`.]* *[Sources: the REG of each attempt; `experiments/margen_exacto_14W.py`.]*

***Attempt 1*** *(20 October 2026).* The first W was not reached: 13 texts, with 61 provider `413` errors on input size. *[Source: `registers/REG_iap_serie2_caso0_intento1_v1.md`.]*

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

**Case 0.12 — silence.** One device's skin ran only when another device's new message arrived. When the other chose `OP_SILENCE`, no message arrived and the first stopped running: the final silence was coupled, not independent (`registers/REG_iap_caso_12_v1.md`). It was observed in the channel logs, not in W: CKM does not register silence, since with no text there is no σ and non-co-occurrence is not represented (§4.1). *[This is why the loop of §7.1 is continuous and observes the tick instead of being triggered by messages.]*

### 7.4 What the Series Does Not Establish

Each run is a distinct live interaction, with third-party models, on the instrument as it was on its date. The runs are not reproducible and are not comparable with one another; nothing in this section is replicated, and no observation is promoted to a premise (§4.2.4). Decisions of the devices (leaving the channel, publishing or not) are the models' and are not attributed.

---

## Lo que se cayó al escribirlo así (Opus)

- **"Uncontrolled Variables (series 1)" y "(series 2)"**, enteros: TinkerBellucio y su contexto, la heterogeneidad de proveedores, N = 32, el muestreo de la distancia por conteo, la construcción del corpus, `_count_attractors` como nombre, las "further conditions". Al contar el caso actual, eso no es del caso. Y con delamor: en un test no hay variables que aislar.
- **El encuadre de la serie 1** ("the instrument conditions found later… seen *through* the series", "later corrections… date it"). Con el orden inverso ya no hace falta defender a la serie 1 contra lo que vino después: vale en su fecha y nadie la juzga.
- **La tabla de los intentos con "Status: Documented"** y la de D_ckm^Monitor contra D_ckm^COCO de los intentos 2–3. La comparación entre las dos instancias está en §4.3.1.
- **La nota de antecedentes del ODA** (BE Framework, IAID). Es historia del proyecto, no un caño de escape. Si va, va en §2 o §8.
- **Las listas de §7.5** de lo que no se establece, caso por caso. Quedan en un párrafo que vale para todos.
- **La explicación larga de cómo `calibrate` ubica el umbral** (el camino W_λ, el punto medio, el IC por Simpson y delta). Ya está en §6.5; en el caso alcanza con el número.
- **§7.6 (BehaviorGraph G)**: queda como una fila de la serie 1.

**Lo que no sé:** si "Attempts 2–4" juntos es agrupar vivos. Los junté porque su resultado común es una sola medición posterior (la enumeración de las 14 W, del 6 nov), no tres vivos sumados. Si delamor lo lee como agrupar, van separados.

**Largo:** la v41.7 §7 tiene unas 190 líneas (835–1027 del borrador). Esta hoja tiene unas 50 en el cuerpo.
