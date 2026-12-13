# Response to referee R1 (verdict REVISE, 3 FATAL)

Thank you for the careful report and the independent scripts. All three FATAL items are accepted. Each item below says what changed and where.

## FATAL 1: 00:11 velocity direction (accepted; fixed as D3)
- **Fix.** forward() now uses the bearing at the 00:11 point directly. That bearing already points forward in time. v1 added 180°.
- **New test.** code/test_closure.py:
  - forward/backward closure on cardinal and oblique tracks, at two arc positions;
  - the southbound case;
  - a check that the v1 convention is detected as reversed;
  - a check that forward() matches a direct evaluation.
- **Reruns.** Every real-data cell and every control cell was rerun into new directories (results/, runs/). The v1 outputs are kept as results_superseded_v1/ and the v1 code as code/superseded_v1/. No prior was changed.
- **Changed first-burst classification** (results/real_table.md, last table):
  - W0 and W2 with H-cond under E-g: 0.014 (disfavoured) → 1.9e-4 (strongly disfavoured).
  - W0 and W2 with H-path under E-7: 0.0014 → 0.00096.
  - The headline mixture stays compatible (0.12 → 0.11).
- **Agreement with your check.** The corrected numbers match your independent ones: W0 H-cond vu1 −4,190 [−4,860, −3,520] vs your −4,192 [−4,859, −3,527]; P1 1.9e-4 vs your continuous 2.0e-4.
- **Grid.** Cell edges now sit exactly on −35,000, −3,000 and +6,000 ft/min, so the threshold is integrated at the boundary. Control truths are drawn from [−35,000, 6,000]. Step-50 convergence: 1.92e-4 → 1.99e-4.
- **Wording.** "Constant track" in FREEZE.md means a constant great-circle course, which changes local track by up to 0.7° over 127 km (stated in D3).

## FATAL 2: scope of the calibration and glide claims (accepted)
- **Conditional framing.** RESULT.md and README.md open with what every probability is conditional on: the forward model with normal compensation (valid ADIRU inputs, the same assumption as ATSB 2017 n. 29) and the stated priors. They say the coverage controls check code consistency, not hardware calibration.
- **Which BFO is used.** Request-only, acknowledge-only and neither are reported for every noise model, warm-up reading and horizontal prior, with Bayes factors against the prior odds. The prior-only baseline (0.22; 0.048 jointly) is stated. The text now notes that 0.048 falls below the frozen 0.05 line before any data, so the joint threshold rule cannot be read as evidence.
- **Event versus intent.** "Glide" is now the "speed event" vu ≥ −3,000 ft/min. It includes level flight and climb, and it is kept separate from intent and from what happened after 00:19:37.
- **New controls** (n = 200, diagnostic):
  - prior-matched W3 and W-mix;
  - mismatched laws: W1c fitted by W1, W2 by W-mix, W3 by W-mix;
  - shared error, ρ = 0.5.
  - Result: truth W3 fitted with the mixture under-covers the first burst badly (36% at 68%). This is reported in RESULT and README.
- **The −230 Hz sentence** is replaced by your threshold arithmetic: about −190 to −215 Hz before noise. It also now notes that discarding the burst or a compensation change removes the inference without any oscillator offset.

## FATAL 3: attribution of the reliability models (accepted)
- **W1 versus Holland.** The text now separates Holland's three joint constraints from W1's support. W1's acknowledge support is 11 to 136 Hz, which violates his second constraint in about 5% of draws. W1c, a rejection-sampled joint law that respects all three, is added. The frozen W1 is kept. W1 and W1c agree closely (P1 < 1e-12 for both under E-g; acceleration −0.67 g for both).
- **W2, W3 and W-mix** are labelled as assumptions everywhere:
  - Ashton gives no sign or distribution for the final Acknowledge;
  - the 132 Hz compares 18:25:34 with a 18:25:27 prediction;
  - W3's ±150 Hz is invented for sensitivity;
  - the mixture weights are subjective.
- **"Carries no information" removed.** W3's 0.43 is now described as information extracted through its bounded offset. The uninformative case is the dropped-burst analysis, which returns the prior.

## NON-FATAL items
4. **Numerics.**
   - Done: exact threshold integration, grid convergence, bank replicates (seeds 17, 27), a 29 µs BTO sigma at 00:11, and the shared-error diagnostic.
   - Not done, listed as limits: sea-level compensation height (your −0.13 Hz), altitude-history feasibility, timing/turn sensitivity beyond the 29 µs check.
5. **Text and provenance.**
   - Your section (h) corrections are folded into the new numbers.
   - Prior art now includes the ATSB Nov 2016 update (read by the author, pp. 8-14), the ATSB final report pp. 99-101 n. 29, the IG 2014 and Iannello 2017/2018. The last three are marked as cited from your reading: the ATSB final report returned 403 to the author.
   - The 400 ft/min difference between DST Group's 15,200 and Holland's 14,800 is kept.
   - TIMELINE now calls this a self-reported freeze written with the data known, and limits the ordering claim to posterior runs.
   - D2 and P1 are qualified as you described.
6. **Replay and release.**
   - run_all.sh refuses an existing output directory and exits nonzero on test failures, missing or short cells, or an inexact comparison.
   - Writes are atomic. real.py resumes only from its own file. Controls use per-realisation seeds, so a resume is exact.
   - compare.py is exact: every cell plus the nuisance block, c1.json byte for byte, and control row prefixes.
   - Versions are written to ENV.txt.
   - LICENSE now separates this work (CC BY 4.0) from Ashton's CC BY 3.0 transcriptions, the DSTG book's BY-NC terms and Holland's Commonwealth copyright, and documents the vendored files. No source PDFs and nothing from _referee_audit are included.
   - Not done: hash-conditioned resume and a separate software licence. The code stays under CC BY 4.0 for now.

## Control counts
Machine load was about 250 on 18 cores, with processes being killed externally. Gated cells therefore run 300 realisations (frozen: 500) and diagnostic cells 200. The frozen bands are applied unchanged, and 99% binomial bands at the actual n are shown next to them.

# Response to referee R2 (verdict REVISE, 1 FATAL)

Thank you for the second report, the independent inversion and the replay. The FATAL item is accepted. All changes are text, presentation and one regression test, made from the shipped results; no posterior or control was recomputed (D4 in FREEZE_AMENDMENTS.md). The report is in referee/R2_REFEREE_REPORT.md. The audit files it names (_referee_audit/) are not part of this repository.

## FATAL 1: omission conclusion (accepted)
- Removed from README and RESULT: "every cell" for P2 without qualification, "the same pattern", "whenever either BFO is used", the blanket "≤ 4.2e-5" and the blanket "< 1e-12" for acknowledge-only.
- Added your section (h) maxima, recomputed from results/real_all.json with the same values: both 1.458e-7 / 1.998e-8; acknowledge only 1.458e-7 / 3.201e-8; request only 0.2195 / 0.0945.
- The W3 counterexample is stated in both documents: with the Request alone, P(both) = P1 × 9/41 is 0.091 to 0.095 in all nine W3 cells (H-cond E-g 0.094, BF 2.05), 0.024 for W-mix, 4.2e-5 for W0 under H-cond E-g and 0.0034 for W0 under H-wide E-7.
- The surviving conclusion is stated as: strongly disfavoured in every cell that uses the Acknowledge, under the stipulated compensation and offset and noise laws; with neither BFO, the prior.

## NON-FATAL 2: numerical language and table scope
- "Gaussian" now reads E-g where E-7 could be meant.
- real_table.md: the H-cond-only scope (36 of 108 single-burst cells) is stated in the table heading, README and RESULT. All 108 are in real_all.json.
- Boundary alignment and the midpoint rule are separated, with your continuous value (about 4% higher) quoted. The "below 1e-10" error statement is removed.
- Underflow: code/table.py now prints "underflow" for probabilities that underflow to zero and for their floor-generated Bayes factors. real_table.md was regenerated from the unchanged real_all.json, so it differs from the copy you compared byte for byte; real_all.json does not.
- The conservatism claims are limited to the single cases checked (ρ = 0.5; W0 t4 truth).
- The H-path E-7 classification change is attributed to the grid alone and described as a boundary effect.
- ≈ is used for rounded extrema; the residual envelope is now about −197 to −213 Hz; the 29 µs check reads "practically unchanged" with both values.
- D3's 0.7° is qualified with your 0.96° and 136 km.

## NON-FATAL 3: provenance and metadata
- CITATION.cff title: "Conditional inference on MH370 final-descent BFOs: vertical speed at 00:19:29 and 00:19:37".
- "No independent data ... exist" is replaced by a description of the validation data available and their limits.
- The control inventory is qualified in RESULT, README and D3: the v1 t4-under-W1 and planted W1/W2 glide cells were not rerun in v2; "every control cell was rerun" in the R1 response means every v2 cell; "added, not replacing" is reworded; the v2 campaigns started 24 s apart and ran together, so the controls-before-real ordering is not claimed for the revision.
- LICENSE now says that PRIOR_ART.md and the referee reports quote short phrases with attribution, and gives the SHA-256 of the vendored model.py and test_c1.py.
- TIMELINE's final sentence now says that the real values and bounds were known before the freeze.
- FREEZE.md is unchanged.

## NON-FATAL 4: replay guarantees
- README now lists exactly what the comparison checks (all real-data cells and the nuisance block, c1.json byte for byte, control prefixes) and what it does not (controls.json, real_table.md, per-file metadata, hash-conditioned resume). It states that dependencies are not pinned and that exact equality is expected only with Python 3.14.9, NumPy 2.5.5 and SciPy 1.18.1.
- code/test_table9.py adds Ashton's final Table 9 row (00:19:29 Request): 256.187 Hz predicted against 256, inside the 3 Hz gate, and pinned at 256.19 ± 0.05 as a regression value (your independent 256.183). run_all.sh runs it with the other unit tests. test_c1.py is unchanged.

## Added after R2, at the coordinator's request
RESULT.md has a new section comparing these results with an independent blind analysis by another AI harness (Antigravity), unpublished, read after v2 was computed. Central speeds agree within about 50 to 230 ft/min and accelerations within 0.02 g; all its values fall inside this analysis's 95% intervals.

## R3 (VERDICT: ACCEPT, no FATAL)
1. NON-FATAL, Antigravity containment: limited to central estimates; interval endpoints noted as not always contained; independence and blinding described as reported.
2. NON-FATAL, bytecode: code/__pycache__ removed; .gitignore excludes __pycache__ and *.pyc.
3. NON-FATAL, prior odds wording: README now gives the prior probabilities (0.22, 0.048) and the odds (9/32, 81/1600).
