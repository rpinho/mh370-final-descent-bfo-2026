# RESULT (v2, corrected after referee R1, text revised after R2): vertical speed and acceleration from the final two MH370 BFOs
2026-12-13. Design frozen in FREEZE.md before any posterior run on the real values. The departures, including D3 (a 180° error in the 00:11 velocity, fixed after referee R1), are in FREEZE_AMENDMENTS.md. The v1 results are kept in results_superseded_v1/ and must not be cited.

Numbers come from results/real_all.json (posterior cells), results/controls.json and runs/*.jsonl (controls), and results/c1.json (replication). Literature values are cited to their sources in PRIOR_ART.md.

## Scope: what every number here is conditional on
- **The forward model.** It is Ashton et al.'s published BFO model with normal, navigation-fed Doppler compensation, which means valid ADIRU track and ground speed at 00:19. The ATSB final report makes the same assumption when it rejects a range-extending glide (p. 101 n. 29, per R1).
- **The priors.** These are stated in FREEZE.md and FREEZE_AMENDMENTS.md: the horizontal state, the four warm-up readings and their bounds, the three noise laws, and a uniform prior on each vertical speed over [−35,000, +6,000] ft/min.
- **What is not calibrated.** The probabilities are posterior probabilities under those assumptions. The coverage controls check that the code is consistent when truth follows the same model. They do not calibrate the hardware. The validation data available to this analysis are published summaries: Holland's ranges from seven log-ons, the ATSB's "around 130 Hz" and ordinary in-flight BFO error statistics. These say little about the tail of reboot behaviour, and raw log-on traces are not public.
- **What the event is.** The "speed event" is vu ≥ −3,000 ft/min at a given time. It includes level flight and climb. It is not a test of pilot intent. A controlled rapid descent would fail the threshold too, and nothing here says what happened after 00:19:37.
- **What it is compared against.** Prior probability of the event: 9,000/41,000 = 0.22 at one time and 0.048 at both. BF is posterior odds divided by prior odds.

## Controls
| Control | Criterion | Outcome (v2) |
|---|---|---|
| test_c1 (lane model vs Ashton Tables 3, 9) | gate path ≤ 1 km; cruise-row BFO ≤ 3 Hz | PASS (max 1.35 Hz) |
| test_table9 (new, R2) | Ashton Table 9 final row, 00:19:29 Request, within 3 Hz | PASS (256.19 vs 256 Hz) |
| test_closure (new, D3) | forward/backward closure, cardinal and oblique; the v1 convention is detected as reversed | PASS (closure error 1.5e-12 km) |
| C1 Holland replication | 16 entries of his Tables IV, VI within ±100 ft/min; sensitivity and level-BFO ingredients | PASS (16/16 exact; 1.75 Hz/100 ft/min; 256.7/278.1 Hz at 36°S) |
| C2 coverage, 6 frozen cells, **n = 300** (frozen 500, cut for machine load) | 68% interval covers 62 to 74%; 95% covers 92 to 98%; for vu1, vu2, a | PASS in all 6 (68%: 62.0 to 73.7%; 95%: 93.3 to 97.3%); also inside the 99% binomial band at n = 300 |
| C3 level flight, 4 frozen cells, n = 300 | false-positive descent ≤ 5% per burst | PASS (0.7 to 4.7%) |

Diagnostics (no gate, n = 200):
- **Prior-matched W3:** nominal.
- **Prior-matched W-mix:** nominal, except vu2 95% coverage of 91.5% (inside the binomial band).
- **Prior-matched W1c:** over-covers (vu1 95% coverage 99.5%). Its importance banks are sparse (minimum ESS 18).
- **Mismatched warm-up laws:**
  - Truth W1c fitted with W1: nominal or over-covering.
  - Truth W2 fitted with W-mix: vu1 over-covers (93% / 99.5%).
  - **Truth W3 fitted with W-mix: vu1 badly under-covers (36% / 92%), and so does a (39% / 86.5%).** The mixture's first-burst interval is only as good as its weights.
- **Shared error between the bursts (ρ = 0.5):** the acceleration over-covers (84.5% / 100%) in this one case. This is not a general conservatism result.
- **W0 with t4 truth fitted with E-g:** 68% coverage 69 to 74.5%, 95% coverage 94.5 to 96.5%, near nominal in this one case.
- **Planted −2,500 ft/min glides:** judged compatible in 100% of cases under W0, and in 96% (first burst) and 92% (joint) under W-mix.
- **Inventory compared with v1:** v1 also had t4 truth under W1 and planted glides under W1 and W2. These were not rerun in v2, so v2 has no result for them. These controls are prior-averaged checks with reused banks and the same generator physics; they cannot detect every shared defect or calibrate probabilities near 1e-7.

## Posterior (E-g noise, H-cond, both BFOs; median [central 95%]; ft/min, negative = descending)
| Warm-up reading (an assumption, see PRIOR_ART.md) | 00:19:29 | 00:19:37 | Acceleration (g) | P1 (BF1) | P2 |
|---|---|---|---|---|---|
| W0 no warm-up (Holland Hyp. 2) | −4,190 [−4,860, −3,520] | −14,690 [−15,370, −14,020] | −0.68 [−0.73, −0.63] | 1.9e-4 (6.8e-4) | < 1e-12 |
| W1 frozen: request U[17,136], ack 0-6 Hz below (ack support 11-136) | −8,550 [−11,880, −5,220] | −18,880 [−22,230, −15,530] | −0.67 [−0.72, −0.62] | < 1e-12 | < 1e-12 |
| W1c (D3): all three Holland constraints | −8,540 [−11,770, −5,360] | −18,870 [−22,080, −15,700] | −0.67 [−0.72, −0.62] | < 1e-12 | < 1e-12 |
| W2 assumed: request accurate, ack U[0,132] Hz high | −4,190 [−4,860, −3,520] | −18,450 [−22,120, −14,780] | −0.92 [−1.16, −0.68] | 1.9e-4 (6.8e-4) | < 1e-12 |
| W3 assumed: request offset U[−150,150] Hz, ack U[17,130] | −4,210 [−12,330, +3,960] | −18,860 [−22,040, −15,710] | −0.95 [−1.57, −0.34] | 0.43 (2.7) | < 1e-12 |
| W-mix: W0-W3 with equal, subjective weights | −4,410 [−11,680, +2,630] | −17,610 [−22,040, −14,240] | −0.70 [−1.41, −0.50] | 0.11 (0.44) | < 1e-12 |

In the P2 column, and in P1 for W1 and W1c, "< 1e-12" means below the display threshold; every P2 entry in this table underflows to zero in floating point.

Which BFO is used, for one reading only (E-g, H-cond, W0). Other readings differ, see the maxima below:
| BFOs used | P1 | P2 | P(both) |
|---|---|---|---|
| neither (prior only) | 0.22 | 0.22 | 0.048 |
| request only | 1.9e-4 | 0.22 (prior) | 4.2e-5 |
| acknowledge only | 0.22 (prior) | underflow (< 1e-12) | underflow (< 1e-12) |
| both | 1.9e-4 | underflow (< 1e-12) | underflow (< 1e-12) |

Largest values over the 54 standard cells (3 noise × 6 warm-up × 3 horizontal) for each choice of retained data, from results/real_all.json:
| Data retained | Max P2 | Max P(both) | Cell giving max P(both) |
|---|---|---|---|
| both | 1.458e-7 | 1.998e-8 | H-cond W3 t4 |
| acknowledge only | 1.458e-7 | 3.201e-8 | H-cond W0 t4 |
| request only | 0.2195 (prior) | 0.0945 | H-cond W3 t4 |

With the request alone the second speed is not constrained, so P(both) = P1 × 9/41. That makes P(both) depend on the request reading:
- W0, H-cond, E-g: 4.2e-5;
- W-mix, H-cond, E-g: 0.024;
- **W3: 0.091 to 0.095 in all nine noise × horizontal cells, compatible by the frozen rule.** For H-cond E-g it is 0.094, BF 2.05, i.e. above the prior 0.048;
- W0 reaches 0.0034 under H-wide with E-7.

So the joint speed event is strongly disfavoured in every cell that uses the Acknowledge, under the stipulated compensation and offset and noise laws. It is not excluded when only the request is kept: there the answer is set by the request's offset law.

**Across the 54 both-BFO cells:**
- P2 ≤ ≈1.46e-7 (largest under t4) and P(both) ≤ ≈2.0e-8.
- The 97.5% bound on vu2 is at or below ≈ −13,610 ft/min in every cell.
- With the frozen horizontal priors, P1 ranges:
  - W0 and W2: 1.9e-4 to 0.016;
  - W1: up to 1.5e-5; W1c: up to 1.3e-5;
  - W3: 0.41 to 0.43;
  - W-mix: 0.106 to 0.113.
- The noise law matters for small probabilities. W0 H-cond P1 is 1.9e-4 under E-g, 1.9e-3 under t4 and 8.3e-3 under E-7. W1 P1 goes from < 1e-12 (E-g) to 1.5e-5 (t4).

**Numerical checks** (E-g, H-cond):
- Bank replicates (seeds 7, 17, 27) agree on P1 to within 2% for W0, W2 and W3 and within 5% for W-mix. Medians agree to within ~150 ft/min, and accelerations to 0.005 g.
- Halving the grid step changes W0 P1 from 1.92e-4 to 1.99e-4. Cell edges sit exactly on the threshold, but the integral within a cell is a midpoint rule and so approximate; the continuous value checked by R2 is about 4% above the 100-step value. Very small probabilities are not given an error estimate.
- Underflow: in 55 entries P2 and P(both) underflow to zero. The Bayes factors stored for them in real_all.json (about 3.6e-300 and 2e-299) come from the 1e-300 probability floor in the code and are placeholders, not computed values. real_table.md now prints these entries as "underflow". In this document "underflow (< 1e-12)" marks them.
- A 29 µs BTO sigma at 00:11 (DSTG) leaves W0 practically unchanged (P1 1.924e-4 against 1.917e-4 at 50 µs; first median shifts by under 1 ft/min).
- results/real_table.md tabulates all 54 both-BFO cells but only the 36 H-cond single-burst cells. All 108 single-burst cells are in results/real_all.json.

**Change from v1** (results/real_table.md, last table):
- The corrected 00:11 direction moves the H-cond state from about 24°S, track 98° to 29°S, track 128° (median). It narrows the level-flight BFO at 00:19:29 to 248 to 264 Hz.
- First-burst classification changed in four cells. W0 and W2 with H-cond under E-g go from disfavoured (0.014) to strongly disfavoured (1.9e-4), through both the direction fix and the grid. W0 and W2 with H-path under E-7 go from 0.0014 to 0.00096 through the grid alone, since H-path does not use 00:11. That value sits next to the 0.001 line (R2's continuous check gives 0.00099), so this flip is a boundary effect.
- The headline W-mix stays compatible (0.12 → 0.11). Medians at 00:19:37 move by about 200 ft/min or less, and the accelerations by less than 0.01 g.

## Which assumption each conclusion rests on
- **Fast descent at 00:19:37** (P2 ≤ ≈1.46e-7 in every cell that uses the Acknowledge) needs:
  - a usable Acknowledge BFO;
  - a warm-up offset that is not large and negative;
  - normal compensation.
  It rests on the −2 Hz value alone (acknowledge-only gives the same maximum). At the threshold, with the conditioned level BFO of about 248 to 264 Hz, the Acknowledge residual would have to be about −197 to −213 Hz before noise. No such negative offset appears in the public log-on summaries. A corrupt datum, a compensation change, or simply discarding the burst would remove the inference without needing such an offset.
- **00:19:29:**
  - With the request treated as accurate (W0, W2): the speed event is strongly disfavoured under E-g noise (Gaussian, 4.4 Hz) with the conditioned horizontal prior (1.9e-4), and disfavoured under heavier tails or the wide horizontal prior (up to ≈0.016).
  - With warm-up on the request (W1, W1c): strongly disfavoured.
  - Under W3's assumed ±150 Hz request offset: compatible (0.43, BF 2.7). W3 still extracts information through its bounded offset (it is not the prior's 0.22). The truly uninformative case is acknowledge-only or neither, which returns the prior.
- **Both times at once:**
  - With both BFOs dropped (the DSTG book's treatment) the probability is the prior 0.048, which already falls below the frozen 0.05 "compatible" line. The threshold rule alone cannot be read as evidence in that case; the Bayes factor is 1.
  - With the Acknowledge used (alone or with the request), the joint event is ≤ ≈3.2e-8 in all 108 such cells; the largest values are under t4 noise.
  - With the request alone, the joint event is P1 × 9/41 and follows the request's offset law: 4.2e-5 for W0 (H-cond, E-g), up to 0.0034 for W0 (H-wide, E-7), 0.024 for W-mix and 0.091 to 0.095 for W3, which is compatible and above the prior (BF ≈ 2). If the Acknowledge is set aside as unreliable, as Ashton et al. suggest for messages after the Request, the joint conclusion therefore depends on how the Request is treated.
- **Downward acceleration of 0.68 g [0.63, 0.73]** (W0) or 0.67 g [0.62, 0.72] (W1, W1c) holds when the warm-up offset is common to both bursts and cancels.
  - Under W2 and W3 the offsets are decoupled, and the central value follows the assumed offset law.
  - With one burst dropped, the acceleration is not identified.
  - Some W2/W3 tails exceed 1 g downward, which would need a downward non-gravitational force. The model enforces no altitude history or airframe feasibility.
  - −0.68 g is an 8-second mean vertical acceleration in a local frame, not a load factor. A steep bank or unloading can produce it; a steady shallow glide cannot.

## Relation to prior work (strict)
Replication with a conditional sensitivity analysis.
- **Already published:**
  - the ATSB Nov 2016 update: ≈ 3,800 to 14,200 and 14,600 to 25,000 ft/min, including the warm-up nuisance;
  - Holland 2017: 2,900 to 14,800 and 13,800 to 25,300 ft/min, and 0.68 g;
  - the ATSB 2017 final report: DST Group 2,900 to 15,200 and 13,800 to 25,300 ft/min, and rejection of a range-extending glide given valid ADIRU inputs (per R1).
  - The central speeds, the threshold conclusion, the reliability question and the acceleration point estimate all have antecedents.
- **What this adds:**
  - posteriors with Bayes factors on stated priors, side by side for request-only, acknowledge-only, neither and both;
  - the joint W1c law;
  - a coverage check of the code.
- **What it does not add:** evidence about the hardware.
- No source reviewed by the author or by R1 and R2 reports a joint velocity posterior with these controls. A central 95% interval is not more accurate than a worst-case envelope; it answers a different question.

## Comparison with the independent Antigravity analysis
An independent blind analysis by another AI harness (Antigravity), unpublished, estimated the same quantities with different code and a different nuisance treatment (a 12-dimensional sequential Monte Carlo fit, a nonlinear least-squares fit and a spline fit, labelled A/C and B below, against this analysis's marginalisation of the horizontal state conditioned on 00:11). Its results were read only after the v2 numbers here had been computed. It is cited for comparison only; its files are not public.

| Quantity | This analysis (E-g, H-cond) | Antigravity (A/C; B) |
|---|---|---|
| No warm-up (W0): vu at 00:19:29 | −4,190 [−4,860, −3,520] | −4,243; −4,348 |
| No warm-up: vu at 00:19:37 | −14,690 [−15,370, −14,020] | −14,756; −14,874 |
| No warm-up: acceleration | −0.68 g [−0.73, −0.63] | −0.681 g [−0.718, −0.644] |
| Holland warm-up (W1; W1c gives −8,540 and −18,870): vu at 00:19:29 | −8,550 [−11,880, −5,220] | −8,610; −8,653 |
| Holland warm-up: vu at 00:19:37 | −18,880 [−22,230, −15,530] | −18,652; −18,692 |
| Holland warm-up: acceleration | −0.67 g [−0.72, −0.62] | −0.650 g [−0.694, −0.607]; −0.653 g |

The central speeds differ by about 50 to 230 ft/min, and the accelerations by up to 0.02 g. Every Antigravity central estimate lies inside this analysis's central 95% interval; their interval endpoints do not always (the R3 referee notes one exception). Independence and blinding are as each harness reported them. Both start from the same published measurements and BFO model, so this agreement checks the computation, not the shared assumptions.

## What the analysis cannot see
- **Raw log-on BFO traces.** They are not public. The warm-up laws rest on Holland's summary of seven log-ons and the ATSB's "around 130 Hz". W2 and W3 bounds and the mixture weights are this analysis's assumptions.
- **The compensation.** Abnormal compensation or invalid ADIRU inputs after the power interruption, the sea-level compensation height of Holland's Eq. (4) (−0.13 Hz, about 7 ft/min, per R1), and attitude effects on the antenna.
- **The horizontal state.** Under H-cond: turns or speed changes between 00:11 and 00:19:29, and the single 00:11 pair. Under H-wide: it is uniform in latitude, not in arc length.
- **Error structure.** Shared bias between the bursts (only one case, ρ = 0.5, was checked; it over-covered the acceleration) and minute-scale bias drift.
- **Physics.** Feasibility of altitude histories within the 0 to 12 km altitude prior, and any dynamics of a particular 777 trajectory.
