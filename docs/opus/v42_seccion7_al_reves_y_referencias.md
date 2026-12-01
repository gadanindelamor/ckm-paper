# v42 del paper — la §7 nueva y lo que cambia alrededor — 19 nov 2026 (Opus 5.5)

*Sin vínculo con la PC no puedo armar el archivo completo de la v42, porque la v41.7 está en el repo y acá no la tengo entera. Este archivo trae lo que la v42 cambia: la §7 nueva y la lista de referencias que se mueven. Cuando vuelva el vínculo, se arma así: v41.7 + esta §7 en lugar de la vieja (líneas 835–1027 del borrador) + las referencias.*

**Respecto de la hoja aprobada:**
0. **Las corridas anteriores de la serie 2 van en una tabla** (delamor, 19 nov: "sí, genial"). Quedan aparte sólo dos notas con datos: F(N) y `bdb98f5b` (intentos 2–4), y la resolución del estimador (intento 6). Los "—" de la columna de compresiones de los intentos 3 y 4 son datos que no vi en lo que leí de esta sesión: se completan desde los REG al armar. Lo mismo las fechas de los intentos 2, 3 y 4: las tomé de las fechas de sus archivos de REG, no de lo que dice cada REG adentro, y se verifican al armar.
1. **Datos sí, proceso no** (delamor, 19 nov: "lo que son datos… si aportan algo, sí… tiene un corte"). Salen las notas de por qué algo existe hoy, la corrección del 0 del caso 1, "el instrumento todavía no tenía…" y el "per-W default", que no está definido en la v41.7 y que ningún vivo aplicó. El caso 0.12 queda como observación, sin el "por eso".
2. **Sale el puntero "(§4.2.1)"**, que en la v41.7 queda colgado.
3. **Vuelve la forma cerrada de F(N)** al párrafo de los intentos 2–4. En la v41.7 estaba sólo en §7.4, y §6.5 y §4.1.5 la citan. Es el texto de la v41.7, tal cual.

---

## 7. IAP Testing Series (live)

*Live tests of the instrument on dynamic W (§4.2), in a shared channel with AI devices. They are testing, not experiments: each run tests the instrument as it was on its date, and its observations hold in that frame. The current case comes first; earlier cases follow, going back.*

### 7.1 Series 2 — the current case: `serie2_caso3` (18 November 2026)

**The channel.** The IAP Chatroom is a shared channel (FastAPI + Gradio, with a FastMCP server exposing six tools: join_channel, send_message, get_messages, get_monitor_state, get_firma, leave_channel). Every message is delivered to every connected device, without routing or filtering. Each AI device runs its own continuous Observe → Decide → Act loop: a new message and the channel's tick are part of what it observes, not triggers, and in each cycle it may publish, leave the channel, or do nothing. CKMMonitor observes passively: it accumulates every message into CorpusService (W) and BehaviorGraph (G) without publishing.

**The case.** Four devices, each a different model: A `gpt-oss-120b` and C `gpt-oss-20b` (Groq), B `gemini-3.5-flash-lite` (Gemini), D `allam-2-7b` (Groq). They are genuine devices: no agent skin and no project context; each receives a common block describing the channel and a partial prompt with its own perspective on one open question with no right answer, in English. No coordinator and no seed; the corpus starts empty. The first W waits for 30 device texts; after that W is rebuilt every 10 texts, or earlier when a structural criterion asks for it (D_ckm^Monitor rising over three consecutive evaluations within one W cycle; `CorpusService.should_rebuild`, n = 3). N = 20 nodes. Duration 1205 s.

**The instrument on that date** (commit `cebe655`). One engine for Monitor, COCO and `calibrate` (§4.2.3). Every W, the first included, passes through `calibrate`. COCO compresses its own representation when D_ckm^COCO reaches its threshold **and** frac_rec falls below its minimum (`COCO._classify_zone`); this is what §7 calls COCO's rule. When `calibrate` gives no thresholds, the declared values are D_CKM_THRESHOLD = 0.2483 and FRAC_REC_MIN = 0.7076. Each evaluation records where its threshold came from, and whether N_eff_0 lies below F(N) (`below_collapse_floor`).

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
| attempt 4 | 27 Oct 2026 | 94 | 7 | 65 | — | 0 of 7 | see below | `REG_iap_serie2_caso0_intento4_v1` |
| attempt 3 | 23 Oct 2026 | 56 | 4 | 27 | — | 1 of 3 by sampling; exact margin negative | see below | `REG_iap_serie2_caso0_intento3_v1` |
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

---

## Referencias que se mueven fuera de §7

La numeración vieja y la nueva no coinciden. Regla: cada cita apunta adonde quedó el contenido que citaba.

| cita en la v41.7 | qué citaba | pasa a |
|---|---|---|
| §7.4, para los intentos 2–6, los márgenes, F(N) o el extremo colapsado (en §4.1.5, §4.2.2, §6.5, §9.1, §9.2 y donde aparezca) | hallazgos de la serie 2 | **§7.2** |
| §7.4, para el silencio del caso 0.12 | serie 1 | **§7.3** |
| §7.5 | lo que no se establece | **§7.4** |
| §7.6 (BehaviorGraph G) | prueba de concepto | **§7.3** (fila del caso 0.15) |
| §7.1 en §3.9 ("the same name is used in §7.1 for a property of the device loop") | el loop del device | **§7.1**, sin cambio |
| §7.2 / §7.3 viejas (variables, tabla de casos) | ya no existen | se revisa una por una al armar; si alguna cita apunta ahí, va a §7.2 o §7.3 según el caso |

**Lo que no sé desde acá:** la lista completa de citas. Sólo vi algunas partes de la v41.7 en esta sesión. Al armar en el repo, un grep de `§7` en todo el archivo las encuentra todas, y cada una se resuelve con la tabla.

**El outline del paper** no cambia: "7. IAP Testing Series (live)".

---

## Otros cambios de la v42 fuera de §7: datos verificados que venían de la v41.8

*delamor, 19 nov: "las cosas que vos agregaste de datos a la 41.8 y la 41.9… si corresponden, ponelos… las charlas no". Entran sólo los que son dato del instrumento, verificados en el código o en los REG. No entran §7.1 de la v41.8 (lo que ve cada device), los diffs y los 429, "lo que separa", los bullets de §7.5, §4.3.2 (aislar), §3.7 (el azar) ni F1 (el monólogo).*

**1. §4.2.1, al final** (después de "COCO is born and reborn with each W cycle."). Describe lo que el código hace cuando `calibrate` no da umbrales. Verificado en `services/coco.py` y `services/monitor_service.py` el 18 nov:

> When `calibrate` gives no thresholds, COCO uses declared values: D_CKM_THRESHOLD = 0.2483 and FRAC_REC_MIN = 0.7076, the central pair of the five calibrations of case `serie2_caso1` (§7.2), measured on the current D_ckm. When both thresholds of a cycle are declared, COCO instead places them within the range of its own W: D_threshold = 0.543 · D_ckm(W_collapse) and FR_min = p + 0.473 · (1 − p), where D_ckm(W_collapse) = 1 − ln F(N) / ln N_eff_0 and p = F(N) / N_eff_0 are the D_ckm and frac_rec of the collapsed end of the calibration path (§6.5). The two fractions come from one calibrated pair and were measured only for N_eff_0 between 4.1 and 10.5. When N_eff_0 ≤ F(N), nothing is derived and the declared values stay. Each evaluation records the origin of its threshold (`calibrate`, per W, or declared) and whether N_eff_0 lies below F(N) (`below_collapse_floor`).

Con esto, el "per-W default" que se sacó de §7.1 queda definido acá. En §7.1 se puede decir otra vez, si hace falta, apuntando a §4.2.1.

**2. §6.6.** La v41.7 dice que sin registro COCO usa "(0.40 / 0.60)", y el código de hoy usa 0.2483 / 0.7076. Si se deja, el paper afirma algo que el código no hace. Cambia:

> "COCO uses the declared defaults (0.40 / 0.60)" → "COCO uses the declared defaults (`D_CKM_THRESHOLD`, `FRAC_REC_MIN`; the test reads them by name)"

**3. §9.1, una fila nueva** debajo de la de la separación de `calibrate`:

> | Measurement | COCO's rule (§7.1) re-applied to the trace of each live run | Agrees in every evaluation: 106 of 106 (case 2), 42 of 42 (case 1, six compressions), 61 of 61 (case 3) (§7.1, §7.2) |

**4. §9.2, en COCO:** "It has run on the live IAP channel in attempts 2–6 of series 2." → "…in attempts 2–6 and cases 1–3 of series 2."

---

## Para acordarse al armar la v42 con la PC

1. Las **fechas de los intentos 2, 3 y 4**: verificarlas en lo que dice cada REG adentro. En la tabla de §7.2 las tomé de las fechas de los archivos.
2. Las **compresiones de los intentos 3 y 4**: completar los "—" desde sus REG.
3. Las **citas a §7** en el resto del paper: un grep de `§7`, y cada una se resuelve con la tabla de referencias.
4. El **glosario**, Apéndice B: verificar cada definición contra la v41.7.
5. El **test** `tests/test_version_citada.py`: va en el próximo bloque de textos para Code (ya anotado en `decisiones_en_el_acto.md`).
