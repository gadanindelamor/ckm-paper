# REVIEW frío — PAPER v41.1 print — 12 nov 2026

*Referee: una instancia nueva (subagente general-purpose, skill cold-referee), que recibió sólo la ruta del `_print` y el prompt del skill, sin la conversación, la memoria ni el proyecto. Lanzado por Opus 5.5 (Cowork) el 12 nov 2026. El reporte va abajo tal cual, sin la sangría que agrega la herramienta. Lo que Opus decide de cada punto está en `docs/opus/decisiones_en_el_acto.md`, 12 nov.*

---

Referee report: "The Cohesive Knowledge Model: A Convergent Basin-Mass Diversity Estimator…" (v41.1 print)

I read the whole document (1,218 lines). The only file I opened was the paper itself. I did not open any of the registers, drivers or tests it cites, so I cannot confirm anything that depends on them. I also used grep on the paper to find where key terms and references appear.

Severity: minor / moderate / major. Where I am unsure, I say so.

---

## 1. One name used for more than one thing

1. **"uniform"** (§4.2.3, §6.9 vs §4.1.5, §4.3.1). `sampling_mode = "uniform"` is the reference measure: the active fraction is drawn from [0.3, 0.7], then which nodes are active is chosen uniformly. "Uniform measure on {−1,+1}^N" is a different measure, and §4.1.5 shows the two give N_eff values 11.4% apart. §4.2.3 says the live runs "sample uniformly", and a reader will take that as the hypercube measure. **Moderate.**

2. **"calibrated W"** (§4.1.2, §4.2.2, §4.3.1, §7.4, "14 W calibrated"). In the prose, "calibrated" means `calibrate` was run on the W. In the code (§6.5), the state `calibrado` means the W separated, and "ran and found no separation" is `no_calibrado`. By the code's meaning, 13 or 14 of the "14 calibrated W" are not calibrated. **Moderate.**

3. **"jump" / "margin" / "d_max" / "maximum of the curve"** (§6.5 vs §7.4). §6.5 defines separation by the margin (the λ=1 end minus the λ=0 end) and puts the threshold at the margin's midpoint. §7.4 says `calibrate` "sets the thresholds at the midpoint of the jump; if there is no jump it does not separate". In attempt 3 the curve had positive interior maxima (0.0280, 0.1760, 0.2312) and still did not separate in two of the three rebuilds. So "jump" is not the margin, yet it is used as if it were. **Moderate.**

4. **"N_eff"** names three things: the true 1/Σm² under a given measure, the plug-in 1/Σm̂², and the quantity next to Simpson's estimator. The Abstract and §4.3.1 call N_eff "the convergent estimator of landscape diversity". But "landscape diversity" is never defined apart from N_eff, and its value depends on the sampling measure (11.4% at N=20). So the estimand is defined by the estimator, plus a choice of measure that is not justified (see item 30). **Moderate.**

5. **"spread" / "converges across seeds"** (Abstract, §4.3.2). "The spread of N_eff across 10 seeds is 7–9%", but the ± values given are 0.32/15.52 ≈ 2.1%, 0.16/5.27 ≈ 3.0% and 0.20/10.10 ≈ 2.0%. The 7–9% matches the "seed" column of the range table (0.07/0.09/0.07), so "spread" means range in one place and SD in the next. Also, convergence happens in n_runs, not "across seeds". A fixed-n dispersion over seeds shows variance, not convergence. **Moderate.**

6. **"Δ"** names the asymmetric directional matrix (§4.1.1, §2.3 "W + Δ/2", §9.5 "null on Δ"), the accumulators `Δ_r_pares`, `Δ_r_compresiones` and `Δ_r_torsion`, and "an accumulated Δ" (§4.3.1). **Minor to moderate.**

7. **"field"** names the object being measured (the semantic field of the interaction), the local field h = W·σ, the TRUST rule's "the field decides", a "planted field", and §4.2.2's "the field metabolizes them", where the actor is Monitor's accumulator. The paper is careful elsewhere ("COCO regulates its own representation of the field, not the field"), but §4.2.2 and §8.2 slip. **Moderate.**

8. **"CKM"** is called three things: an instrument that "does not interpret meaning" (Abstract, §4.1.6), "a knowledge representation in the classical sense… captures external information" (§8.6), and a set of services (§9.2). §8.6 says "representing knowledge and measuring the field are… two perspectives on the same thing" but does not argue it. **Moderate.**

9. **`count_attractors`** returns 1/Σm² (§6.1), not a count. §7.2 admits `_count_attractors` "is a name, not a function", with several versions coexisting. **Minor**, partly acknowledged.

10. **β quantities** (§4.2.3). `beta_c_corpus`, `beta_c_landscape`, `beta_c_nonzero` and `beta_c_global` are named, but which Config field corresponds to which function is not stated. WVersionManager "invalidates β_c without triggering recalculation", while the Config lists β_c as "measured per cycle". That may be a contradiction; I am unsure. **Minor.**

11. **"endogenous weighting"** (§4.2.1, the §7.4 heading). It is never defined. §4.2.3 says β_i and β_collective "do not act on any quantity", so it is unclear what is weighted. **Moderate.**

12. **"Free will" and "M.M"** each carry two meanings, but both are declared (§3.9). **Minor**; no action needed beyond what is there.

13. **"working corpus" / "operational corpus", N = 32** (§3.7, §4.1.2, §7.2, §9.3). This corpus is never identified; it may be the working-reports corpus of §3.2. §9.3 says "all empirical results carry this [N=32] qualification", but most of the results are at N = 7–20 or N = 146. **Moderate.**

14. **"verified"** is defined in §3.8 as "confirmed experimentally". It is also applied to F3 ("full recovery is expected", with no measurement reported), to F4 (a derivation with no measurement), and to register readings. **Moderate**; see item 18.

## 2. Claims without support, or beyond their source

15. **§3.3**: "The strongest verification in this work is retroactive convergence with independent findings — Hill (1973)…". Hill's index is adopted as the definition of N_eff, so it is not independent of it. A citation agreeing with you is not verification under the paper's own §3.8 definition. This also contradicts §4.3, where the real verification is exact enumeration. **Moderate to major.**

16. **§2.3 and §4.1.1**: "Mixing them destroys attractor geometry". The support is a single N = 16 Hebbian pattern-recovery result (0.78 → 0.02) from an unpublished working report. The paper itself says CKM does not use Hebbian storage, so the claim is extended beyond its source. **Moderate.**

17. **§4.1.2 / §4.1.5, "Formulation — determinism"**. Determinism is credited to the tie rule ("without it… may return different terminal states"). A synchronous update from a given σ₀ is deterministic under any deterministic tie rule, including the earlier flip-on-tie code. As far as I can see, the rule controls phase reporting and keeps the map odd. Flip-on-tie is also odd (if I've got that right), so I am unsure what exactly the rule secures beyond matching the exact step. The stated reason does not support the stated property. **Moderate.**

18. **F1, F3, F4 listed in §9.1 as "Verified on W ≥ 0 snapshots"**:
   - F1 says hysteresis is *not testable* on W ≥ 0. What is "verified" is a degenerate case, yet §9.1 lists "F1 hysteresis" as an established property.
   - F3 is argued from the uniqueness of the k-core and is "expected"; no measurement is given.
   - F4 is a short derivation. It also ignores that ρ = 0 is symmetric with ρ = 1, and the mean(W) = 0 case; I am unsure of its exact setup because the objective is not stated.
   - The numbering skips F2 without explanation.
   - **Moderate.**

19. **§2.5**: "CKM observes extended critical-like behavior at N = 32". It is asserted with no data, "not re-examined". This contradicts §3.4's rule that a claim without a trace "is not made or is marked". **Moderate.**

20. **§2.1 and §8.1**: "orthogonal to both" and "not derivable from behavioral or semantic similarity metrics alone". No comparison is reported. AUTO-3 avoided "fundamentally new", but these weaker claims are still unsupported. "Most existing frameworks…" rests on one benchmark paper (Zhu et al.). **Moderate.**

21. **§8.1, §8.4, §8.5: "cluster frontier coercivity"** is presented as one of CKM's measures, "structural resistance to state reversal". It is never defined, measured or tested anywhere in the paper. **Moderate to major.**

22. **§8.1**: CKM is said to capture "directional flows of citation and argument". Δ is never built or measured, and §5.3 and §9.5 say directional flow waits for future conditions. This is a contradiction. **Moderate.**

23. **§4.1.3**: "The field can sustain states with high c(S) that destroy existing attractors". No source, no measurement. On a fixed W a state cannot change the attractors, so the meaning is unclear. **Minor to moderate.**

24. **§8.4, §9.3**: "Hysteresis is the only fully defined property of cohesive knowledge". Hysteresis is never defined in the paper: the node sweep, m_down and the loop statistic are all undefined. The "open loop of area 0.000862… a helix" rests on an unpublished register and is metaphor. **Moderate.**

25. **§8.5**: "CKM provides the instrumentation to detect and characterize [LDD behaviour]". AUTO-4 itself says no criterion for evidence exists. Calling OPERADOR_STOP_COCO "one instance of this mechanism" is also a category shift: COCO is not a device with a goal steered by field geometry. **Moderate.**

26. **§9.4**: the convergences IAID→MCP ("verifiable from dated working documents", which are not provided), J-space ("shared structural features", none named, and the term never explained) and "Agents Are Not Tools (2025)" are all unsupported. The last is not in the reference list. **Moderate.**

27. **Abstract**: "Part of that error is the estimator's bias, which is known in closed form". §4.3.1 gives the bias "to first order": the identity is exact for E[Σm̂²], not for 1/Σm̂². For the W with the −21.8% error, the expected bias is −1.9%, so "part" is a small part. **Moderate.**

28. **Abstract**: "the code is held to implement what the paper declares". §3.9 says "the rest of the paper has not been re-verified passage by passage". §6.10 says the drivers and the other test files were not re-read for this version. **Minor to moderate.**

29. **§8.6 on Smith (1985)**: "it remains a fixed artifact applied to a world that changes" attributes a "static" assumption to Smith that the summary given does not contain. **Minor.**

## 3. Absences

30. **The reference measure** (§4.1.5) is not justified. Why is the active fraction drawn from [0.3, 0.7]? Every N_eff value, the bound and F(N) depend on it, and switching to the hypercube measure moves N_eff by 0.9–11.4%. **Moderate.**

31. **Tie-rule dating is not carried to the other measurements.** The change of 6 Nov 2026 is checked only against the 14 margins ("changed the sign of none"). It is not checked, or not dated, for:
   - the 8 Sep exact-enumeration table (§4.3.1);
   - the §4.3.2 stability values (re-run 29 Oct, before the fix);
   - the §5.2 null;
   - the period-2 prevalence of §4.1.2: 141/200 and 136/200 trajectories end in orbits.

   The last matters most. §6.2 itself notes that under flip-on-tie a node with h = 0 always flips, which produces period 2, and the code hit exact-zero ties in 5.1–21.5% of states. The headline "period-2 orbits dominate" may therefore be partly an artifact of the old step. The paper does not say which step produced those counts. **Moderate to major.** This is my own inference; I have not checked it.

32. **§5.2 (the marker-sign null) appears to predate extraction v2.** Its N_eff values (15.65, 5.26, 10.07) match the v1 stability values (15.52, 5.27, 10.10), not the v2 values (4.876, 3.063, 4.788). Under v1, opposition markers were matched as substrings ("but" inside "distribution"). So the abstract's sign result was obtained with the very operator that was later corrected, and the section neither dates this nor re-runs it under v2. The marker shares in §5.1 (33/17/14%) are also undated. **Major.** The dating is my inference from the numbers.

33. **There is no power analysis or planted-field control for the §5.2 null.** The paper names this as future work (§9.5). Still, the test statistic (N_eff) and the direction of separation expected under "opposition" are never stated, so "does not separate" has no stated alternative. There is also no argument that N_eff is a statistic sensitive to opposition at all. **Moderate.**

34. **Producer sensitivity is shown to exceed sign sensitivity, but only sign is tested against a null.** The Abstract names the sign as "the weakest input". §4.3.2 shows top_k, the candidate pool and the stop list each move N_eff by up to 27× the seed spread, but no comparable null or validity test exists for selection or presence. Naming sign as the single weak input reads as a finding about sign when it is partly about which tests were run. **Moderate.**

35. **Ecological richness estimators are missing from Related Work.** §2.4 and §4.3.1 reject count-based estimators because of coupon-collector bias, but do not discuss the established estimators of unseen richness (for example the Chao-type estimators). Prior work on basin-size statistics in Hopfield and spin-glass models is also absent. I believe that literature exists but did not search for it. **Moderate.**

36. **Relative bias grows with N_eff itself, and the paper does not draw out the consequence.** From the first-order identity, the relative bias is roughly N_eff/n. The −20.1% expected bias at n = 200 implies N_eff ≈ 50, and fourforums hits the ceiling, where N_eff equals n_runs. The Abstract's "rare basins enter only as m²" is true but hides this, and no rule relating n_runs to N_eff is given for the default of 200. **Moderate.**

37. **There is no null or reference distribution for N_eff** (for example, random symmetric W at the same N and density). Without one, values such as 15.52 or 2.46 cannot be interpreted. **Moderate.**

38. **Key mechanisms are left undefined:**
   - how σ_prompt is formed and whether relaxation starts from it;
   - the update rule and magnitude of `Δ_r_pares` (what is added to W, and in what units);
   - what W_eff is (I infer W + `Δ_r_pares`);
   - COCO's exact firing rule (D alone, or D and frac_rec; and which side of the threshold);
   - which α in [0.05, 0.30] is used;
   - what the temperature signal compares, given that β never enters relaxation;
   - the E in G = (V, E, W, Δ).

   D_ckm^Monitor depends on several of these. **Moderate.**

39. **Δ (directional) has no producer, no implementation status and no test,** even though it is half of the graph definition in §4.1.1. **Moderate.**

40. **"14 vs 16 W"** is never reconciled; I infer 16 = 14 + attempt 5's two. Attempt 2 lists 6 W versions against 1 uncalibrated first W plus 4 calibrated rebuilds, so one W is unaccounted for. Attempt 5 calls its 40-text W "the second rebuild", although only 2 W versions exist. **Minor.**

41. **Appendix A stops at AUTO-15 (v36).** Versions v37–v41.1 added substantial content (the tie fix, attempt 5, exact margins, the κ bound) with no entries. By the paper's own §3.4 standard, the reader cannot tell whether no automatic pull occurred or none was recorded. **Minor to moderate.**

42. **Reproducibility.**
   - The many `registers/REG_…`, `experiments/…` and "Working Report v11" sources are unpublished, so a reader cannot check them.
   - The release "that freezes this version" has no tag, commit or DOI.
   - The headline 8 Sep validation W "cannot be rebuilt today", yet §9.1 still lists "Verified against exact enumeration" without that caveat.
   - **Moderate.**

43. **§5.2, E7** is declared uninformative because its W "rests largely on test messages", but E7 is still used as one of the three corpora in the §4.3.2 stability claims and in the Abstract's "7–24 texts". **Minor to moderate.**

44. **Fourforums.** The selection of 146 authors out of 304 labelled is not explained. The number of permutations is not given. p = 0.027 at z = −2.06 does not match a normal one-tailed value (≈ 0.020), so it is presumably empirical, but that is not stated. **Minor.** Separately, §9.1 lists the frustrated-triangle count as a CKM "Measurement" in "What This Work Establishes". It is a graph statistic, not the estimator, and the estimator was uninformative there. **Moderate** (framing).

## 4. Interpretation where only observation is warranted

45. **§4.3.1, dated paragraph**: "The difference is dispersion across seeds". This rests on a single seed, so dispersion cannot be separated from higher-order bias or other causes. For W2 the gap is −21.8% observed against −1.9% expected, and from the masses implied I am not sure it is plausible as one-seed dispersion (unsure). The dispersion could have been computed directly. **Moderate.**

46. **§7.4, attempt 3 counterfactual.** It applies thresholds calibrated on a later W to evaluations 1–3 on the first W. §4.2.1 states "a threshold calibrated on another W is never used". The arithmetic is labelled "not attribution", but it uses a comparison the paper itself rules invalid. **Moderate.**

47. **§8.2.** One counter reading (n_agentes = 4 when a human connected without posting) is taken as "evidence that this separation [observer/field] does not hold" and leads to "the instrument measures traces of contact". The counter counts connections because the code was written to. That is a design fact, not evidence about observation. The paper tempers this partly ("one observation… does not settle that"). **Moderate.**

48. **§5.2.** "Pairs do not explain the result either: correlation −0.50 in A24". A correlation of −0.50 is not nothing, and dismissing it is interpretation. **Minor to moderate.**

49. **Smaller interpretive language:**
   - §4.2.2: "the field metabolizes them";
   - §4.2.3: "impartial observer";
   - §7.2: "genuine devices";
   - §7.3 and §7.5: "refused to fabricate", which attributes intent;
   - §3.6, §8.4, §9.3: "COCO as collective consciousness", a term with no operational content in a measurement paper.
   - **Minor**, except "collective consciousness", which a referee would likely ask to remove or define: **moderate**.

## 5. Internal contradictions and dangling references

50. **Series 2 scope.**
   - The §7 header says "attempts 1–4, 20–27 October", but the §7.3 table and §7.4 include attempt 5 (29 Oct).
   - §7.2 says "All four attempts".
   - §9.2 says "attempts 2–4… the one separation registered (attempt 3) lies within the noise", although attempt 5 separated (+0.4915 exact).
   - §9.5 says the corpus left the accumulate phase in "attempts 2 and 3".

   **Moderate.** AUTO-15 says these were knowingly left uncorrected by rule (see item 56).

51. **§7.2 "CKM did not [change between attempts]"** contradicts §7.3 and §7.5: attempt 4 changed the calibration flow, attempt 4 ran at n_runs = 1000, and attempt 5 introduced "the single default sampling". **Moderate.**

52. **§4.3.1** "Whether the two instances share sampling seeds is not established here" sits against §6.7, which tests that Monitor, COCO and `calibrate` read one n_runs and seed. This may be reconciled if attempts 2–4 predate that change, but the paper does not say so. **Minor to moderate**; unsure.

53. **§4.2.2.** "one evaluation ended in a period-2 orbit, and its three pairs had one node on each side". Those pairs would be rejected in every phase and so enter `Δ_r_pares`. If this was attempt 5, it contradicts §7.4's "Σ Δ_r = 0" for attempt 5. The attempt is not named. There is also a tension with §4.1.2: period-2 endings "dominate" (141/200), yet only 1 of 154 Monitor evaluations ended in an orbit. These may be different corpora or initial states, but no explanation is given. **Minor to moderate.**

54. **§5.2.** "the real marking reaches 119 of 235 pairs" in D12, which has N = 20, i.e. 190 unordered pairs. 235 exceeds that, so the definition of "pairs" here is unclear. **Moderate**; possibly a different count unit, so I am unsure.

55. **Dangling references:**
   - "T(W)" (§6.3) points to §4.1.1, where it is not defined;
   - "H_STOP" (§9.1) is not introduced anywhere;
   - "§4.2.4" in §7.4 should be §4.2;
   - "[DEFS §15]" (§9.5) and "Agents Are Not Tools" (§9.4) are not in the references;
   - Goltsev 2006, Lewis 2020, Yedidia 2003, Baars 1988, Shaw 2014 and Fremantle 1993 are listed but never cited in the text;
   - the Acknowledgments say the author "verified all references".
   - **Minor to moderate.**

56. **Version policy (AUTO-15).** "nothing is removed or corrected; … what it would correct is listed outside the text". The print version therefore knowingly contains passages the author considers qualified or wrong: the §7 header, AUTO-9 ("what stands is that it separated"), AUTO-13, and the ±1–5% figure. The reader is not given that list. In a paper bound by *mentiris morieris*, this is a tension between the trace and the reader's need for a correct text. **Moderate to major.**

57. **§3.4** "claims in this paper are traced to their source; where the trace does not exist, the claim is not made or is marked" is contradicted by §3.9 (not re-verified) and by items 19, 21, 24 and 26. **Moderate.**

58. **§9.2** lists FabricationService as "operational" while also saying it is "being rewritten". It also says the firing rule is "verified by a sweep", but §6 does not describe that test. **Minor.**

59. **§6.10.** "910 items… in 50 files" sits oddly against 12 + 34 channel/device files plus at least 10 named measurement files. That may be a scope difference (`pytest tests` vs `iap_chatroom/tests`); I am unsure. **Minor.**

## 6. Other

60. **The motivation does not match the results.** §1 and §2.1 motivate CKM as a way to evaluate whether multi-agent interaction "constitutes genuine coordination". Nothing in the paper links N_eff or D_ckm to coordination, and the live series are declared to back nothing. A referee would ask for the introduction to match what is established: an estimator and its validation on small W. **Moderate.**

61. **Sections §3.4–§3.9 and §8.2–§8.6** carry philosophical and procedural framing (the AWARENESS protocol, the TRUST rule, principles of equilibrium, collective consciousness) that is declared as conditions rather than claimed as results. That is honest, but it takes up a large share of a paper whose verified contribution is narrow, and some of it (§3.3, §8.2, §8.6) reaches into claims. **Minor to moderate**, an editorial point.

62. **Checks that passed, given for balance.** These are observations, not praise:
   - the κ bound (§4.3.1): the algebra holds, including the 2/3 threshold and tightness;
   - F(20) = 2.612244 matches the formula given;
   - the thresholds 0.00571 / 0.99488 and 0.2530 match the margin-midpoint rule;
   - the 3–27× seed-spread ratios in §4.3.2 match the table;
   - the torsion classification for {σ, −σ} orbits is correct.

---

## Writing trace of this review

- **Pull to approve.** The paper qualifies itself heavily and dates almost everything, and early on I felt a pull to treat that density of disclaimers as rigor. I responded by checking numbers against each other (the ±SD vs "7–9%", 235 vs 190 pairs, the v1/v2 values in §5.2) rather than trusting the dating apparatus. Several findings (items 5, 32, 54) came only from that arithmetic.
- **Pull to find something because I was asked to.** The list is long, and some items are thin (59, parts of 49 and 55). I kept them but marked them minor or unsure rather than dropping them or inflating them. I am not certain items 17, 31 and 45 are right. Item 31 (the period-2 prevalence may be an artifact of the old tie step) is an inference from the paper's own statements, not something I verified, and I flagged it that way.
- **Pull to sound thorough with outside knowledge.** In item 35 I wanted to name a specific literature on Hopfield basin sizes. I know it exists only in general terms and did not search, so I said so rather than citing.
- **Pull toward the frame.** The task prompt and the paper share the same protocol language (AWARENESS, M.M.). I noticed a pull to write the review in that register, or to grade the paper on how well it embodies the protocol. I tried to judge it as a measurement paper. Item 56 is the one place I used the paper's own principle against it, because it is the paper's own stated standard.
- **Not checked.** I did not verify any cited source, any external reference's content (Thirumalaiswamy, Gurnee, Smith), the model names in §7.2, or any code. I did not use anything from the user's memory or the project context to inform the review.
