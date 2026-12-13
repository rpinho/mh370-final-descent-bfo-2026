# FREEZE: final-descent BFOs (00:19:29 and 00:19:37), calibrated posterior on vertical speed
Frozen 2026-12-13, before any inference on the two real final BFOs. Disclosure: the two values (182 Hz, −2 Hz) and Holland's bounds were read before this freeze (they are the subject of the check). One model probe was run before freezing: the level-flight BFO and the vertical-speed sensitivity along the 7th arc (geom_probe.py; no inference on the final BFOs). It showed the level-flight BFO at 00:19:29 runs from ~236 Hz at 20°S to ~263 Hz at 40°S (south track), and the sensitivity is −1.75 Hz per 100 ft/min descent everywhere on the arc. That probe is why the horizontal prior below includes a variant conditioned on the 00:11 data.

## Hypothesis under test
H_glide: at 00:19:29 (and/or 00:19:37) the aircraft was descending at ≤ 3,000 ft/min (vu ≥ −3,000 ft/min, a controlled glide). The alternative is a faster descent. Holland (2017/2018) bounds the rate at 2,900 to 14,800 ft/min at 00:19:29 and 13,800 to 25,300 ft/min at 00:19:37, with ~0.68 g downward acceleration from mid-points. This check turns his bounds into calibrated posteriors and adds what his bounds do not carry.

## Data
- BFO 182 Hz at 00:19:29 (Log-on Request, R600 channel) and −2 Hz at 00:19:37 (Log-on Acknowledge, R1200), Ashton et al. 2015 Table 1.
- 7th arc: BTO 18,400 µs at 00:19:29 (Ashton Table 6, measured minus 4,600 µs). Same arc used for 00:19:37 (8 s; the aircraft moves ≤ 2.2 km).
- For the conditioned horizontal prior only: BTO 18,040 µs and BFO 252 Hz at 00:11:00 (Ashton Table 1).

## Model
Lane forward model code/model.py (imported, not edited): BFO = up_air + up_sat + down + comp + δf_sat+AFC + 150 Hz. Vertical speed enters only up_air (uplink Doppler of the full 3-D aircraft velocity); the aircraft compensation uses horizontal velocity only and ignores vertical motion (Ashton §4.1, Holland §IV-B). BFO is exactly linear in vu, so each nuisance draw gives BFO_i = L_i + s_i·vu_i + δ_i + e_i, with L_i the level-flight prediction and s_i the sensitivity.

Parameters of interest: vu1 (00:19:29), vu2 (00:19:37), each with prior U[−35,000, +6,000] ft/min, independent. Derived: a = (vu2 − vu1)/8 s, reported in g (negative = accelerating downward).

## Nuisance priors
Horizontal state at 00:19:29 (shared by both messages; position moved by 8 s of ground velocity for 00:19:37):
- H-wide: latitude on the 7th arc U[−40, −20]°, longitude solved from the BTO; track U[0, 360)°; ground speed U[250, 520] kt; geometric altitude U[0, 12] km. Ignores all earlier data (worst-case style, like Holland's "any track").
- H-cond: the same prior, weighted by the 00:11 BTO (Gaussian σ = 50 µs) and the 00:11 BFO (level flight, same noise model as below), with the 00:11 position obtained by flying the 00:19:29 state backwards at constant track and ground speed for 509 s on a great circle at 10.7 km. This is the honest "uses what we know" prior. It assumes no turn or speed change between 00:11 and 00:19:29.

Oscillator warm-up / log-on offset δ (Hz, added to the recorded value's expectation; positive = recorded BFO too high):
- W0 (Holland Hyp. 2, no warm-up): δ_R = δ_A = 0.
- W1 (Holland Hyp. 1, ~1 min SDU power-off): δ_R ~ U[17, 136]; δ_A = δ_R − U[0, 6] (Holland §V-B: request 17 to 136 Hz high, acknowledge 0 to 6 Hz below the request on the seven prior log-ons).
- W2 (Ashton §5.3 reading): the Log-on Request BFO is accurate (δ_R = 0); messages after it are not (δ_A ~ U[0, 132]; 132 Hz = the 18:25:34 acknowledge 273 Hz minus Ashton's 18:25:27 level prediction 141 Hz).
- W3 (request untrustworthy, as Holland treats 18:25:27): δ_R ~ U[−150, +150]; δ_A ~ U[17, 130] (Holland's acknowledge range).
- W-mix: equal-weight mixture of W0 to W3 (headline when a single number is wanted).

BFO noise e (independent between messages): measured = predicted + e.
- E-g (primary): Gaussian, mean −0.18 Hz, σ = 4.4 Hz (4.3 Hz from 2,501 BFOs on 20 prior flights, DSTG/Holland Fig. 2, plus 1 Hz model error for this code's ≤1.35 Hz Table 9 residual, in quadrature).
- E-t4: Student-t, ν = 4, same mean and std (tails match Holland's [−28, +18] Hz extreme range over 2,501 samples).
- E-7: Gaussian σ = 7 Hz (Ashton's ±7 Hz tolerance; the lane's cruise σ).

## Statistic
Grid posterior (100 ft/min steps) from importance sampling over a bank of nuisance draws (K = 40,000 for real data, 20,000 for controls): p(vu1, vu2 | D) ∝ Σ_k w_k f1_k(vu1) f2_k(vu2). Reported: posterior median and central 68% / 95% intervals for vu1, vu2, a; P_glide1 = P(vu1 ≥ −3,000 ft/min), P_glide2 likewise, P_glide_both = P(both).

## Thresholds (for the real data)
- Glide "compatible" if P_glide ≥ 0.05; "disfavoured" if 0.001 ≤ P_glide < 0.05; "strongly disfavoured" if < 0.001. Reported per (H, W, E) cell; the headline is H-cond × W-mix × E-g, with every cell shown.
- Novelty: the result counts as new relative to Holland only if a calibrated quantity moves a conclusion (a bound shifts by > 1,000 ft/min, the glide verdict differs under some defensible nuisance, or the acceleration estimate changes by > 0.15 g), or a reading he did not treat (W2, W3) changes a conclusion. Otherwise "replication only".

## Controls (run before the real data)
- C1 replication. (a) Holland's own arithmetic (expected level BFO 260 Hz south / 280 Hz north, 1.7 Hz per 100 ft/min, BFO bands of his Tables III and V) reproduces all 16 entries of his Tables IV and VI within ±100 ft/min (his rounding). (b) This model reproduces his ingredients: sensitivity within ±0.1 Hz per 100 ft/min of 1.7; level BFO for south and north tracks at 500 kt near 35 to 38°S within ±8 Hz of 260 and 280 Hz. Pass = (a) and (b). (c) Holland-style bounds recomputed from this model's ingredients are reported against his Table VII (no gate).
- C2 coverage, prior-matched: for each of the 6 cells {W0, W1, W2} × {H-wide, H-cond} with E-g, 500 synthetic realisations with truth (vu1, vu2, nuisances, 00:11 data where used) drawn from the inference prior and noise from E-g. Pass if each 68% interval covers in [62, 74]% and each 95% interval in [92, 98]%, for vu1, vu2 and a. Diagnostics (no gate): truth noise E-t4 inferred under E-g; planted glide vu1 = vu2 = −2,500 ft/min (fraction judged compatible).
- C3 level flight: 500 realisations with vu1 = vu2 = 0 under W0 and W1 × H-wide and H-cond, E-g. False positive = the 97.5% upper credible bound < 0 (a descent claimed at 95% two-sided). Pass if the false-positive rate ≤ 5% in every cell.
If a control fails, the failure is reported and the real result is labelled accordingly; thresholds are not moved after seeing the real data.

## What this cannot see
Anything the forward model omits: an unknown frequency effect specific to the 00:19 log-on beyond the W priors, a turn or speed change between 00:11 and 00:19:29 under H-cond, attitude (bank, pitch) effects on the antenna or the compensation, and a compensation that was not running in its normal (nav-fed, open-loop) mode after the power interruption. The W priors rest on Holland's summary of seven prior log-ons and one sentence in Ashton; the underlying log-on traces are not public.
