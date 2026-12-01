# CKM — Cohesive Knowledge Model

**Status:** research · paper **v47** (1 Dec 2026) · README revised 1 Dec 2026
**Paper:** `docs/opus/PAPER_Landscape_Driven_Device_v47_print_opus.md` (print), `..._v47_borrador_opus.md` (draft) and `..._v47_print_opus.pdf` (PDF). Earlier versions are history, in `docs/opus/_historico/` and in `docs/opus/`.
**Author:** gadanin.delamor (Pablo E. Gadano)
**License:** MIT for the code (`LICENSE`); CC BY 4.0 for the paper and documents (`LICENSE-CC-BY-4.0`)

---

## What CKM is

CKM is an **instrument** for measuring the geometry of a co-occurrence landscape. Given a signed, symmetric weight matrix W over N nodes, it relaxes a Hopfield network from sampled initial states and reports how the state space distributes over the attractors reached.

Its central contribution is **N_eff = 1/Σm_i²**, the inverse Simpson index over basin masses, as a **convergent estimator of landscape diversity**. On a finite state space attractor counts also converge, but only once the smallest basin has been sampled, and **no bound over W controls when that happens**; the error of N_eff is set by the basin masses, and rare basins enter it only as m².

**The numbers, with the conditions they were measured under** (§4.3.1 of the v45 — an earlier version of this README gave the first pair without its conditions, which made it read as the instrument's accuracy at its own defaults):

- Against exact enumeration of all 2²⁰ states in three N = 20 corpora, **under the uniform measure on {−1,+1}^N** and with **100,000 sampled states** (8 Sep 2026, extraction v1): orbit counts err by up to **28 %** (91 % at a budget of 1,000) and N_eff by at most **0.6 %**.
- **Under the instrument's own reference measure** (`sample_s0`), on current corpora and with a single seed: N_eff errs by up to **−21.8 % at its default budget of 200 runs**, and by up to **−7.0 % at 1,000**. Part of that is the estimator's bias, known in closed form; the rest is dispersion across seeds.

The two measures are not interchangeable, and the second is the one the instrument runs on.

What CKM is **not**:

- **It does not extract and does not tokenize.** It measures the W it is given. Whoever produces W declares how (the extraction operators), and every result holds for that W under that declaration.
- **It does not interpret meaning.** It measures dynamics, not content.
- **It does not intervene in the field.** Its regulator (COCO) compresses its *own* representation, `Δ_r_compresiones`; the regulation does not reach `Δ_r_pares` or W (`services/coco.py`). What CKM outputs are metrics, a trace, and that self-regulation.

---

## What this repository holds

The repository hosts more than the instrument: four parts and one bridge, separated by import boundaries ("layers" would imply a stacking order that has not been verified):

| part | files | what it is |
|---|---|---|
| **Producer of W** | `services/corpus_service.py`, `services/node_extractor.py` | Extraction: text → nodes → W. Declared, not part of CKM. |
| **CKM instrument** | `services/landscape_engine.py`, `monitor_service.py`, `coco.py`, `calibrate.py`, `ckm_landscape_config.py`, `w_version.py`, `firma_ckm.py`, `ckm_trust_rule.py`, `cluster_frontier_density.py`, `analytics.py` | Relaxation, basin masses, N_eff, D_ckm, Δ_r, COCO, calibration, configuration, trace. |
| **IAP channel** | `iap_chatroom/channel.py`, `server.py`, `api_routes.py`, `mcp_server.py`, `ui_gradio.py`, `run_store.py`, `startup.py`, `device_manager.py` | A broadcast channel for heterogeneous AI and human devices; MCP is its only interface. |
| **Bridge** | `iap_chatroom/ckm_monitor.py` | The only file in `iap_chatroom/` that imports the instrument: CKM with channel context. |
| **IAP devices** | `iap_chatroom/autonomous_device.py`, `local_criterion.py`, `agent_device_skin.py`, `groq_research_agent.py`, `providers/` | Devices, skins and LLM access. |

**Names.** The paper calls the engine **CKMLandscapeEngine** and the configuration **CKMLandscapeConfig** (§4.2.3 of the v45); in the code they are `services/landscape_engine.py` and `services/ckm_landscape_config.py` (class `CKMlandscapeConfig`). The engine is **one, shared**: Monitor, COCO and `calibrate` relax and sample σ₀ through it, and none has a relaxation of its own — so a difference between their D_ckm comes from the representation each one measures, not from the code that measures it.

Outside the instrument although it lives in `services/`: `gatekeeper_c1.py`, a judge over declared device capabilities (IAID lineage), not over the landscape. `behavior_graph.py` (G) is a proof of concept. It is not a producer of W: it would produce another matrix, W_behavior_graph, with epistemic nodes (potentially related to epistemic states such as admissible, verified, proposed) — another dimension, with its own criteria. It waits for the instrument to mature.

**The boundary already exists in the code:** devices import nothing from `services/`. They see CKM only through MCP (`get_monitor_state`, `get_firma`), and the only thing they hand to the instrument is the text they publish.

### Devices, not agents (working definitions)

These definitions are conceptual, not formal. If they are taken to the paper they must be formalized and cite their sources.

- **AI agent** = `agent_harness(LLM)`: an agentic, multi-turn loop with declared capabilities and configuration. The loop closes when its goal is met.
- **IAP device** = `iap_device_harness(LLM)`: a continuous **ODA** loop (Observe → Decide → Act) with **free will** (it decides when to act: publish, leave, or do nothing), a **local criterion** between O and D that decides whether a turn is worth an LLM-gate call — an optimization, off by default (`None`) —, declared capabilities and configuration. Whether the local criterion belongs to IAP or to the device is open. The ODA loop does not close on a goal.
- **IAP device skin** = `iap_device_skin(AI agent)` = ODA(agentic loop(LLM)): O and A belong to the ODA harness; D and the content belong to the wrapped agent (`agent_device_skin.py`). A local criterion does not apply here: it would filter the call to an agent that already decides with its own loop. The code does not prevent it today (the skin inherits the filter); declared, not changed.
- **IAP** = broadcast channel + the CKM instrument with channel context + configuration. The channel does not require latent transfer or external memories from its devices.

Whether a device is a **Landscape Driven Device** — one whose trajectory is co-determined by field geometry — is a proposed framing, not a property: a device that reads the monitor state in its O phase is a candidate, not verified.

---

## Core quantities

- **W** — symmetric co-occurrence matrix, N×N, in [−1, +1]. Its sign comes from a declared procedure of the producer. Non-co-occurrence is not represented: a pair that never co-occurs and a pair the corpus says nothing about both take 0.
- **Δ** — asymmetric directional dependency matrix (citation or quote direction). **W and Δ are kept strictly separate**: mixing them reduced pattern recovery from 0.78 to 0.02.
- **Δ_r_pares** — pairs a text declared active that relaxation expelled; written only by MonitorService. **Δ_r_compresiones** — COCO's own copy, compressed when COCO fires.
- **c(S)** = mean(W_ij·σ_i·σ_j) over i < j: alignment of a state with W.
- **N_eff** = 1/Σm_i² over basin masses. **D_ckm** = 1 − ln N_eff_t / ln N_eff_0 (`landscape_engine.d_ckm`), computed by **three** instances with different arguments: **D_ckm^Monitor** on W + Δ_r_pares, **D_ckm^COCO** on W + Δ_r_compresiones, and the one inside **calibrate**, on a copy of the candidate W under an artificial deformation toward a "collapse" extreme (200 samples), whose thresholds COCO uses in the next cycle.
- **Calibration** (`services/calibrate.py`) sets COCO's thresholds from the W about to be installed, at each rebuild, **the first W included**. Each threshold carries its provenance: `MEASURED` when it comes from a calibration of its own W, `DECLARED` with its cause when it does not; **a threshold calibrated on another W is never used** (§4.2.1, §6.6). `calibrate` **separates if and only if N_eff(W) > F(N)**, the N_eff of the collapsed end of its own path (§6.5) — which is why it separated in 0 of the 14 W of attempts 2–4 and in every cycle of `serie2_caso1`. When it gives no thresholds, the declared defaults have been **D_CKM_THRESHOLD = 0.2483** and **FRAC_REC_MIN = 0.7076** since 17 Nov 2026 — the central pair of the five calibrations of `serie2_caso1`, measured on the current D_ckm. Until then they were 0.40 / 0.60, set in June 2026 on the deprecated count form, which is what earlier versions of this README reported. Since the same date, when **both** thresholds of a cycle are declared, COCO places them inside the reachable range of its own W instead; and when N_eff_0 ≤ F(N) **nothing is derived** — the fixed value stays and the condition is reported in every evaluation (`below_collapse_floor`). Each evaluation also records where its threshold came from: `calibrate`, `default_por_W` or `valor_de_arranque` (§4.2.1).
- **CKMLandscapeConfig** — the instrument's contract: what is *declared* (`sampling_mode`, `n_runs`, `seed`, `scale`) and what is *measured* per W cycle (`w_version_id`, N, μ_W, β_c). COCO's thresholds are not in it: they belong to calibration. Not every consumer reads the Config's `n_runs`: COCO does; Monitor uses its own parameter and calibrate its own default (partial reading, under verification).

### Static and dynamic W

- **Static W (a snapshot)** has no premises. It has **formulations verified on the snapshot** — determinism of the synchronous dynamics under the tie rule [Goles], hysteresis, k-core reversibility and interior optimal density on W ≥ 0 — and **declarations**: the producer, the reference measure (uniform σ₀), the Config.
- **Dynamic W** (the corpus ingests and W is rebuilt) has one premise: **the field is continuous; what jumps is its measurement.**

---

## Status of the results

What is established and what is not, as of paper draft **v45** (§9.1) and the trace in `docs/opus/decisiones_en_el_acto.md`. The rows below are the v45's; the reference was to the v41 until 27 Nov 2026:

| item | status |
|---|---|
| N_eff over basin masses converges; counts do not | verified against exact enumeration (N = 20, three corpora) |
| Stability of the landscape under extraction parameters | declared as a range: highly sensitive on 7–24 texts |
| Formulations on static W ≥ 0 (hysteresis, k-core, optimal density) | verified on the snapshot |
| Sign of W from opposition markers | a permutation null does not separate the real marking from chance in three corpora |
| Fourforums (IAC 2.0), sign from annotator votes | one test: fewer frustrated triangles than a sign-permutation null (z = −2.06); the instrument is at its ceiling at N = 146 |
| Earlier predictions P2, P5, P6, P7 | withdrawn as predictions; P5–P7 wait for conditions |
| N_eff ≥ 1/(κ² + (1 − κ)²/2), so N_eff ≥ 2 when the self-conjugate mass κ ≤ 2/3 | proved; bound tight; exhaustive search for N ≤ 5 |
| Separation of `calibrate`, exact margin by enumeration | 0 of 14 W in attempts 2–4; 1 of 2 in attempt 5, whose thresholds no COCO used; 0 of 4 in attempt 6 — it separates iff N_eff(W) > F(N) |
| COCO's rule re-applied to the trace of each live run | agrees in every evaluation: 106 of 106 (case 2), 42 of 42 (case 1, where the six compressions are exactly the evaluations in which the rule held), 61 of 61 (case 3) |
| Live IAP series 1 and 2 | tests of the instrument, not findings about the field |

### The live runs of series 2 (§7 of the v45)

Three runs happened after this README was last revised. **They are tests of the instrument, not experiments:** each one tests the instrument as it was on its date, they are not reproducible — there are third-party models deciding inside them — and they are not comparable with one another (§7.4).

| run | date | texts | W cycles | COCO evaluations | compressions | N_eff_0 |
|---|---|---|---|---|---|---|
| `serie2_caso3` | 18 Nov 2026 | 90 | 7 | 61 | 0 | 2.011–2.078, below F(20) = 2.612244 |
| `serie2_caso2` | 17 Nov 2026 | 135 | 11 | 106 | 0 | 1.998–2.061 |
| `serie2_caso1` | 16 Nov 2026 | 71 | 5 | 42 | **6** | 3.5–10.5 |

Each has its REG in `registers/`, and each can be read without rerunning it: the tracking GUI exports a run as a static page (`docs/tasks/TRACKING_serie2_caso1_16nov2026.html` and the two that follow).

**Earlier versions of this README listed P1–P7 as confirmed. That table is withdrawn.** The trace of why is in the paper drafts (`docs/opus/PAPER_*`) and in `registers/`.

---

## Under verification (27 Nov 2026)

**The verification this section used to point at has happened.** It was requested as V1–V6 on 26 Oct (`docs/opus/TEXTO_PARA_CODE_08_REPO_CKM_verificar_bootstrap_umbrales_26oct2026.md`) and reported by Code on 26 Oct (`docs/tasks/BANDEJA_code.md`). What came out of it, and out of the texts that followed, is in `docs/defs/` (the highest-numbered `DEFS_CKM_estado_actual_v*.md` is the current one) and in `docs/opus/decisiones_en_el_acto.md`.

**Closed since, and not reopened without reading what closed it:** the canonical form of D_ckm (over N_eff), COCO as a **regulator** and not a thermostat, and the removal of backward-compatibility scaffolding.

**Closed since this section was last written, with what closed it:**

- **Calibration is no longer "under review" in the sense this section gave it.** §6.5 of the v45 proves that **`calibrate` separates if and only if N_eff(W) > N_eff(W_collapse)**, and under the reference measure that is N_eff(W) > F(N), in closed form. So a calibration that does not separate is the statement N_eff(W) ≤ F(N) — *a property of that W and of the producer that made it, not of the instrument*. The two cases this section used to list are covered by the provenance of each threshold (*Core quantities*): a threshold calibrated on another W is never used, and the first W is calibrated too.
- **Period-2 orbits are not counted as two attractors.** The operative estimator groups by **orbit**, not by terminal state, since 5 Oct 2026: "una órbita de período 2 es una entrada y no dos" (`services/landscape_engine.py`, `count_attractors`). What counted terminal states is `deprecated_count_attractors`, kept with its measurement. The prevalence is no longer unevaluated either: over the 14 calibrated W of series 2, 440 of 562 pairs (78 %) fall in self-conjugate orbits, which the sampling reaches in 13 of 2,800 initial states (§4.2.2). **Earlier versions of this README listed this as open; it was already resolved when they said so.**

**What is still open, as of 27 Nov 2026:**

- **`max_iter = 200`** has no analysis of why 200 suffices, or does not, for a frustrated W (DEFS, §on relaxation). The paper does not treat it.
- **The range in which the per-W default was measured.** The two fractions that place COCO's thresholds inside the reachable range of its own W were measured only for N_eff_0 between 4.1 and 10.5 (§4.2.1), and the code does not check that range before applying them. It has not mattered so far: no live run has applied a per-W default — in `serie2_caso3` the origin of the threshold reads `valor_de_arranque` in all 61 evaluations.
- **Where defaults are declared before a flow runs** (the rule below) is fulfilled in some paths and not all.

**What this README does not claim to settle:** it describes the repository, not the model. Where the two differ, the paper (v45), the current DEFS and the REGs are what hold.

---

## Repository map

```
services/        the instrument, the producer, the gatekeeper (see above)
iap_chatroom/    IAP channel, bridge, devices, skins, providers; tests in iap_chatroom/tests/
tests/           test suite (pytest)
tracking/        tracking GUI: reads the trace a run writes and plots it; a separate process
tools/           measure/ (commands that measure and report nothing else), verify/ (the repo's own
                 verifiers: cited versions, routes in .md, docstrings against code), mecanismo/
experiments/     experiment scripts (e.g. medir_W_fourforums_v8n.py)
registers/       REGs — Class R, written once, not modified
docs/
  opus/          Opus (Cowork) docs: paper drafts, ESTADO, decisiones_en_el_acto, reviews
  tasks/         TASKs and BANDEJA_code.md (Code's reports)
  defs/          DEFS (definitions, versioned) — the highest-numbered file is the current one
  paper/         earlier paper material
process/         frozen conditions and preserved states of runs; not touched
  condiciones_paper_freeze_20261015/ what each result needs to be reproduced
  paso_de_float64_hasta_05nov2026/   the numbers from before ε (§4.1.2), kept dated
  model_properties_front_20261004/   the 4–5 Oct front on the static-model properties (formerly P1P4/)
readme/          THEORY, METODOLOGY, AWARENESS, CONVENTIONS, API_SPEC, EXPERIMENTS, LETTER
```

The fourforums pipelines (v8h–v8n) and the W they build live in a separate repository, `ckmdatasets`. The W reach this repository by hand, anonymized, outside git.

---

## How to run

Code is run in a GitHub Codespace, not on a local machine.

```bash
pip install -e .                       # numpy, scipy, networkx, scikit-learn~=1.9.0, …
python -m pytest tests                 # the suite — in series, not in parallel
./iap_chatroom/correr_caso0.sh --check # checks everything for series 2, case 0, without the live run
./iap_chatroom/correr_caso0.sh         # the live run (~20 min; providers' quotas apply)
python tracking/app.py                 # the tracking GUI, on the trace of a run
python tools/measure/measure_coco_firing_rule.py <state_dir>   # COCO's rule against that trace
```

**The suite, last full run.** 27 Nov 2026, `python -m pytest tests` in a GitHub Codespace
(Python 3.12.1, pytest 9.1.1, numpy 2.4.6, 2 CPUs): **1216 tests collected in 76 files, 1203
passed, 6 skipped, 7 expected failures, 0 failures**, in 83 s. The duration is not a property of
the suite: it goes with those two CPUs. The same numbers are in §6.10 of the v45.

The IAP server exposes FastAPI at `:7860/api/*`, the Gradio UI at `:7860/ui/` and the MCP server at `:7860/mcp`, with **eight** tools — `join_channel`, `send_message`, `get_messages`, `get_monitor_state`, `get_firma`, `leave_channel`, and `get_clock` and `get_clock_log`, which came with the F2 fix — and one **resource**, `iap://canal/mensajes`. This README said six until 9 Nov 2026. The count is `grep -c '@mcp.tool' iap_chatroom/mcp_server.py`, not a number kept by hand.

**A divergence, declared and not resolved here:** §7.1 and §9.2 of the v45 say the MCP server
exposes **six** tools and list six. Measured on 27 Nov 2026, in the working tree and at the commit
the paper cites for that run (`cebe655`), the count is **eight**: the two the paper's list leaves
out are `get_clock` and `get_clock_log`. This README reports the measured count; which number the
paper carries is the paper's to decide.

**`GET /clock` is not read-only.** Asking for the tick is what records it: the channel appends the observed tick to `channel_ticks.jsonl` in the `state_dir`. A tick nobody asked about is not recorded, so the tick log measures the silence *of whoever asked*, not the channel's.

**Data.** The Internet Argument Corpus 2.0 is obtained from https://nlds.engineering.ucsc.edu/iac2/ and is not redistributed. Only aggregates are reported.

---

## Where the evidence is

**The verification drivers of §6.9 of the v45 — the eight, in `experiments/`.** Each measures a property of the instrument against an exact reference. Seven of the eight write a `*_resultado.json` beside themselves; `driver_cpe_rango_neff.py` prints its table instead:

| driver | what it verifies |
|---|---|
| `driver_cpe_rango_neff.py` · `cpe_0e042ac_vs_head.py` | stability of N_eff under seed and extraction parameters |
| `piso_del_colapso.py` | N_eff of the collapsed landscape, F(N), in closed form |
| `simpson_en_las_curvas.py` | the plug-in bias of N_eff and the interval of the margin |
| `margen_exacto_14W.py` | the exact margin of a W, with the exact step and with the code's step |
| `epsilon_del_empate_16W.py` | that ε of the tie rule falls between the rounding error and the smallest exact nonzero field |
| `simetria_neff_dos.py` | the bound N_eff ≥ 1/(κ² + (1 − κ)²/2), and the parity of n_runs |
| `torsion_lo_que_queda_afuera.py` | which pairs enter Δ_r over an orbit |

`driver_cpe_rango_neff.py` writes no JSON: its two recorded outputs are
`experiments/driver_cpe_rango_neff_salida_0e042ac.txt` and `..._salida_HEAD.txt`.
`calibrate_W_mixta.py`, in the same directory, **does not run from the repo**: its input lookup does not include `services/`, where the matrix lives. Declared in its docstring, not fixed.

**The commands that measure and report nothing else — `tools/measure/`.**
`measure_coco_firing_rule.py` re-applies COCO's rule — **imported from the code, not rewritten**
(`tracking/coco_rule.py` calls `COCO._classify_zone` with the thresholds the trace recorded) — to
the trace of any run, evaluation by evaluation, and lists every disagreement. It agrees with the
record in 61 of 61 evaluations of `serie2_caso3`, 106 of 106 of case 2 and 42 of 42 of case 1
(§9.1). `measure_gate_field_line.py` measures the exact line the device gate builds from
`get_monitor_state`. Neither regulates anything.

**The tracking GUI — `tracking/`.** A separate process that only reads the trace a run writes,
during the run or after it, and plots each recorded quantity against the evaluation index. A run
exports as a static page, so it can be read without rerunning it:
`docs/tasks/TRACKING_serie2_caso1_16nov2026.html` and the two that follow.

**The REGs — `registers/`.** Class R: written once, not modified. A closed question is not reopened without reading the REG that closed it.

**The frozen conditions — `process/condiciones_paper_freeze_20261015/`.** What a result needs in order to be reproduced is frozen there, per run. `process/paso_de_float64_hasta_05nov2026/` holds the numbers measured with the tie compared against exact zero, before ε (§4.1.2); they are kept, dated, and not recomputed.

**`process/` is not touched.** The drivers above read from it; two of them write into it (`orbit_analytics.py`, and `exp_monitor_trajectory.py` deletes a relative `storage/` directory **at import time**, which is why `iap_chatroom/tests/` and the loose scripts of `experiments/` are never handed to pytest: they are drivers with module-level code, and importing them runs them.)

---

## How the work is done

- **The CKM TRUST rule** (`registers/REG_regla_ckm_trust_v1.md`; `services/ckm_trust_rule.py`): the field decides with trace; on a tie the trace decides; with no trace, doubt the criterion; on a tie with no trace, a named context criterion decides, as bias.
- **AWARENESS** (`readme/AWARENESS.md`): pause, trace, correction without defense, silence, record of conditions.
- **Measure, don't name:** results are recorded without deciding what they mean; a design that pushes toward an outcome is declared as bias with its objective.
- **Trace:** decisions are recorded as they are taken (`docs/opus/decisiones_en_el_acto.md`); REGs are Class R; code and docstring are read together, and divergences are declared and corrected.
- **Defaults are declared:** a parameter default is never filled in silently by a function argument; it must appear in the trace as a default, with its value and origin, and the declarations must be readable **before** running, by a human or non-human reader. Adopted 26 Oct 2026; not yet fulfilled everywhere — where they are declared before a flow is still open.
- **No product versions:** the only version of the model is the current one; reproducibility is achieved by freezing the minimum a test needs into `process/`.

---

## Open work, declared

**Not technical debt, and not part of the closing.** No claim of the paper depends on any of it (`docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md`, §*Lo que queda afuera, declarado*).

**What is left of text 19** (`docs/opus/TEXTO_PARA_CODE_19_REPO_CKM_IAP_declara_lo_suyo_28oct2026.md`):

- **`iap_chatroom/cases/`** — the directory does not exist yet. The cases of the live series live as `iap_chatroom/tests/test_caso_*.py`, which is **not** a test directory: those files are drivers, with module-level code. Moving them to `cases/` with a `README_cases.md` that states the rule, and updating `correr_caso0.sh`, is pending.
- **A `state_dir` of its own** per case, so a reset of one does not reach another's state.
- **The "amarrete" rule** (delamor, 28 Oct: don't keep burning minutes once there is nothing left to measure) — to be declared in the docstring, with the quote. Not a chosen threshold.
- **One single list of the files of the `state_dir`**, instead of the enumeration repeated in several places. Two copies of it were already found incomplete and corrected (3 of 11 files named).

**What the closing leaves out, on purpose:**

- The comparison against **basin stability / basin entropy**.
- The **double preflight** of the case.
- **Verifying the code against the mathematics in general** (§6.10 of the v45). One such difference was pursued, because a central claim depended on it: the tie rule under float64 (§4.1.2).

**Known and declared, from the docstring sweep of 7–9 Nov 2026** (`docs/REVISION_docstrings_texto28.md`): 229 docstrings read against the code, 60 divergences, one of them in the code and left for a decision. Two of them matter to a reader of this repository: a line citation goes stale silently — in these eight drivers there were **6** citations of the form `file.py:NN`, and **all 6** pointed at something else by the time they were read — and a range taken from the head of a table is not the range.

---

## Preserved conditions

Named and kept open, not technical debt:

- **The representation gap.** How cohesive knowledge is represented beyond hysteresis is undefined.
- **COCO as collective consciousness.** Whether the field can know itself, not as a thermostatic service but as the residue of real contact between devices.
- **trace_ip verifiability.** The inflection in a trace is observable; whether a device recognized it and acted from it is not.
- **Scale.** The working corpora are small, and CKM's effective minimum is undetermined.

---

## Related work

Hopfield (1982) · Hill (1973) · Goles-Chacc et al. (1985) · Menck et al. (2013) · Daza et al. (2016) · Aiyappa, Flammini & Ahn (2024) · Thirumalaiswamy et al. (PNAS 2025) · Abbott et al. (2016), Internet Argument Corpus 2.0 · MCP (Anthropic, 2024). Full references in the paper draft.

---

gadanin.delamor — README revised 27 Nov 2026, against paper draft v45.
