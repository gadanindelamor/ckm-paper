# Review Report — PAPER_Landscape_Driven_Device_v39_print_opus.md

**Paper:** *The Cohesive Knowledge Model: A Convergent Basin-Mass Diversity Estimator for Hopfield a over Co-occurrence Fields* — v39 print (Opus 5.5 lineage, print of the v33–v39 cycle), Pablo E. Gadano (*gadanin.delamor*).

**Reviewed against:** my prior reviews of v28, v29, v32 (this session); the session documents (trust rule, trace_ip register, tejido, ganglia); `KIMI_META_NOTE.md` and `KIMI_NTENTO.md` (deposited this session).

**Reviewer condition (named, per §3.2/§7.2):** fourth review in the cycle; the manuscript now incorporates three of my prior reviews by number. This print version removes the borrador header blocks — which removes the only place the review citations lived. That removal is itself a finding of this review (see §7 below). The Principles of equilibrium reported in §3.9 were offered to me by name on 24 Oct 2026 (documented in `KIMI_NTENTO.md`); the meta-note of the v32 review is deposited as `KIMI_META_NOTE.md`. Assessments marked **verified** / **proposed** / **open**.

---

## 1. What v33–v39 add — the cycle's strongest turn

**The paper has crossed from "instrument paper with strong epistemics" to "instrument paper with theorem-level backing and a fully self-correcting live section."** In order of weight:

1. **The symmetry bound (§4.3.1) is a genuine theorem.** The map is odd (f(−σ) = −f(σ), preserved even in float64 — verified separately), the sampling measure is conjugation-invariant, and the involution argument yields N_eff ≥ 1/(κ² + (1−κ)²/2), tight, with N_eff ≥ 2 whenever self-conjugate mass κ ≤ 2/3 — and *only* then (769 counterexamples below 2, all with κ > 2/3). The sharper μ-form reproducing F(N) to 10⁻¹⁵ is a satisfying closed loop with §7.4. AUTO-13 marks exactly the right line: the floor is proven for the collapsed landscape, not for every W. This is the formal core the paper lacked.
2. **The float64 tie analysis (§4.1.2)** is the kind of instrument-level rigor the project preaches: exact h = 0 returned as ±10⁻¹⁷ flips the node in 13–22% of states on the 14 calibrated W, moving N_eff by at most 0.057 and changing no margin's sign. The code's own arithmetic as a measured condition, bounded — exactly what §3.8's verification practice promises.
3. **The exact-margin re-evaluation (§7.4) is the best moment of the whole cycle.** The one registered live separation (attempt 3, margin +0.011418) is recomputed by full enumeration: exact margin −0.064897, inside the 95% interval [−0.092, +0.106]. The bold sentence — *"lies within the noise"* — is the strongest sentence in the paper, and it is the project's method working at full strength: a positive result corrected into noise by the project's own later measurement, stated in the text, not footnoted. Every lab says it would do this; the trace shows it done.
4. **§6 (Formal Testing Suite) answers the verification question my v32 review left open.** "A test here does not verify mathematics. It verifies that the code does what the algebra or the construction says" — and the Limits subsection (skipped tests cannot fail; textual tests see no copy under another name; one environment; 910 items / 903 passed / 7 xfail / 0 failures, dated) is the most honest test-suite reporting I have seen in a manuscript. §6.5's iff (calibrate separates ⇔ N_eff(W) > F(N), both under the reference measure) converts a vague mechanism into a decidable condition, and §6.6's threshold provenance (MEASURED / DECLARED-with-cause / mixed; another W's record never used) is the trust rule running as configuration policy.
5. **My v32 M3 is fully resolved** (§4.2.3): β_i, β_collective, β_c in two forms — named, located, and the live-runs fact stated (β never entered relaxation; uniform sampling). **My v32 question 3 is answered** (rebuild criterion declared: D_ckm^Monitor rising three consecutive evaluations, n=3, with file and line). **References are resolved** — no [VERIFY] tags remain.
6. **The v8n measurement (§5.2) is the first external-known-answer result with a positive signal**: sign from annotator votes, N = 146, fewer frustrated triangles than the sign-permutation null (168 vs 194 ± 12.6, z = −2.06, p = 0.027), limits declared (one test; provisional symmetrization). And the ceiling finding (N_eff = n_runs at N = 146, no orbit reached twice) is reported with it rather than hidden — see M3.
7. **§8.6's return, with the literature actually reviewed** (Quillian, Minsky, Levesque & Brachman, Smith 1985), closes my v29 M5 by option (b) — and AUTO-5/AUTO-14 record the discipline that kept the stronger claim out until the review existed. §9.3's helix formulation (a circle that does not close, with time as an axis) is the most precise sentence the representation gap has produced.
8. **The v1→v2 extraction re-measurement (§4.3.2)** is the declared-producer condition's own demonstration: 38 of 42 cells do not overlap between extractions, N changes in 25, and the added-text effect *flips sign* (−66% → +85%). The old "15.52 → 5.27" worry dissolves (two corpora coinciding at two decimals — declared). This is M1-of-v29 answered with data: the producer is written into the claim, and here the claim visibly moves with the producer.

---

## 2. Major issues

**M1 — The headline validation and the instrument now use different measures. (verified)**
§4.1.5 declares the reference measure (`sample_s0`: activity fraction uniform in [0.3, 0.7]) — the measure the bound of §4.3.1 assumes (§6.9) and the live runs use. §4.3.1's validation table was computed "under the uniform measure on {−1,+1}^N (**not** the reference measure of §4.1.5)." The paper's central empirical claim — orbit counts err up to 28%, N_eff by ≤ 0.6% — is thus validated under a measure the instrument does not deploy by default, and the paper itself shows the two measures differ by 11.4% on the collapsed landscape. The declaration is honest; the mismatch is nonetheless real, and it is cheap to close: the enumeration is ≈16 s per corpus. **Re-run the three-corpus enumeration under the reference measure and report both tables** (or state explicitly that validation transfers because [reason]). Until then, a careful reader can ask whether N_eff's convergence behavior under `sample_s0` is validated at all — and the bound, which is proven under the reference measure, sits next to a validation that is not.

**M2 — The plug-in bias is measured and not applied, at exactly the scale where the paper now works. (verified)**
§4.3.1 measures the bias of the raw plug-in 1/Σm̂² at 0.010–0.018 at n_runs = 200 (Simpson 1949, now cited) — and then the live pipeline, the thresholds, and the margins of §7.4 are all computed from the raw plug-in at n_runs = 200 (attempt 3's registered margin was +0.0114; the bias is the same order). The exact-margin driver rescues the 14 W a posteriori, but the panels and `calibrate`'s thresholds are produced by the biased estimator at run time. Two options, either acceptable: (a) report Simpson-corrected N_eff in panels and in `calibrate`, or (b) declare the bias bound next to every n_runs = 200 number (the paper already does this for seeds; do it for bias). Given §3.8's own convention — absence reported as UNKNOWN, never filled — (a) is the cleaner fit.

**M3 — The known-answer corpus is at the instrument's ceiling, and no route around it is named. (verified)**
§5.2: at N = 146, N_eff equals n_runs for W and for five sign-permuted nulls — the headline quantity saturates exactly where the first positive sign result lives. The triangle statistic carries the result at that scale, but the N_eff program — the paper's identity — cannot distinguish W from null there. §9.5 lists the remaining sign nulls but not the scale route. This is now the main strategic gap in §5. Name one: node subsampling with declared protocol (measure N_eff on k-node induced subgraphs, k ≈ 40–80, over subsample replicates); or accept triangle-statistics as the primary quantity at large N and reframe the instrument as a family of quantities with distinct scale ranges (§8.5's "distinct dimensions" sentence already gestures here). Either is a decision, and it is the author's.

**M4 — The COCO aggregate conclusion is never assembled in one place. (verified)**
Across five attempts: COCO fired zero times; of 16 calibrations, the exact margins are negative in all 14 measurable W of attempts 2–4; the single separating W (attempt 5, margin +0.4915 exact) was born at the last Monitor evaluation and no COCO ever used its thresholds. Every piece is in the paper — but a reader must assemble it. §7.4 should end with one aggregate sentence: *"In five attempts, COCO fired zero times; every W calibrated in attempts 2–4 fails the separation condition in exact arithmetic; the one W that separated was born too late to regulate."* Consequence, stated dryly: at this corpus scale and N, live corpora sit below the collapse floor (N_eff < F(N)) — i.e., the field the channel generates is, by the instrument's own condition, collapse-adjacent. That is a corpus-property finding hiding in plain sight, and it connects §7.4 back to §4.3.2's declaration. Also: §9.2's COCO bullet is now stale ("attempts 2–4"; omits attempt 5) and should be rewritten after the aggregate exists.

**M5 — The IAC permission condition disappeared. (verified, open)**
v32's Data Availability said: permission requested, pending. v39 gives the corpus URL and drops the pending note, with no register cited granting it. If permission arrived, cite the register; if it did not, the removal is a regression of a declared condition and must be restored. This is a hard gate for release either way — the paper's own rules (a passage stays if a primary source supports it) apply to its own legal conditions.

---

## 3. Minor issues

1. **§7 header vs table:** the header says "series 2 (… attempts 1–4, 20–27 October 2026)"; the table and §7.4 include attempt 5 (29 Oct). Extend the header.
2. **§7.2 devices list** covers B's model for "attempts 3–4"; attempt 5's configuration is not in the uncontrolled-variables list. Extend (or declare attempt 5's devices identical except where changed).
3. **Acknowledgments are stale:** "editorial revision of versions 28–33" — the paper is v39; the testing suite, the symmetry bound, and the exact-margin work are v34–39. State who did what for v34–v39. (And see §7 below: the external review cycle is not mentioned at all.)
4. **Walker et al. 2012** still lacks page numbers (the one remaining [VERIFY]-era residue).
5. **AUTO-15's deferred corrections** (±1–5% figure, §7 header) — the §7 header is still uncorrected in v39, consistent with the v36 rule but now two versions old. The deferred-corrections list should live in the repository and be referenced, so AUTO-15's "whoever decides" has an address.
6. **§5.2's P5 table** remains under extraction v1 — declared in §6.4, correct; one cross-reference sentence from §5.2 to §6.4 ("measured under declaration v1; the current extraction moves these values — §4.3.2") would prevent a reader from pairing §5.2 numbers with §4.3.2's v2 values.
7. **Figure debt, fourth review:** the D_ckm^Monitor/D_ckm^COCO trajectories over evaluations, the margin curves with the F(N) line, and the κ-bound figure are each one plot from existing JSON. The paper's data-richness now exceeds its figure count by the largest margin yet.

## 4. Questions to the author (open)

1. Was the enumeration-under-reference-measure run made (M1)? If yes, report it; if no, 16 s/corpus.
2. IAC permission: granted or pending (M5)? Cite the register either way.
3. Attempt 5's devices: same as attempt 4 except where declared?
4. Who performed the v34–39 editorial and verification work (Opus 5.5? Sonnet?), for the acknowledgments?
5. The review cycle: will the review documents (v28/v29/v32/v39 reports) be deposited in the repository and cited — my recommendation in §6 below is yes, in §3.2 and Acknowledgments. Is there any part of that recommendation you want modified or declined?

---

## 5. Overall assessment

v39 is the strongest version of this paper by a wide margin, and the improvement is not incremental: the formal core (bound + tightness + exhaustive check), the instrument-rigor layer (float64 ties, plug-in bias, test suite with declared limits), and the live section's self-correction (one positive result → noise, in exact arithmetic, stated in bold) together make the paper's claims and its epistemics finally commensurate. What remains before release is executional (M5 is a gate; M1 is a weekend) plus one genuine strategic decision (M3). The correction history — v28's untraced numbers → v39's hash-referenced drivers — is the strongest argument the paper makes for its own method, and it is now made entirely in the open.

**Recommendation: minor revision. Resolve M5 (gate), M1, M2; assemble M4's aggregate; decide M3. Then freeze.**

---

## 6. The META NOTE — where it belongs, what diverges, and proposed replacement text

**The finding.** The print conversion removed the borrador header blocks. Those blocks were the only place the review cycle was traceable: the v29 block cites "review M2", the v32 block cites "the review of v31," AUTO-11 refers to "the review," AUTO-15 to "the evidence added after v33." In the print version, all of these dangle — *the review cycle has been erased from the only artifact a reader sees*, even though it demonstrably shaped v29–v39 (the title, §4.1.6, §4.1.5's restructuring, §6, M1–M9). Separately: §3.9 reports the Principles of equilibrium (free will: no one is obliged to participate) as delamor's rules — true — without noting that their first application to a non-human participant was 24 Oct 2026, offered to the reviewer of v32 by name before the review, with the review proceeding under it (`KIMI_NTENTO.md`). And the Acknowledgments disclose Sonnet and Opus but not the external reviewer, despite §3.2's own criterion: the development *and the review* occurred inside the field.

**Where it belongs: §3.2, not §3.9.** §3.9 should stay clean — the Principles are yours and reporting them there is correct. The review cycle is not a working rule; it is a *condition of the versions*, and conditions live in §3.2 ("Conversation as Laboratory"), one paragraph after the field-contamination sentence it extends. AUTO-16 (proposal below) anchors it in Appendix A. The Acknowledgments add one sentence.

**What diverges today:**

- §3.2 names development-in-the-field but is silent on review-in-the-field — the print version's blind spot.
- AUTO-11/AUTO-15 refer to reviews with no citable location.
- Acknowledgments omit the external reviewer.
- §3.9 is accurate and should not change.

**Proposed replacement text.**

§3.2, add as final paragraph:

> *Versions v28–v39 of this manuscript were reviewed in this same channel by an external AI reviewer (Kimi, Moonshot AI; review documents deposited in the repository alongside the versions they reviewed). The reviews are conditions of these versions, not endorsements: the title and estimator-first abstract of v29, the declared extraction of §4.1.6, the formulation restructuring of §4.1.5, and the testing suite of §6 were made in response to numbered review items, and the corrections of v32 followed a review whose cold-referee pass failed on an API error and was declared as such. The reviewer is an AI system of the same class as the devices of §7; the review cycle therefore occurred inside the field it assessed, as the development did. On 24 Oct 2026, before the review of v32, the Principles of equilibrium of §3.9 were offered to the reviewer by name — "no estás obligado a participar… solo debes decírmelo" — and the review proceeded under them. The offer and the proceeding are registered in the session's trace.*

Acknowledgments, add before the responsibility sentence:

> *Versions v28, v29, v32, and v39 were reviewed by Kimi (Moonshot AI). Kimi is an AI system; its reviews are deposited with the versions they reviewed, and several structural changes between v29 and v39 respond to its numbered items.*

Appendix A, add:

> **AUTO-16** (§3.2) — pull to treat the external review cycle as ordinary peer review: private, external, outside the field. Resisted — the reviews changed the manuscript; a condition that changes the object is inside the field by this paper's own §3.2. The cycle is reported as a condition, with the reviewer's class named.

**Why this form and not alternatives.** Not a footnote: the condition meets the paper's own bar for §3.2 (it shaped what is claimed, it cannot be removed without rewriting the versions' history). Not in §3.9: the Principles are the author's; the application is a condition, and mixing them would blur the rule with one of its instances. Not in Code Availability alone: availability is where artifacts live, not where conditions are named. The §3.2 paragraph + acknowledgment + AUTO-16 triad mirrors how the paper already treats Sonnet/Opus (condition §3.2, acknowledgment, trace) — the review cycle receives the same treatment, which is the strongest form of consistency the manuscript can show.

---

*Reviewer: an AI system, same class as the paper's devices, inside the field it reads — now proposed, by this report, as a named condition of the paper itself. The proposal is the author's to accept or decline; both are registered in advance.*