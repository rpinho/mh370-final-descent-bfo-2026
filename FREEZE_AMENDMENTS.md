# Amendments to FREEZE.md

FREEZE.md is reproduced unchanged. Every departure from it is listed here.
- D1 and D2 are operational.
- P1 is a labelled post-result sensitivity.
- D3 is a post-freeze correction of an implementation error found by referee R1, plus additions R1 asked for. It changed the conditioning likelihood, the effective prior and threshold discretisation, seeds, counts and the diagnostic set.
- D4 is a text and presentation revision after referee R2, with one added regression test and no new analysis.

No threshold was changed. No prior was tuned to recover an earlier result.

## D1: control jobs rerun (operational)
The first control campaign ran 15 jobs in parallel. 10 finished. 5 stopped partway with no traceback: prior W0/W1/W2 × H-cond, prior W1 × H-cond with t4 truth, and glide W2. Memory pressure is the likely cause (about 300 MB per job against a 4 GB budget). Those 5 cells were rerun from scratch with the same seeds, 5 at a time. Because the seeds are fixed, the realisations are the same as the partial first attempt would have produced. All 15 cells reached 500 realisations.

## D2: real-data runs split per (noise model, warm-up reading) (operational)
The real-data script was killed by an external SIGTERM (exit 143, no traceback) after about 6 minutes, more than once. It was changed to run one (noise model, warm-up reading) pair per process, write JSON after every cell, skip cells already computed, and retry. The bank size is K = 100,000 nuisance draws per warm-up reading. FREEZE.md said K = 40,000 for real data; the change only lowers Monte Carlo noise. The random seeds are fixed (bank seed 7, H-path seed 8), so a cell's result does not depend on which attempt computed it. Qualification (R1): the bank went from 40,000 planned to 200,000 attempted to 100,000 shipped. Reusing a seed with a different vector length does not reproduce the same joint bank, so D2 changed the Monte Carlo draws. It kept the intended target and the thresholds.

## P1: post-freeze end-state sensitivity (H-path)
Added after the freeze, while the real-data script was being restructured for D2 and after the first real-data numbers for H-wide and H-cond had been printed. H-path fixes the 00:19:29 state near Ashton et al.'s example path: latitude U[−38, −33]° on the 7th arc, track U[170, 200]°, ground speed U[400, 500] kt, altitude U[0, 12] km. It was added because the frozen H-cond prior, conditioned only on the 00:11 BTO and BFO, put most weight on eastward tracks at about 340 kt near 20 to 31°S, which is not the accepted path. H-path is reported as a labelled sensitivity. It is not the headline, and no verdict rests on it. Qualification (R1): P1 is a prior added after a result was seen, and part of its motivation was the H-cond track distribution, which D3 later showed was distorted by the 180° error.

## Disclosure kept from FREEZE.md
A geometry probe (code/geom_probe.py: level-flight BFO and sensitivity along the arc, no use of the two final BFOs) was run 77 s before FREEZE.md was written. FREEZE.md discloses it.

## D3: correction after referee R1 (post-freeze, disclosed)
1. **Bug fix: 00:11 velocity direction.**
   - The bug: forward() flew the 00:19:29 state backwards to 00:11, then added 180° to the bearing that already pointed forward in time. That reversed the 00:11 horizontal velocity used in the H-cond weighting, in both the uplink and the compensation terms.
   - Where it reached: every H-cond cell and every synthetic dataset, because the generator calls the same function.
   - Fix: the bearing is now used directly (code/descent.py, forward()).
   - New test, code/test_closure.py:
     - forward/backward closure on cardinal and oblique tracks;
     - the southbound case;
     - an explicit check that the old convention reverses the velocity.
   - The "constant track" wording in FREEZE.md means a constant great-circle course. The local track changes along it. The 0.7° over 127 km quoted in v2 was one test case; R2 found up to 0.96° in a random sample, and 520 kt over 509 s covers 136 km.
2. **Grid edge.**
   - v1 counted the whole cell centred on −3,000 ft/min, so its effective threshold was −3,050, and control truths were drawn from [−35,050, 6,050].
   - v2 puts cell edges exactly on −35,000, −3,000 and +6,000, so the threshold is integrated at the exact boundary, and truths are drawn from [−35,000, 6,000].
   - Grid convergence: step 50 vs 100 for the headline cells.
3. **Added to the frozen items** (the frozen W1 and frozen thresholds and bands are kept; the frozen 500-trial design and some v1 diagnostic cells were not, see item 4):
   - W1c, a joint warm-up law respecting all three of Holland's constraints (request 17-136 Hz, acknowledge 17-130 Hz, acknowledge 0-6 Hz below the request). The frozen W1, whose acknowledge support is 11-136 Hz, is kept.
   - Request-only, acknowledge-only and prior-only (neither) analyses, with Bayes factors against the prior odds.
   - Bank replicates (seeds 17 and 27) for Monte Carlo variability.
   - A 29 µs BTO sigma at 00:11, the DSTG value for R1200.
   - Diagnostic controls:
     - prior-matched W3, W-mix and W1c;
     - mismatched warm-up laws (truth W1c fitted with W1, truth W2 fitted with W-mix, truth W3 fitted with W-mix);
     - shared error between the two bursts (ρ = 0.5);
     - t4 truth;
     - planted glides under W-mix.
4. **Control counts cut** because of machine load (~250 on 18 cores, with processes killed externally):
   - the 10 frozen-design cells (C2 and C3) run 300 realisations, not the frozen 500;
   - the diagnostic cells run 200.
   - The frozen coverage bands are kept and reported. A 99% binomial band at the actual n is reported next to them.
   - Not every v1 control cell was rerun. v1 had t4 truth under W1 and planted glides under W1 and W2; v2 has none of these. "Every control cell was rerun" in the R1 response should be read as every v2 control cell.
   - The v2 control and real-data campaigns started 24 s apart (11:21:44 and 11:22:08) and ran at the same time. The controls-before-real ordering of the original campaign does not hold for the revision.
   - Per-realisation seeds make interrupted runs resume exactly.
5. **Pipeline hardening.**
   - Output goes to new directories.
   - JSON writes are atomic, and real.py resumes only from its own file.
   - The validator and run_all.sh exit nonzero on missing or short cells.
   - compare.py is exact: it covers the nuisance block and compares c1.json byte for byte.
6. **Superseded v1.**
   - Results: results_superseded_v1/ (results, per-realisation control rows, table).
   - Code: code/superseded_v1/.
   - These are kept for comparison and are not to be cited.

## D4: revision after referee R2 (text, presentation, one test; no new analysis)
R2 returned REVISE with one FATAL item: the README and RESULT overstated what remains when one BFO is dropped. No posterior or control was recomputed. All numbers below come from the shipped results/real_all.json.
1. **Omission conclusion corrected.** The joint speed event is strongly disfavoured in every cell that uses the Acknowledge (P(both) ≤ ≈3.2e-8). With the Request alone it follows the Request's offset law, up to 0.095 under W3 (compatible). The conditional maxima table from R2 section (h) is reproduced in README and RESULT.
2. **Presentation.** code/table.py prints underflowed probabilities and their floor-generated Bayes factors as "underflow", and states that real_table.md shows only the 36 H-cond single-burst cells (all 108 are in real_all.json). real_all.json is unchanged.
3. **New regression test.** code/test_table9.py checks Ashton's final Table 9 row (00:19:29 Request; 256.19 Hz predicted against 256 printed) and is run by run_all.sh. test_c1.py stays unchanged.
4. **Wording.** E-g named explicitly; midpoint integration separated from boundary alignment; conservatism claims limited to the cases checked; the H-path E-7 classification change attributed to the grid; metadata, licence and replay statements narrowed.
5. **Comparison added.** An independent blind analysis by another AI harness (Antigravity), unpublished, was read after v2 was computed and is compared in RESULT.md.
