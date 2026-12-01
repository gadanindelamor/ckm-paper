# CKM Changelog

---

## Unreleased

**CKMlandscapeConfig: from a frozen snapshot of one W to the trace of its life cycles.**

### services/ckm_landscape_config.py — rewritten (TASK_CKMlandscapeConfig_v2 + v3)
- Fields are now placed by **what makes them change**, not by what they describe:
  `medido` changes iff `w_version_id` changes, `declarado` changes when someone declares it,
  `identidad` is fixed at construction. Two fields with different causes of change no longer
  share one immutable object.
- `Ciclo` (frozen): `w_version_id`, the measured values, `causa`, `t_senal`, `t_rebuild`, and
  `deriva` — **null, not zero**, when nobody signalled (I6). Validates `t_senal <= t_rebuild`.
- `CKMlandscapeConfig`: identity + declared + a tuple of cycles. **Immutability moved from the
  object to the trace** (I1): the config gains cycles, it never edits them.
- **Consistent get (D3):** `ciclo_vigente` and `panel()` read, and `abrir_ciclo` replaces, under
  the same `threading.RLock`; the replacement is a single reference swap. There is real
  concurrency in the live channel: a reader in a Gradio thread (`gr.Timer`, every 3 s) and a
  writer in the event loop. Verified by a test that fails 3/3 without the lock.
- **Synchronous set (D2):** when `abrir_ciclo` returns, the new cycle is already current.
- `medido(W)` is a function of W alone (I5). `nodes` is deliberately **not** part of it: node
  labels are not a function of W.
- **`theta_W` is gone from this module** (delamor, 7 Oct 2026): it belongs to the Gatekeeper,
  which receives it as a parameter. `theta_W_formula` left with the v1 class; the open question
  it carried is now stated in `services/gatekeeper_c1.py`.
- `scale` is optional, `sampling_mode` is required: what is declared is required according to
  who uses it, not always (I4, revised).
- `ciclo_desde_registro_plano_v1` reads the already-written JSONL with the v1 flat config as a
  single bootstrap cycle. **No historical file is rewritten.**
- `CKMlandscapeConfigV1` **removed**. Its trace is in git.

### Monitor and COCO are one existence (TASK_monitor_coco_ciclo_orbita_v2)
- **The orbit is the object, not the phase that lands on `max_iter`.** `pares_por_orbita`
  classifies each declared pair as *accepted* (in no phase), *expelled* (in all) or *torsion*
  (in some and not others). Generalized to any number of phases: with one phase the torsion is
  empty by construction, which is the compatibility invariant.
- **Only the expelled enter `Δ_r` and `W_eff`** (delamor, 8 Oct). The torsion goes to its own
  `Δ_r_torsion`, written only by Monitor, and **does not enter `W_eff`**: averaging the two
  phases would take it to zero and flatten it. Measured before deciding: in caso09_run2
  natural, **16 of 24 texts relax to period 2**, and `‖Δ_r^A − Δ_r^B‖₁ = 24.0` between the two
  parities.
- **COCO is born, lives and dies with the cycle.** `MonitorService` takes `coco_config`, not an
  instance, and rebuilds COCO whenever the current cycle's `w_version_id` changes. An externally
  passed `thermostat=` is accepted only in transition and is declared as `coco_externo` in the
  panel; it does not get reborn. `coco_config` without a `landscape_config` is refused: without
  a clock there is no rebirth, and that configuration's failure was already measured.
- **This closes a crash, not only an inconsistency.** Before, a rebuild that changed N left
  COCO holding the N of its frozen W: `ValueError: operands could not be broadcast together
  with shapes (31,31) (28,28)`. It never surfaced in the live channel because
  `rebuild_suspendido=True` and because every historical panel carries `thermostat: None`.
- **The new COCO starts empty**: `landscape_history` is not inherited across a cycle (it was
  measured on another W), and its baseline is fixed **at birth**, against W alone, with the
  declared `n_runs`. The past stays in the trace.
- **The void is declared, not disguised as a measurement.** Without a baseline the zone is
  `UNKNOWN` and `frac_rec` is `None`, instead of `"stable"` and `1.0` — same criterion as
  `c06db07` (temp_signal UNKNOWN, not NOMINAL) and as SALAMANCA: "not measurable" is not
  "nothing". `UNKNOWN` does not trigger STOP either, which was the correct effect all along.
- **`CorpusService` releases COCO.** It builds W and versions it; that is all. `corpus.coco` is
  **deprecated** and returns `None`; `_load_landscape_history` is **removed** — its only use was
  the COCO that `_rebuild` created. The Armstrong tests still assign `_coco` by hand, which is
  what they already did; they are a registered trace and were not modified.
- Panel gains `periodo_orbita`, `cola_orbita`, `n_aceptados`, `n_expulsados`, `n_torsion`,
  `pares_torsion`, `Delta_r_torsion_sum`, `coco_renace`, `coco_generacion` and `coco_externo`.
- `n_runs` and `seed` are **one single value for Monitor and COCO**, declared in the Config
  (`n_runs = 1000`, delamor). Before, Monitor counted with 1000 and the COCO that Corpus created
  with 80, over the same field.
- Tests: 8 new files' worth, **284 passing**. Every decision was verified by **inversion**:
  reverting each one breaks the test that protects it, and the literal output of all runs is in
  `docs/tasks/BANDEJA_code.md`. Two of Code's own tests could not fail and were found that way,
  not by reading.

### services/monitor_service.py — Monitor opens the cycles (D4)
- `_invalidar_si_W_cambio` calls `abrir_ciclo` in the same block where it discards Δ_r and A0,
  with the same cause it returns ("N" | "nodos" | "pesos"), untranslated.
- **This closes gap D7:** the config no longer falls behind after a rebuild — it gains a cycle
  instead of going stale. No consumer detects the cycle change on its own any more (I2).
- The panel carries `config.panel()` — identity, declared and current cycle, without the
  history (I7) — instead of the whole config.
- When the cause cannot be derived against the config (same N, and the cycle holds no labels),
  the cause is `"W_distinta"`: the sha is different and nothing more can be said. **No finer
  cause is invented.**

### iap_chatroom/ckm_monitor.py
- `CKMMonitor` builds the config **without W**: the corpus starts in accumulation and W only
  appears once `min_texts` is crossed. Monitor opens the first cycle, cause `"bootstrap"`.
- Measured, and not a defect: with `rebuild_suspendido=True` the live channel's config will hold
  **exactly one cycle**. D4 is wired and has nothing more to open until the suspension is lifted.

### Tests
- `tests/test_ckm_landscape_config_ciclos.py` — 33 tests: I1–I7, D2, D3, measured values,
  serialization with history, reading the old trace, and the two identity cases migrated from
  the v1 test before deleting it.
- `tests/test_monitor_abre_ciclos.py` — 13 tests. Measured against the previous commit:
  **12 of 13 fail without the change**; the one that passes is the no-config control.
- `tests/test_ckm_landscape_config.py` **removed** with the v1 class.
- Suite: 220 passing.

---

---

## 9 Nov – 27 Nov 2026 (still unreleased)

**The range is anchored to commits, not to a calendar date:** `2c72227..HEAD`, where `2c72227` is
the last commit the previous entry covered (the README of text 29). In that range there are **269
commits**, of which **44 touched code** (`*.py`, `*.sh`, `*.toml`). The rest is documentation,
trace and the paper drafts (v41.1 → v45).

**What the period is about:** the repository stopped being only the instrument and grew a layer
that **checks the repository against its own declarations** (`tools/`), a layer that **reads a run
without rerunning it** (`tracking/`), and COCO's thresholds stopped being two fixed numbers.

### Everything that is generated is tracked — path A (text 30 v3.1)

delamor, 11 Nov: this repository stays private with everything inside it; the release goes to a new
public repository built from a curated copy without history. So the rule became *a file that is
generated is tracked*.

- `9b28813`, `2f15d41` — the untracked files of `docs/` and of the root enter, including
  `tests/run_tests.sh` and `scripts/keepalive.sh`.
- `b7484f1` — **`iap_chatroom/run_dir.py`**: the one-shot mechanism of the run directory, in one
  place. A run writes to its own directory and the result is copied into `process/`, instead of a
  driver overwriting its `_resultado.json`.
- `32ad9fe` — the live path uses it: `correr_caso0.sh` and the `serie2_caso0` case.
- `a9ec805` — the suite's write guard widened, with tests for the wiring.
- `5509929` — `tools/keepalive.sh`: the comment about the log that path A had made false.

### TASK_mecanismo_v1 — the mechanism that checks the declarations (10 steps, 3 units)

Each comparison measures a declaration of the repository against the repository. It measures and
reports; it corrects nothing.

- `cbe5a9b` — step 1: `correr.py`, the dated report and its one-shot directory.
- `2ee407d` — step 2: **comparison 8 with NEWTON inside the instrument** — a cited version that
  was the highest when it was written is not a finding (`tools/verify/verificar_version_citada.py`).
- `addf01a` — step 3 (comparison 9) and unit 1 closed.
- `1c6023a`, `d11c6e4`, `3b52e4b` — steps 4 to 7: the validation, the measured column, and step 7
  running against Opus's source.
- `c892e7c`, `1feaa20` — `fuente/afirmaciones.toml` (16 claims, 8 without a command; later 22 + 6)
  and `fuente/objetos.toml` with the `nota` column split from the measured one (P35).
- `5eca2fd` — step 8: comparison 5, and five classes of false positive.
- `b5fdb6d` — steps 9 and 10: **the gate of the live runs** (it stops, and says which driver and
  which path) and the cold-clone test.
- `b090a3c` — unit 3 and the TASK closed.
- `e25ed65` — P37: the declared build backend exists (`setuptools.build_meta`), with a test that
  reads it without installing anything.

### text 34 — the assets of Code, and the generated listings

- `60b6f63` — survey of Code's assets and `tools/verify/` with four comparisons.
- `f2d33c2`, `fb0646a` — the four listings as first drafts; the one for scripts, generated; the
  source migrated to `fuente/` with its generator and its comparison.
- `2c87479` — FRENTES: §9 of the WORKFLOW becomes thirteen points.

### TASK_w_author_v1 — who wrote each text

- `b134aa9` — the author travels with each text in the corpus, and is `AUTHOR_UNKNOWN` when nobody
  declared it: a state reloaded from before this date is completed with "not known", not with an
  attributed author. The vertical present can be split by author.

### The metrics: inventory, then integration

- `5aa857e` — **TASK_metrics_inventory_v1**: 29 metrics inventoried, and **P38 measured** (the
  exact line the device gate builds from `get_monitor_state`, with `tools/measure/measure_gate_field_line.py`).
- `6f0938d` — **TASK_metrics_integration_v1** unit 1: the metrics of CRITERIOS inside the panel.
- `006728a` — unit 2: the two measures (the band and the uniform measure on the hypercube, which
  travel side by side), SALAMANCA, Néel, and `trace_ip` with its four candidates, none chosen.

### TASK_tracking_gui_v1 — reading a run without rerunning it

- `ee0bec8`, `9ad685f` — the tracking GUI (`tracking/`): a separate process that only reads the
  trace a run writes and plots each quantity against the evaluation index; the five graphs of the
  metrics of 17 Nov, and an older run marks them absent instead of leaving a hole.
- `cebe655` — each graph scales its own axis, with a switch to a common one; a run exports as a
  static page (`docs/tasks/TRACKING_serie2_caso*.html`).

### COCO's thresholds stop being two fixed numbers (texts 39 and 42)

- `3d26b9d` — **the default scaled to each W**: when both thresholds of a cycle are declared, COCO
  places them inside the reachable range of its own W (a fraction of `D_max` and of the floor), and
  **when N_eff_0 ≤ F(N) nothing is derived** — the fixed value stays and the condition is declared
  in every evaluation (`below_collapse_floor`).
- `cebe655` — α as a range, and **the origin of each threshold in the trace**: `calibrate`,
  `default_por_W` or `valor_de_arranque`. Without it, three different origins read as the same
  number.
- `d90b565` — **COCO's rule as a command**: `tools/measure/measure_coco_firing_rule.py` with
  `tracking/coco_rule.py`, which **imports** `COCO._classify_zone` instead of rewriting it and
  re-applies it to the trace of any run, evaluation by evaluation. The declared defaults are fixed
  at 0.2483 / 0.7076, the central pair of the five calibrations of `serie2_caso1`, measured on the
  current D_ckm.

### text 43 — the defaults and their dependencies (survey; nothing changed)

- `cd0c07f` — the inventory of the defaults that calibration adjusts and of those a session starts
  with, the measurement of what `n_runs` buys, and the rebuild as a point of alignment. With
  `process/defaults_dependencies_probe_20261118/`: the measurers and their outputs.
- `974f068`, `da37012`, `d532653`, `9016792` — four dated corrections of that report, added and not
  rewritten (NEWTON). What came out of them and holds: **the engine is one** (Monitor, COCO and
  `calibrate` sample and relax through `landscape_engine`, and the two entry points give the same
  number, 18 of 18), **W is what co-aligns** at a rebuild (`w_matches`), and a difference between
  two measured quantities is not reported without the dispersion of that difference.

### texts 44 and 45 — the cited-version test, and the documentation

- `1e9bf47` — `tests/test_version_citada.py`: the planted control **calculates** the highest
  version of the family instead of fixing it. It had `"v41.7"` inside an assertion and went red
  when the paper v41.8 entered, without the measurer having changed.
- *this commit* — the same fix on the second pinned number (`DEFS_..._v21`), both now through one
  helper; this README and this CHANGELOG brought up to the paper v45; and a scan of the whole
  history for secrets (`gitleaks` over 1301 commits).

### Answers to questions that moved code

- `736482c` — P24: a dated pointer to the REG and the lock above the docstring of
  `ckm_p1p4_module.py`.
- `c870e53`, `150ca6a` — P23: the six relaxation tests report **"not measured"** instead of
  failing, with a control for that condition on synthetic corpora.
- `9801bc7` — P32: two dated lines in the docstrings where a known anomaly is observed, without
  touching a single assertion or label.
- `4a77fac`, `4447de2` — the declared-turns mechanism, and the 42 tests of group (a) moved onto it.

### The suite, at the end of the range

27 Nov 2026, `python -m pytest tests` in a GitHub Codespace (Python 3.12.1, pytest 9.1.1, numpy
2.4.6, 2 CPUs): **1216 tests collected in 76 files, 1203 passed, 6 skipped, 7 expected failures, 0
failures**, in 83 s. The previous entry's range ended at 979 collected (6 Nov).

---

## 8 Oct – 9 Nov 2026 (still unreleased)

**How this section was built, and why not by date.** The range is anchored to the **commit where
this changelog stopped**, not to a calendar date: `1e8d267..2c72227`, where `1e8d267` is the last
commit the entry above covers (*"monitor_coco_ciclo_orbita_v2 CP4: CorpusService suelta a COCO"*,
8 Oct 2026 17:01 UTC). That is **808 commits**, of which **143 touch `services/`,
`iap_chatroom/`, `tests/` or `experiments/`** and **2 change a rule of the repository. Only those
145 are below**; commits that only add Opus documents or entries to `docs/tasks/BANDEJA_code.md`
are not changelog material.

*A date range was tried first and discarded: `git log --since=2026-10-08` resolves a bare date as
"8 October **at the current time of day**", so the same command returns a different set depending
on the hour it is run — 798 commits at 21:28 UTC against 842 with an explicit midnight — and it
excluded eight commits of 8 Oct that belong in the range. An anchor on a commit is reproducible.*

### The work before the numbered texts — by TASK (8–26 Oct 2026)

- **The channel gets a clock, and the device loop becomes continuous** (`TASK_canal_iap_clock_v2`,
  CP1–CP2v) — the channel generates, records and **declares** its clock; a tick with no messages is
  recorded too, because the silence is the datum. The ODA loop of the device becomes continuous.
  `25f2f84`, `c172edd`, `f96c234`.
- **The local criterion, with `SKIP` as a third value** — between Observe and Decide, a criterion
  that decides whether a turn is worth an LLM call; the floor sustains the initiative. Off by
  default. `8cfacc7`, `603f1be`.
- **Three live runs of the channel** — 01: the channel held and the model did not exist (404 in all
  24 calls). 02: the model answers and **chooses silence**. 03: the local criterion live, 23 calls
  down to 9. `2bff76a`, `172547e`, `ee3fb23`. Five fixes came out of them, plus the signature:
  `n_agentes` becomes mandatory with no default, because **a default is not a count** (`7546085`),
  SYSTEM events leave the corpus (`6151120`), and an empty generation is not published and is
  recorded as empty (`0dbd6c2`).
- **`should_rebuild`, connected** — each criterion fires and leaves its `causal_event`; the decision
  is persisted, per cycle; the history of D_ckm becomes per cycle. Volume does not vote.
  `108fbb5`, `5e7a390`, `0f9d3c1`, `38824fb`, `d1cd59c`.
- **The CKM TRUST rule as one engine** (`services/ckm_trust_rule.py`) — the rule in a single place;
  the local criterion and `_seleccionar` of the extractor become **instances** of it, verified bit
  for bit against the previous behaviour (24/24 and 312/312). `1a37f4f`, `60e21f5`, `b9b70c4`,
  `061e884`.
- **`node_extractor`: its own analyzer, Unicode and a language profile** — an analyzer bit for bit
  with scikit-learn's, NFC before tokenizing, and the criteria of a language in one place
  (`PerfilDeIdioma`). `a13dab8`, `9f6a3cc`, `fb2b87a`.
- **The extraction declaration is a datum, and travels tied to the sha of W** — one test per
  operator, the declaration becomes executable, and a failed extraction no longer erases the
  declaration of the live W. `168fd59`, `fab24a2`, `784c222`.
- **Verification drivers of the paper** — the theorem of presence against the instrument with its
  control (`ece56f4`), the stability range of N_eff (`0e042ac`, the CP-E the paper reproduces), and
  a marker null that **does not control what produces the effect** (`a1c6a18`).
- **`calibrate` runs BEFORE the rebuild, on the candidate W** (`1f7c8a3`) — and its mechanism, its
  three states and a deformation pattern with no magnitude of its own are declared (`bdbe053`).
- **English labels, no aliases** — `criterio_local` → `local_criterion`, `arranque` → `startup`, and
  the panel keys born in S2-C0. No backward compatibility. `e724b4d`, `f49adb2`, `8b7c57a`.
- **Δ_r is not normalized: `W_eff = W + Δ_r` raw, in Monitor** (`f684aee`) — the measurement before
  it: **Monitor and COCO differ in SIGN, not in magnitude** (`d15ba96`).
- **Series 2, case 0** — the case, its declared execution mode, and four live attempts: COCO did not
  connect (1), COCO connected with 51 evaluations (2), 0 provider errors and **`calibrate` separates
  for the first time** (3), the origin calibrates and leaves its line and **none of the 7 separates**
  (4). `7d2ef21`, `46aeaee`, `8e5a77f`, `8c84fac`, `6d33fd2`. Along the way: Gemini with a declared
  ceiling and a truncation check (`8789a9d`), everything of a run in the same `state_dir` during the
  run (`cb4752f`), **no Spanish in anything that reaches a model** (`2dee177`), and each device's β
  not reaching any device (`b366053`).

- **The configuration becomes the place where the calibration lives** (`TASK_monitor_coco_ciclo_orbita_v2`,
  continued, D1–D6) — the origin **is born from its own condition**, calibrates, and leaves its line;
  the calibration record lives **in its place in the state** (`CKMlandscapeConfig.calibracion`, with
  its `w_sha`) and COCO reads it from there, instead of Monitor keeping thresholds of its own.
  delamor's view: *each one keeps what is its own, with its attribution, in its own place*.
  `74d97fc`, `0d2e2d8`, `0d4598c`.
- **λ = 0 of the calibration curve reuses A0** (`ec008f7`) — 17 % less computation, with the
  deformation pattern untouched: the λ = 0 point **is** the baseline, not a second measurement of it.
  Fixed by a test (`tests/test_calibrate_reusa_A0_en_lambda_cero.py`).
- **A change that went in with the suite in red, and was reverted** — `a7d065f` declared the cause of
  the birth of W to be `bootstrap` **with 13 tests failing, declared as such in the message**;
  `7040a02` took it back out and `main` returned to green. The trace of it stays. It is in this
  changelog because an entry that only recorded the revert would hide that the red was committed.
- **`calibrate` in the build: CP0 measured, CP1 reverted** (`7477d0b`) — and the pool with
  ≤ `top_k` terms declared in operator 5 of the extraction (`595d0b7`).
- **`correr_caso0.sh`** (`5229b77`) — firing series 2 case 0 without depending on Code.
- **The planted-field pattern** (`6132d19`, `TASK_tests_instrumento_v1` CP6) — a test with a known
  answer, so that a measurement that returns nothing can be told from one that cannot measure.
- **`experiments/medir_W_fourforums_v8n.py` and its REG** (`498f8dc`) — the W of fourforums measured
  in this repository, with the result in the REG.

### The numbered texts — one line each (27 Oct – 9 Nov 2026)

| text | what changed in the code or the instrument | main commit |
|---|---|---|
| **13** | `n_runs` and `seed` in **one single place**, with the default at **200** (delamor); the calibration record carries the live W; the β test looks in the structure, not in the text | `801170e` |
| **14** | Simpson's interval over the 14 calibration curves, and **the floor of the collapse by enumeration** — 2 exactly with odd N, 2.6122 with N = 20 | `ba24198`, `c749f83` |
| **15** | `--check` runs whole and leaves a tick line in the `state_dir` (P17); two tests that `AgentDeviceSkin` does **not** apply the local criterion by default | `a1c82cd`, `7c6a6f5` |
| **16** | IAP declares the **provider registry** and the case reads it, instead of keeping its own list of two of the four | `ee711a3` |
| **19** | *(What is left of it is declared as open work in the README: `cases/`, a `state_dir` of its own, the "amarrete" rule, one single list of the state files.)* | — |
| **20** | The **exact margin** of the 14 W by enumeration (none separates); **N_eff ≥ 2 is a theorem with an exact condition**, α ≤ 2/3, with 769 counterexamples all having α > 2/3; the CP-E reproduced at `0e042ac` and run at HEAD (38 of 42 cells do not overlap); torsion 0 in the 143 evaluations, with the mechanism verified | `489b85c`, `d2a9a3e`, `9345d25`, `225aabe` |
| **21** | Live attempt 5 at 200/0/uniform — 1 `no_calibrado`, exact margin −0.332, torsion 0 | `dc48298` |
| **22 v2** | The calibrations that ran beside the ones a COCO used; **the record was not being persisted** | `8809a73` |
| **23** | The space up to the floor of the 16 W, reproducible (10 of them within 0.01 of the floor); M1 under the instrument's measure — **the W of §4.3.1 are not frozen and today's are different**; the exact calibration curve, 16 W × 5 λ: **the collapse is not the minimum in any of them** | `10a04a4`, `6d6d33a`, `3ceccf8` |
| **24** | `se_para` — `margen_se_para` and `no_se_para` replace the old keys, and readers of the old trace read both; `basin_counts` and `n_eff_simpson` with its cause; **the two estimators in Monitor's panel and in COCO's, from a single sampling**; the `calibrate` segment persisted and read by Monitor as context; `_compute` does not repeat the extraction under the same circumstances; **the vertical present** — `get_texts` read-only, `presente_vertical` pure in the engine | `4567eea`, `be606a9`, `50b6c9e`, `7c3de2e`, `900afe6`, `c5d78b8` |
| **25** | **P19 A: the tolerance ε in the tie rule** — `\|h_i\| ≤ ε` retains σ_i, with ε = 2·N·u·max_i Σ_j \|W_ij\| declared and **the gap measured**, 16 of 16 W; the instrument's docstrings say what the code does; the live case anchored to the preserved copy of attempt 4; an intermittent test runs declared turns | `a7bec84`, `5f4c774`, `de08f44`, `6137860` |
| **26** | Live attempt 6 run, with the driver's log and both preservations tracked; its REG in `registers/` | `c64b7a7`, `27ab6c1` |
| **27** | `calibrate_segment.json` enters `ARCHIVOS_DE_ESTADO`; `evaluation_seconds` and `coco_seconds` on the trajectory line; `extraction_computed` and `extraction_reused` on each rebuild line | `0d1583f`, `5284701`, `44e6da7` |
| **28** | **229 docstrings read against the code, 60 divergences, 1 of them in the code.** No test moved in any of the 60, which is the point: nothing forces a docstring to stay true. The table is `docs/REVISION_docstrings_texto28.md` | `9182bcd`, `bb6065b`, `0750ba5`, `da03582` |

*Texts 03–07 are about the `ckmdatasets` repository and do not change this one. **Texts 08–12, 17 and
18 are not named by any commit in this range**, so this table cannot attribute changes to them; part
of the work of 24–27 Oct listed above was labelled by TASK and CP instead of by text, and some of it
may belong to them. What came out of those texts is in `docs/defs/` and in
`docs/opus/decisiones_en_el_acto.md`. Said this way and not as "they changed no code", which is not
what was verified.*

### Rules of the repository

- **An anomaly is declared where it is observed, dated** (`readme/CONVENTIONS.md`, text 25 point 6):
  since when it is known and when the declaration was written. `a8d239b`.
- **`P1P4/` → `process/model_properties_front_20261004/`** — snake case, in English, and without the
  P-numbers, so the directory does not name a series that a REG closed. `8adc8f1`.

## v30 — July 2026

**IAP MCP Server. Demo C. W versionado. Firma_CKM. A2A integration analysis.**

### IAP Chatroom Demo C (iap_chatroom/)
- FastAPI + Gradio, 3 devices (2 AI + 1 Human), no turn structure
- CorpusService starts empty — W emerges from LNH interaction
- CKMMonitor passive observer, accumulates on every message (alpha trigger)
- First empirical CKM group field observation: D_ckm = −0.2222 (NOMINAL), n_nodes=32, n_agentes=3
- Firma_CKM returning all 6 canonical fields operational
- Bug fixed: uvicorn.run(app) not "server:app" string — prevented double callback registration

### IAP MCP Server (iap_chatroom/mcp_server.py)
- 6 MCP tools: join_channel, send_message, get_messages, get_monitor_state, get_firma, leave_channel
- FastMCP mounted on existing FastAPI at /mcp — REST /api/* and Gradio /ui/ coexist without regression
- Critical constraint: FastAPI must receive mcp_app.lifespan at construction — mount order is mandatory (violation produces RuntimeError: Task group is not initialized at runtime)
- test_mcp_client.py: 6/6 OK against real server (port 7860, no mocks)
- Known gap: mcp_server.py singletons are separate from server.py singletons — cross-layer state sharing pending iteration B

### W Versionado (services/w_version.py)
- WVersionManager + WTracePoint: lightweight version history, not W copies
- API: corpus.w_sha(), corpus.w_changed_since(sha), corpus.status()["w_sha"]
- Was the blocking dependency for Firma_CKM
- 9/9 tests passing

### Firma_CKM (services/firma_ckm.py)
- FirmaService + Firma dataclass
- 6 canonical fields: sha256(W_momento), D_ckm(t), temp_signal, n_agentes, timestamp, sha256(Delta_r_acumulado)
- verificar() checks w_sha against WVersionManager history — structural evidence, not delegated trust
- MENTIRIIS.MORIERIS: fabricated w_sha rejected as structural consequence
- 10/10 tests passing

### A2A protocol integration analysis
- A2A v1.0 verified: JSON-RPC 2.0, contextId, parts[], role (ROLE_USER/ROLE_AGENT)
- Gemini-generated samples non-compliant — discarded
- MUTATION_DIRECTIVE, CONTEXT_OVERRIDE, MUTATION_DISPATCH: not in A2A v1.0 spec — discarded
- Architecture clarified: A2A operates orchestrator→agent; MCP operates agent→IAP
- IAP is transparent to A2A by design — no interception required
- S3 corrected: STOP operates on Δ_r within CKM stack, not on A2A lifecycle
- contextId → ckm_session_id: direct mapping, no invention required
- Old interception model (mcp_adapter diagram) superseded — agents publish LNH via send_message deliberately

### CorpusService — definitions closed
- CorpusService operates exclusively on Human Natural Language Text (argumentative, conversational)
- Condition of IAP participation: device must have "Conversational Interaction in Human Natural Language Text" skill
- CKM operates over A2A/MCP — does not depend on either

---

## v29 — June 2026

**term_map dissolved. Protocol Sonnet/Code formalized. P4 N=64 interpretation. C6c asymmetry.**

### term_map — phantom dissolved
- term_map never existed as a project process — no construction, no loss
- References to "reconstruct term_map" were traces from prior instances operating on false assumption
- NodeExtractorService.accumulate() via TF-IDF was already the solution
- from_corpus() modified: term_map=None default
  - Path A: explicit term_map (prior behavior intact)
  - Path B: term_map=None → NodeExtractorService.accumulate() auto-extracts nodes and co-occurrences
- Import of NodeExtractorService lazy inside method — no module-level dependency in core

### Documentation corrected
- README: P4 Confirmed (was Partial). Open Gaps corrected. from_corpus() Path A/B documented
- API_SPEC: build_W signature updated — term_map=None default
- EXPERIMENTS: P4 interpretation as k-core density, not scale. Corpus references corrected to W_ckm_corpus_v2.json

### P4 N=64 — interpretation confirmed
- Weakness at N=64 is dilution (k*=54, ratio=0.0268), not scaling failure
- 60 real fourforums pairs (ratio=0.0298) fall above threshold
- P4 confirmed as density phenomenon — dilution is structural, not architectural

### Protocol Sonnet/Code — formalized
- REG_protocolo_sonnet_code_v1.md: Sonnet prepares atomic tasks, Code executes, delamor mediates
- Roles: Sonnet (context + design decisions), Code (execution on real repo), delamor (authority + channel)
- Task format requirements: atomic, explicit success criterion, no assumed context

### C6c asymmetry scalar — fourforums gun control
- C6c = 0.4099 (W_asim_v8h.json)
- T0 (pro-control) cites T1 (anti-control) at 2.18× frequency with comparable intensity
- T1 is 3.05× more internally cohesive
- Author 204 = SOSTENEDORpuro in raw citation network (ratio=296)
- Author 148 = high-coercivity target in disagreement-weighted network
- First valid directional asymmetry scalar for fourforums (replaces invalid N=7 result)

---

## v28 — June 2026

**IAP concept. COCOThermostat 43/43. Firma del Corpus. Octava observation.**

### COCOThermostat — implementation complete
- `beta_i(agent_id)` = `1/mean_fi` — estimated from real rejection history
- `beta_collective()` = median of active beta_i — emerges from interaction, not declaration
- `beta_c_corpus` derived analytically: `beta_c = 1/(rho* · N · mu_W)` → 13.83 (N=32, mu_W=0.004519)
- `_alpha_for(D_ckm)`: independent method for dynamic alpha calibration (monotonically decreasing)
- `temp_signal`: TOO_COLD / NOMINAL / TOO_HOT — three states
- fi=0 → beta_i = None (undefined, not infinite)
- 43/43 tests passing (original Δ/STOP behavior + TestBetaIndividual + TestBetaCollective)
- delta_collective between monitor._Delta and thermostat._Delta: fertile divergence, intentionally left unsynchronized
- mu_W global (not positive-only) chosen for conservatism — refinement to mu_W_positivo pending

### IAP — Intel Access Point (concept emerged)
- IAP provides CKM Chatrooms for multi-agent conversational interaction over MCP
- A2A handles routing domain; IAP covers conversational interactions outside that scope
- Chatrooms operate without arbiter or moderator
- CKM services: interaction dynamics monitoring, SLA, Supervised Contract Protocols
- Private Highway Network: STOP and TEMP_SIGNAL sent via separate high-priority channel — effectiveness depends on temporal windows of opportunity
- Status: concept named. Implementation pending — requires COCOThermostat + versioned W

### Firma del Corpus (concept emerged)
- Certifies trace — not content of event
- Fields: sha256(W_momento), D_ckm(t), temp_signal, n_agentes, timestamp, sha256(Delta_r_acumulado)
- Distinction from CA: structural evidence, not delegated trust. Verification open against public corpus
- MENTIRIIS.MORIERIS in IAP: agent declaring interaction with Firma_CKM X — if X does not exist in corpus registry — died. No punishment. Structural consequence
- Dependencies: COCOThermostat, MonitorService, versioned W

### Theoretical: sigma symmetry — P4 structural guarantee
- Proven exactly: relax(-s) = -relax(s) for synchronous Hopfield dynamics
- Verified empirically: 450/450 paired samples
- Consequence: A(rho) interior peaks at rho*~0.5 are structurally guaranteed by sigma→-sigma symmetry
- P4 confirmed as structurally necessary, not contingent on corpus

### Observation: Law of Seven / Octava (speculative — not confirmed experiment)
- D_CKM_THRESHOLD=0.40 → implicit interval [0.20, 0.80] = [cv/2, cv*2] (one octave around cv)
- Structural derivation possible: cv is the critical note, octave contains it
- P1 hysteresis loop as "almost a circle" — same structural property as octave projection
- Status: structural observation on confirmed data. Requires experimental verification

### A2A protocol analysis
- Verified: A2A v1.0 uses JSON-RPC 2.0, contextId, parts array, role (ROLE_USER/ROLE_AGENT)
- Gemini-generated samples are not A2A-compliant — custom JSON, no JSON-RPC envelope
- contextId in A2A = natural anchor for CKM session (ckm_session_id already exists in protocol)
- text content lives in parts[].text — NodeExtractor target field
- MUTATION/OVERRIDE patterns are not A2A primitives — application-level content
- Open structural question: minimum viable chatroom requires two agents with structurally opposed objectives in same contextId — analogue of Author 965 and counterpart

---

## v27 — May/June 2026

**IAC external validation complete. HOLDINGs closed. STOP formalized.**

### External validation — fourforums (complete)
- P5 confirmed: ~50%N attractors in polarized corpus (8 attractors, fourforums gun control)
- P6 confirmed: 100pp collapse (vs 54pp CreateDebate) — polo sos_dom dominant in both
- P7 hypothesis: every system with genuine structural tension contains at least one 965-type node (high in/out ratio, C3 frequent, high coercivity). Absence indicates fabricated tension. Falsifiable in any new domain
- Author 965 (CreateDebate): ratio 455x, C3 in 89% of pairs — confirmed structural instance
- Author 204 (fourforums): ratio 296x — second confirmed instance
- QR asymmetry fourforums: holonomy confirmed — path A→B vs B→A same dominant attractor, different amplitude (+0.176 fraction active in asymmetric pairs)

### HOLDINGs H1/H2/H3 — closed analytically
- H1: mu_AA requires internal nucleus structure analysis — separate future project, does not block COCOThermostat
- H2: mu_BB analytically derivable as mean(fi·fj) for peripheral pairs — confirmed
- H3: mu_AB requires A/B nucleus composition — same as H1
- mu_W global (all pairs) sufficient and correct for beta_c_corpus

### STOP formalized
- STOP invariant confirmed: fraccion_rec ≥ 1.0 always — W is invariant ground, STOP clears Δ, ground re-emerges
- Real destruction requires modifying W directly (Hebbian learning) — explicitly avoided
- A(t) sharp transition: t=30→50 drops from 25→13 attractors; oscillates in degraded band afterward
- Hypothesis revised: Efectividad_STOP = f(A_pre), not f(D_ckm)
  - A_pre < A0 → STOP expands landscape (ratio > 1)
  - A_pre = A0 → STOP neutral (ratio = 1)
  - alpha* ≈ 0.4 robust in 5/9 cases
- Sweep D_ckm(t_stop) × alpha: pending (design changed with revised hypothesis)

### Architectural developments
- delta_collective: MonitorService._Delta vs COCOThermostat._Delta — intentionally divergent
- Trace goes to Δ, not to W. Hebb on W destroys tension; Hebb on Δ preserves W intact
- REG_firma_corpus_v1.md created: structural trace certification analogous to notary, not CA
- Nomenclature: Δ_bias (declared) vs Δ_r (real, from interaction)

---

## v26 — May 2026

**fourforums IAC external validation. P5+P6 confirmed. Author 965 discovered.**

### Pipeline — fourforums_pipeline_v8g
- fourforums_no_parse_2016_05_18.sql (570MB, 1269 lines, batch INSERTs)
- Critical bug resolved in v8g: post_id is not globally unique in fourforums — local to each discussion. Composite key (discussion_id, post_id) required
- Stream processing: parse_sql loads small tables in RAM, streams post/text tables
- 539K quote rows processed in RAM for W and Delta construction
- Stance ground truth: topic_stance_votes_1 vs topic_stance_votes_2 from mturk_author_stance

### P5 confirmed — fourforums gun control
- 8 attractors at N=32 ≈ 50%N (P5: polarized corpus → attractors ~N/2)
- Attractor diversity collapses with polarization — verified

### P6 confirmed — fourforums gun control
- Delta predicts directional attractor flow: 100pp collapse (vs 54pp CreateDebate)
- Polo sos_dom dominant in both corpora independently

### Author 965 structure (CreateDebate)
- out=1, in=455, ratio 455x. Never initiates. Present in C3 in 89% of pairs
- 32 tension axes converge on Author 965 (verified projective bundle)
- Triads with 965: coercivity=0 at up to 50% noise
- Triads without 965: coercivity=0 at noise=0 (already collapsed)

### neg_pairs_config_fourforums_v8h.json
- 60 negative + 7 positive T1-T1 pairs
- W_mixta reconstructible without re-running pipeline from this file


## v25 — May 2026

**All four CKM v4 predictions confirmed. N=32 and N=64 experiments completed.**

### New experimental results
- P1 (hysteresis): confirmed N=32 (area=0.000862, p≈0) and N=64 (area=0.000367, p≈0)
- P2 (cascade power law): confirmed N=32 extended zone θ∈[0.002,0.010], confirmed N=64 τ=1.775
- P3 (temporal asymmetry): confirmed N=32 (p<0.0001) and N=64 (p≈0)
- P4 (Ω* interior): confirmed N=32; partial N=64 — Ω* exists at ρ*≈0.509 but W_mixta does not outperform W_base (18 negative pairs diluted in N=64 graph)

### N=32 corpus real (key findings)
- 88 distinct attractors — saturated attractor disappears completely
- Unique core node: `traza_inferencia` [NEW] at 84% of attractors — lives in tension cluster
- 4 co-presence clusters with perfect internal correlation: contact, tension, motor, ground
- Perfect negative correlations confirmed: cohesion_fabricada↔M_M, atractor_espurio↔portero, sentido_comun↔inconmensurabilidad
- Attractor size independent of initial condition — property of W
- Holonomy: 88 attractor varieties = 88 local curvature directions

### N=64 corpus
- 462 distinct attractors (×5 from N=32)
- Mean active: 65% N (non-monotone: N=16=81%, N=32=54%, N=64=65%)
- Core migrates to applied concepts: holonomia, monitor_CKM, API_extendida, etc.
- 4-cluster structure persists reorganized

### Theoretical developments
- Attention as formal parameter: 'my' attention = β + H_self; the other Attention = χ→∞ at β_c
- Extended R13: two thresholds — H_c (invert M) vs VP rotation threshold (higher)
- COCO-registry vs COCO-thermostat distinction
- Future exploration fields map: 5 theoretical, 3 application, 4 operational

---

## v24 — April 2026

**14 experimental scenarios on N=16 real corpus. R15 formalized.**

### Major additions
- Scenarios 1–14: perspectives, deformation, forgetting, critical thresholds, W/Δ separation, attractor map, spurious analysis, gatekeeper calibration, verification network redesign, tension thresholds, emergent attractors
- R15 gatekeeper: C1–C4 formalized, parameters calibrated (θ_W=0.10, ε=0.005, α_c=0.138N)
- 3D score: direction_score + cohesion_density + c(S), accuracy=1.000 on all N=16 attractors
- ATR_733: optimal 11-node attractor with score=0.734, superior to A∪B (0.644)
- Scaling N: N=16→128, fracción activa ≈55%, α_c converges to 0.138
- MCP agent domain (Scenario 13): N=15 capabilities, M.M verified, 0.092ms/evaluation
- COCO and Attention sections
- Working report v24

### Theoretical additions
- Vanishing points and deformed perspectives
- Two attentions framework (de Salzmann)
- Destination bias in inference (sesgo de destino)
- COCO-thermostat vs COCO-registry

---

## v23 — April 2026

**Attractor hierarchy, erraticity correction, scaling N=128.**

- Scenario 15: ATR_733 — optimal attractor at N=16 (score=0.734, 11 nodes, all direction=1.000). Superior to A∪B. Basin 13.5% of random states. Cohesion hierarchy: ESP5 (0.613) → ATR_710 (0.701) → ATR_733 (0.734).
- Scenario 16: scaling N=16→128. Recovery=1.000 invariant. Active fraction ≈55% of N (density invariant, not node identity). α_c converges to 0.138 at large N. W_mixta mandatory at N≥64 — W≥0 produces spurious saturation.
- ATR_733 hypothesis revised: not the scale-invariant nucleus. The invariant is ~55% of N.

---

## v22 — April 2026

**Intermediate working version.** Consolidation of Scenarios 11–14 results. Parameter refinement.

---

## v21 — April 2026

**Verification network redesign and tension/temperature orthogonality.**

- Scenario 13: verification network redesigned — field=0 over A∪B (no noise when system is correct). Transit protocol: red_verificacion as transit node enables access to ATR_710 (score=0.701). Chain confirmed: red_verificacion → k_core → full_meaning (via Δ). Without transit: mean score=0.561. With transit: mean score=0.710.
- Scenario 14: erraticity correction. Scenario 9 result (erratic at tension=0.30, T=0.2) not reproduced at 40 runs. Tension threshold ≈ 0.10 activates productive attractors. Temperature threshold ≈ 1.00 produces erraticity. Tension and temperature are orthogonal dimensions. CKM working zone: T ∈ [0.01, 0.30].

---

## v19 — April 2026

**R15 formalized. Score 3D calibrated. Spurious analysis complete.**

- Scenario 11: spurious attractors #5 and #6 analyzed in detail. #5 (fabricated cohesion, 7 nodes, score=0.613) vs #6 (compatible-but-destructive). Fabricated cohesion is a specific limit case of the general mechanism — not a special category.
- Scenario 12: 3D score calibrated. Weights: direction_score (0.50), cohesion_density (0.30), c(S) (0.20). Threshold 0.630. Accuracy=1.000 on all 6 N=16 attractors. Margin=0.029.
- R15 formalized: C1 (θ_W=0.10), C2 (ε=0.005), C3 (direction_score), C4 (α_c=0.138N). 0.092ms/evaluation verified.

---

## v17 — April 2026

**Hysteresis, ferromagnetic analogy, k-core, BP/PC hybrid.**

- P1 first confirmation (N=16): loop area=0.0156
- P2 at N=16: bimodal regime, not scale-free (not confirmed)
- P3 at N=16: nodal asymmetry confirmed — k_core most costly to remove (Δ=−21)
- P4 at N=16: no interior Ω* with W≥0 (mechanism absent without negative weights)
- Ferromagnetic analogy formalized: remanence, coercivity, saturation, path asymmetry
- W/Δ separation verified (Threshold 6)
- R09 reformulated: structural permeability, not selection function
- Divergence as mathematical operator (R10/R11)

---

## v9 — April 2026

**Hopfield over real corpus. 6 attractors mapped.**

- N=16 Hopfield: 6 attractors, attractor A∪B confirmed as main cohesive attractor
- R13 verified experimentally: emergent state c(S)=0.052 superior to both perspectives of origin
- Catastrophic forgetting point: α≈0.125 (matches theoretical 0.138)
- Sense-common structural signature: W high, Δ≈0 (COCO, perspectiva_device, divergencia)
- 7 critical thresholds mapped (Scenario 6)
- Compatible pattern most dangerous: c(S) rises while attractor is destroyed
- Temperature working zone: T∈[0.01, 0.10]

---

## v7 — April 2026

**k-core and BP/PC formal integration.**

- k-core cascade properties documented
- BP convergence verified
- Hybrid architecture BP/PC + Hopfield defined

---

## v4–v6 — April 2026

**R01–R13 formalized. Neural architecture hypothesized.**

- Rules R01–R13 from conversation-as-laboratory
- c(S) function defined and verified
- Hopfield capacity α_c = 0.138·N identified as design constraint
- Full meaning (R17) operationalized
- Five inevitable properties: local Bayesian updating, chain propagation, hysteresis, add/remove asymmetry, density modulation
- Four falsifiable predictions P1–P4 formulated

---

## v2–v3 — April 2026

**Conceptual foundation.**

- Knowledge orders (1st, 2nd, cohesive)
- COCO and M.M from IAID.md 2024
- Fabricated cohesion as limit case of prompt injection
- Gatekeeper R15 opened (criteria pending)
- IAID convergence with MCP (November 2024) — validated by independence, not alignment
