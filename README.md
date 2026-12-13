# MH370 final-descent BFOs: a conditional sensitivity analysis of vertical speed

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25162716.svg)](https://doi.org/10.5281/zenodo.25162716)

Status: version 2 after three rounds of blind clean-room AI referee review: R1 REVISE (3 fatal items, including a 180° error in the 00:11 velocity, fixed and every cell rerun), R2 REVISE (1 fatal wording item, fixed), R3 ACCEPT with three editorial fixes (applied). Reports and a point-by-point response are in referee/. Version 1 results are kept in results_superseded_v1/ for comparison only. Not peer-reviewed.

## Question
The last two Inmarsat messages from MH370 have burst frequency offsets (BFOs) of 182 Hz at 00:19:29 UTC (Log-on Request) and −2 Hz at 00:19:37 (Log-on Acknowledge). What vertical speeds and downward acceleration do they imply? How does the answer depend on the noise model, on the unknown horizontal state on the 7th arc, on which message is treated as reliable, and on the oscillator warm-up after a power interruption?

Every result is conditional on two things:
- **The forward model,** with normal navigation-fed Doppler compensation, i.e. valid ADIRU track and speed.
- **The stated priors.** The probabilities are posterior probabilities under these assumptions, not empirically calibrated frequencies.

The "speed event" tested is vu ≥ −3,000 ft/min. It includes level flight and climb. It says nothing about intent or about what happened after 00:19:37.

## Method
- Forward model built from Ashton et al. 2015 (J. Navigation 68(1), CC BY 3.0), Tables 1 to 9. It reproduces their Table 9 cruise BFOs to within 1.35 Hz (code/test_c1.py) and their final 00:19:29 Request row to 0.19 Hz (code/test_table9.py). Vertical speed enters only the uplink Doppler. The aircraft compensation uses horizontal velocity only.
- BFO is linear in vertical speed, so the likelihood is exact at fixed nuisance. It is integrated on a 100 ft/min grid whose cell edges sit on the prior bounds and on the −3,000 threshold; the integral within a cell is a midpoint rule, so small probabilities are approximate (halving the step moves the W0 value by about 4%). Each warm-up reading uses 100,000 nuisance draws.
- Nuisances:
  - Horizontal state:
    - H-wide: 20 to 40°S, any track, 250 to 520 kt.
    - H-cond: the same, weighted by the 00:11 BTO and BFO.
    - H-path: a post-freeze sensitivity near Ashton's path.
  - Warm-up offset, all assumptions:
    - W0: none.
    - W1: frozen; request 17 to 136 Hz, acknowledge 0 to 6 Hz below.
    - W1c: Holland's three constraints jointly.
    - W2: request accurate, acknowledge 0 to 132 Hz high.
    - W3: request offset ±150 Hz, acknowledge 17 to 130 Hz.
    - W-mix: equal subjective weights.
  - Noise: E-g (Gaussian 4.4 Hz), E-t4 (Student-t, ν = 4, same spread) or E-7 (Gaussian 7 Hz).
- Also reported:
  - request-only, acknowledge-only and prior-only analyses;
  - Bayes factors against the prior odds (prior probabilities 0.22 at one time and 0.048 at both, i.e. odds 9/32 and 81/1600).
- Freeze, amendments and file times: FREEZE.md, FREEZE_AMENDMENTS.md (D1 to D3, P1), TIMELINE.md.

## Results (E-g noise, H-cond, both BFOs; median [central 95%]; ft/min, negative = descending)

| Warm-up reading | 00:19:29 | 00:19:37 | Acceleration (g) | P(speed event) 00:19:29 | 00:19:37 |
|---|---|---|---|---|---|
| W0 none | −4,190 [−4,860, −3,520] | −14,690 [−15,370, −14,020] | −0.68 [−0.73, −0.63] | 1.9e-4 | < 1e-12 |
| W1 frozen | −8,550 [−11,880, −5,220] | −18,880 [−22,230, −15,530] | −0.67 [−0.72, −0.62] | < 1e-12 | < 1e-12 |
| W1c joint constraints | −8,540 [−11,770, −5,360] | −18,870 [−22,080, −15,700] | −0.67 [−0.72, −0.62] | < 1e-12 | < 1e-12 |
| W2 | −4,190 [−4,860, −3,520] | −18,450 [−22,120, −14,780] | −0.92 [−1.16, −0.68] | 1.9e-4 | < 1e-12 |
| W3 | −4,210 [−12,330, +3,960] | −18,860 [−22,040, −15,710] | −0.95 [−1.57, −0.34] | 0.43 | < 1e-12 |
| W-mix | −4,410 [−11,680, +2,630] | −17,610 [−22,040, −14,240] | −0.70 [−1.41, −0.50] | 0.11 | < 1e-12 |

Using neither BFO returns the prior: 0.22 at each time and 0.048 at both. "< 1e-12" in the 00:19:37 column is a floating-point underflow, not a computed value. All 54 both-BFO cells and all 108 single-BFO cells are in results/real_all.json. results/real_table.md shows the 54 both-BFO cells and the 36 H-cond single-BFO cells.

## Which assumption each conclusion rests on
- **Fast descent at 00:19:37** (P ≤ ≈1.46e-7 in every cell that uses the Acknowledge) rests on the −2 Hz Acknowledge alone. It needs a usable datum, normal compensation, and no large negative offset on that message. Discarding that burst removes it.
- **At 00:19:29,** the speed event depends on how the request is treated:
  - Request treated as accurate (W0, W2): strongly disfavoured with E-g noise and the conditioned horizontal prior (1.9e-4); up to ≈0.016 with heavier tails or the wide horizontal prior.
  - Warm-up on the request (W1, W1c): strongly disfavoured.
  - Under W3's assumed request offset: compatible (0.43).
- **At both times,** the answer depends on which BFO is kept. Largest values over the 54 cells for each choice:

  | Data retained | Max P(00:19:37) | Max P(both) | Cell giving max P(both) |
  |---|---|---|---|
  | both | 1.458e-7 | 1.998e-8 | H-cond W3 t4 |
  | Acknowledge only | 1.458e-7 | 3.201e-8 | H-cond W0 t4 |
  | Request only | 0.2195 (prior) | 0.0945 | H-cond W3 t4 |

  - With the Acknowledge used, the joint event is strongly disfavoured in every cell, under the stipulated compensation and offset and noise laws.
  - With the Request alone it is not. P(both) is then P(00:19:29) × 9/41: 4.2e-5 for W0 (H-cond, E-g), 0.0034 for W0 (H-wide, E-7), 0.024 for W-mix, and 0.091 to 0.095 for W3 in all nine cells, which is compatible and above the prior (0.094, BF 2.05, for H-cond E-g).
  - With both BFOs discarded, which is the DSTG book's treatment of the frequencies, the data say nothing and the prior value 0.048 applies.
- **Acceleration of about 0.68 g** downward needs a warm-up offset common to both bursts (W0, W1, W1c). Under W2 and W3 the central value follows the assumed offset law. It is an 8-second mean vertical acceleration, not a load factor.

## Controls
- test_c1: PASS. Forward model against Ashton Tables 3 and 9.
- test_closure (new): PASS. Forward/backward closure of the 00:11 propagation.
- test_table9 (new): PASS. Ashton's last Table 9 row, the 00:19:29 Request: 256.19 Hz against the printed 256.
- C1, Holland replication: PASS. 16/16 table entries exact.
- C2, coverage on planted descents: PASS in the 6 frozen cells at n = 300. The frozen size was 500, cut for machine load.
- C3, planted level flight: PASS. False-positive rate 0.7 to 4.7%, limit 5%.
- Diagnostics (n = 200):
  - Planted glides are recovered as compatible.
  - W0 with t4 truth fitted with E-g covers near nominal; a shared error between the bursts (ρ = 0.5) over-covers the acceleration. Each is one case, not a general conservatism result.
  - **If the truth follows W3 and the analysis uses the equal mixture, the first-burst intervals under-cover badly (36% at the 68% level).** The mixture depends on its weights.
- The coverage controls check the code under its own model. They do not calibrate the hardware.
- v1 also had t4 truth under W1 and planted W1 and W2 glides; these were not rerun in v2.

## Relation to prior work, stated strictly
Replication, with a conditional sensitivity analysis.
- **Already published:**
  - The ATSB's 2 Nov 2016 update gave ≈ 3,800 to 14,200 and 14,600 to 25,000 ft/min, with warm-up drift and the Boeing simulations.
  - Holland (2017) gave 2,900 to 14,800 and 13,800 to 25,300 ft/min, and 0.68 g.
  - The ATSB final report (2017, pp. 99 to 101, as read by the referee) cites DST Group 2,900 to 15,200 and 13,800 to 25,300 ft/min. It rejects a range-extending glide, assuming valid ADIRU inputs.
  - The Independent Group (2014) and Iannello (2017, 2018) reached similar magnitudes.
- **What this adds:**
  - reproducible posteriors with Bayes factors;
  - the request-only, acknowledge-only and neither cases side by side;
  - a joint warm-up law matching Holland's constraints;
  - a coverage check.
- **What it does not add:** new evidence about the hardware.
- **Independent check:** an independent blind analysis by another AI harness (Antigravity), unpublished, read only after these numbers were computed, gives central speeds within about 50 to 230 ft/min and accelerations within 0.02 g of these (RESULT.md).

## Reproduce
    bash code/run_all.sh                                   # full; writes to out/ and compares with results/
    DESCENT_NG=30 DESCENT_ND=20 bash code/run_all.sh       # reduced controls (exact prefix check); real data in full

Needs Python 3 with numpy and scipy. Dependencies are not pinned; the versions used are in results/ENV.txt (Python 3.14.9, NumPy 2.5.5, SciPy 1.18.1), and exact equality is only expected in that environment. All scripts run under python -I. The script refuses to reuse an existing output directory. It exits nonzero if a unit test fails, if a real-data cell is missing or a control file is short, or if the comparison is not exact.

What the comparison checks, and what it does not:
- checked exactly: every real-data cell and the nuisance block of real_all.json; c1.json byte for byte; each control file against the prefix of the shipped rows;
- not compared: controls.json, real_table.md and per-file metadata;
- resumed jobs are not checked against a hash of the code or parameters.

Checked 2026-12-13 from a clean copy with DESCENT_NG=30 and DESCENT_ND=20, in the environment above. The run exited 0 and every check listed as exact passed. Processes were killed externally during the run, and the built-in retries resumed them. Referee R2 repeated the replay independently (smaller control counts, full real data) with the same outcome.

## Files
- FREEZE.md, FREEZE_AMENDMENTS.md, TIMELINE.md: design, departures from it, file times.
- RESULT.md: full result and limits.
- PRIOR_ART.md: sources, with what was read and what was not.
- referee/R1_REFEREE_REPORT.md, referee/R2_REFEREE_REPORT.md, referee/RESPONSE.md: review rounds 1 and 2.
- code/:
  - model.py and test_c1.py, vendored unchanged from the author's parent BTO/BFO project (see LICENSE for the revision);
  - test_table9.py: the final Table 9 row (00:19:29 Request) as a regression test;
  - descent.py (inference), controls.py, real.py, cells_v2.py, analysis scripts;
  - superseded_v1/: the v1 code.
- results/: posteriors, tables, control summaries.
- runs/: per-realisation control rows.
- results_superseded_v1/: v1 outputs, superseded.

## Sources
- Ashton, C. et al. (2015). The Search for MH370. J. Navigation 68(1), 1-22. https://doi.org/10.1017/S037346331400068X
- Holland, I. D. (2017). MH370 Burst Frequency Offset Analysis and Implications on Descent Rate at End-of-Flight. arXiv:1702.02432; IEEE AES Magazine 33(2), 2018.
- Davey, S. et al. (2016). Bayesian Methods in the Search for MH370. SpringerBriefs. https://doi.org/10.1007/978-981-10-0379-0
- ATSB (2016). MH370 – Search and debris examination update, 2 Nov 2016, pp. 8-14.
- ATSB (2017). The Operational Search for MH370, pp. 99-101, https://www.atsb.gov.au/sites/default/files/media/5773565/operational-search-for-mh370_final_3oct2017.pdf (cited from the referees' reading; the author's own download failed).
- ATSB investigation page: https://www.atsb.gov.au/investigations/ae-2014-054

License: CC BY 4.0 for this repository's own work, with third-party terms in LICENSE. Citation: CITATION.cff.
