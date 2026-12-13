# Round 2 referee report on MH370 final-burst vertical speeds

## Executive assessment

**Revise before release.** The corrected conditional inference is credible. The principal remaining failure is a consequential reversal of what can be learned if one message is unusable. README says the joint speed event is excluded whenever either BFO is used. Under the authors' own H-cond, E-g, W3 calculation, using the Request alone raises its probability from 0.0482 to **0.0942** (BF 2.05). This is compatible by the authors' rule. The equal mixture gives 0.0242. Both are orders of magnitude above the quoted ceiling. This directly affects the interpretation of Ashton's reliability objection.

The much narrower claim survives. With a usable Acknowledge, the stipulated compensation and the stipulated offset and noise laws, the second speed event is strongly disfavoured in every reported case. With neither BFO the model returns its priors. I would retain the conditional replication and repair the release claims. No new flight reconstruction is required.

## Disposition of the six R1 requirements

| R1 | Status | Evidence in v2 |
|---|---|---|
| 1. Conditioning direction | **Fixed** | Correct return bearing, closure and direct BFO test, separate results and superseded archive. Four class changes verified. Only two involve H-cond. |
| 2. Scope and calibration | **Partly fixed** | The omissions, odds, mismatch tests, ADIRU condition and speed definition are present. The narrative contradicts the omissions and CITATION.cff still advertises calibrated posteriors. |
| 3. Attribution | **Fixed** | W1 support is disclosed, W1c implements the joint constraints and the subjective laws are distinguished in the interpretive text. The unchanged freeze is historical. |
| 4. Numerics | **Partly fixed** | Correct edges, finer grid, new banks, narrower timing likelihood and shared-error diagnostic. Height, manoeuvres and feasible altitude histories remain limitations. Conditional scope suffices if made explicit. |
| 5. Text and provenance | **Partly fixed** | Better chronology and official precedents. Remaining numerical and scope corrections are detailed below. |
| 6. Replay and release | **Partly fixed** | Fresh directory, expected key and length checks, exact comparison and licensing improved. Some checks, failure paths and release metadata still need qualification. |

## (a) Freeze and amendments

TIMELINE reports probe 09:38:15, freeze 09:39:32, C1 09:40:37, controls through 09:57:25 and first posterior thereafter. The probe evaluates geometry without inverting the final observations. C1 already uses data-derived bands. The authors knew both readings and published answers. The chronology supports a self-reported design before posterior fitting. Copied timestamps cannot prove it. There is no independent timestamp, original session log or immutable run history here. The timeline's final sentence about C1 is ambiguous since its own table puts C1 **after** the freeze. Say simply that real values and bounds were known beforehand.

D1 is operational if seeds and code stayed fixed. D2 changes numerical draws and precision (40k planned, 200k attempted, 100k retained) with the same target. P1 is a post-result prior. D3 substantively alters the conditioning likelihood and the effective prior and threshold discretisation. It also adds W1c, omission and sensitivity analyses and changes seeds, counts and diagnostic composition. The frozen bands survived. The 500-trial design did not. The v1 scripts include t4 truth for W1 and planted W1 and W2 glides absent from v2. The freeze names diagnostic types without specifying all those crossings. Qualify “every cell rerun” and “added, not replacing” accordingly. V2 campaigns started only 24 seconds apart according to the authors, so the original control-before-real ordering cannot be assumed for the revision.

## (b) Forward model and direction

[Ashton et al., Tables 1, 6 and 9 and §§4–6](https://doi.org/10.1017/S037346331400068X) support the 00:11 pair (18,040 µs, 252 Hz), corrected Request timing (23,000 − 4,600 = 18,400 µs) and final 182 and −2 Hz. **Only the Request has a 00:19 Table 9 prediction.** The test stops at 00:11. Its maximum cruise error from 18:25 rounds to 1.35 Hz, within the 3 Hz gate. Gate path maximum 0.54 km and bias −495679.1 µs pass. The satellite/AFC correction and bias are themselves inputs. This comparison cannot establish an independent hardware error variance.

With unit sightlines n and n₀ from aircraft to actual and nominal satellites, local up u, horizontal velocity h and satellite velocity vₛ, the uplink plus compensation is (fᵤ/c)[n·(h + u v − vₛ) − n₀·h]. The downlink is independent of v. In SI the derivative per ft/min is (fᵤ/c)0.00508(n·u), positive. The affine dependence is exact at fixed geometry in this first-order model. Height is held across the eight seconds, horizontal components are reused after moving the position, and the last −38 Hz correction is extended. [Holland, Eq. 4 and §IV-B](https://arxiv.org/pdf/1702.02432) uses sea level for the compensation position. The code uses actual height, a small disclosed difference.

| Epoch | Table 9 level, Hz | Package, Hz | Independent, Hz |
|---|---:|---:|---:|
| 00:11:00 | 252 | 251.820 | 251.811 |
| 00:19:29 | 256 | 256.187 | 256.183 |
| 00:19:37 held at printed coordinates for comparison | — | 256.235 | 256.232 |

At 34.7°S, 93°E, 829 km/h south and 10.7 km, the package gives −714.95 + 51.86 + 102.11 + 705.17 − 38 + 150 Hz against the printed components −717 + 52 + 102 + 708 − 38 + 150. The residual is −74.19 Hz and slope 1.75850 Hz per 100 ft/min. The printed point is distinct from the exact arc used in inversion.

D3 uses the correct bearing. Travelling backwards, the destination's bearing toward the origin already points forward in time. The supplied 16-case test closes to 1.52×10⁻¹² km and checks the actual forward routine. To escape its shared destination function I independently rotated the unit radius u and unit forward tangent d by θ = speed × 509/6381.7. Earlier radius and forward tangent are u cos θ − d sin θ and d cos θ + u sin θ. Projecting the latter onto local east/north and using the package Doppler function for 4,096 random states (seed 218), the maximum difference from forward was 6.82×10⁻¹³ Hz. Reversing the velocity gave discrepancies up to 30.92 Hz. A southbound meridian remains southbound. D3's “up to 0.7° over 127 km” overstates the scope of the test case. Track change reached 0.962° in my sample and 520 kt permits 136.2 km.

## (c) Sources of the nuisance laws

* H-wide is an authored envelope uniform in latitude 20–40°S, altitude 0–12 km, track and speed 250–520 kt. Holland's any-track bound near 500 kt supplies motivation. No cited paper supplies this probability measure. H-cond applies one earlier pair, level at 10.7 km, 509 s of great-circle propagation at constant speed, fixed final timing and 50 µs earlier timing scatter. [Davey et al., Table 10.1](https://doi.org/10.1007/978-981-10-0379-0) give 29 µs at the corresponding 00:10:59 epoch (00:11:00 in Ashton) and 63 and 43 µs at the final pair. The 29 µs sensitivity leaves final timing fixed. H-path is a neighbourhood of an example.
* W0 represents Holland's no-drift hypothesis. His §V and Tables II–III support 17–136 Hz high for the Request and 17–130 Hz high for the Acknowledge, with a reported 0–6 Hz decrease. These are sparse empirical envelopes, with ground corrections, different outage durations and a suspect 18:25 Request. W1 implies 11–136 Hz for the second offset. The two excluded triangles occupy 36/714 = 5.04% of the original rectangle. W1c rejection produces a uniform law over the permitted region, equivalent to independent uniform Acknowledge and decay followed by addition to obtain the Request. This law is a modelling choice.
* Ashton §5.3 supports retaining the Request and discounting subsequent messages. W2's 0–132 Hz is assumed. The subtraction 273 − 141 compares different times (18:25:34 and 18:25:27). Ashton supplies no positive-only distribution. Request-only is the closer implementation of that paper's exclusion. W3's ±150 Hz extrapolates suspicion of another Request. Its bounded law still conveys information. W-mix assigns quarters to W0, W1, W2 and W3, excluding W1c.
* Holland's prediction-minus-observation convention supports −0.18 Hz in the code. His 2,501 errors and the book's 3,392 histogram observations should stay distinct. The latter's Table 5.1 gives about 4.32 Hz after exclusions and 5.48 with outliers. E-g uses √(4.3² + 1²) = 4.415 Hz. Extra scatter, independence, fixed 150 Hz bias and the symmetric variance-matched t₄ are assumptions. The t₄ law does not match asymmetric extrema literally. E-7 has precedent in DSTG's conservative filter choice. DSTG also discusses varying bias. Ordinary flight errors provide little information about the reboot tail.

## (d) Independent inversion

_referee_audit/invert.py imports no bundle code or results. I used the last two Ashton state vectors with linear interpolation, WGS84, direct intersection of the fixed-latitude circle with the BTO range sphere for eastern longitude, and vector rotation for the previous state. I used 524,288 scrambled Sobol points (seed 473), independent of the package bank. For each state I inverted v = (BFO − L − offset − error)/s. I integrated Gaussian and uniform-offset CDFs analytically, differenced at the actual support limits, multiplied by the earlier likelihood and 1/(s₁s₂), and solved for marginal quantiles. Acceleration uses paired draws of errors and offsets (seed 428), neglecting negligible Gaussian truncation there. Effective weight count was about 53,258. The following numbers are H-cond E-g with both bursts. Speeds are ft/min, median [central 95%].

| Case | First | Second | Acceleration in g | P₁ |
|---|---|---|---|---:|
| Independent W0 | −4192 [−4860, −3527] | −14689 [−15361, −14021] | −0.680 [−0.725, −0.635] | 0.0001990 |
| Shipped W0 | −4190 [−4865, −3521] | −14688 [−15366, −14016] | −0.680 [−0.725, −0.634] | 0.0001917 |
| Independent W3 | −4192 [−12337, 3952] | −18882 [−22059, −15705] | −0.954 [−1.560, −0.341] | 0.43031 |
| Shipped W3 | −4210 [−12326, 3963] | −18859 [−22038, −15713] | −0.952 [−1.57, −0.34] | 0.42921 |

Independent central 68% intervals are [−4532, −3853] and [−15032, −14348] for W0, [−10008, 1624] and [−21073, −16690] for W3. Both Gaussian second-event and joint probabilities are below 10⁻¹² by a wide margin. The W0 continuous first probability is about 4% higher than the shipped 100-step value and agrees closely with the 50-step result. W3 differences fit the bank variability. Direct t₄ CDF integration for H-cond W0 gives P₁ = 0.0018573 and P₂ = 1.45761×10⁻⁷. A separate continuous H-path W0 E-7 check gives 0.0009852, just below the 0.001 cutoff. Small numerical or physical changes matter at that boundary.

## (e) Controls

I independently tallied all 5,000 shipped rows, checked sequential indices, counts, coverage, binomial bands, ESS summaries, false positives and compatibility against controls.json. I also checked all per-pair JSONs against the merged set, quantile ordering, event odds above the clipping floor and single-burst factorisation.

C1 matches all 16 rounded Holland entries starting from his frequency bands. At 36°S the model gives 256.749 and 278.085 Hz and 1.7514 Hz per 100 ft/min. All three tested latitudes meet both tolerances even though the code requires only one level pair. C1c gives 2,600–14,200 and 13,100–24,400 ft/min, an ungated comparison.

C2 draws horizontal and warm-up nuisance, velocities, errors and earlier observations. Six matched E-g cells at 300 trials yield 62.0–73.7% and 93.3–97.3% across the two speeds and acceleration, inside 62–74% and 92–98% and the marginal 99% binomial bands (61–74.67% and 91.67–98%). W1 H-cond acceleration just attains 62%. C3 has 2–14 false positives per 300 per burst, within 5%. These pass the numerical criteria at reduced n. A rate of 14/300 has sampling error about 1.2 percentage points. It cannot establish a population upper bound of 5%.

The 200-trial diagnostics do address mismatch. W3 matched is unremarkable. Matched mixture v₂ covers 91.5% at 95%, inside its binomial band. Matched W1c v₁ covers 99.5%, outside that band, minimum ESS 18.16. Sparse banks warrant care but causation is unproven. W1c fitted by W1 gives 73/97.5% for v₁. W2 fitted by mixture gives 93/99.5%. W3 fitted by mixture gives 36/92% for v₁ and 39/86.5% for acceleration. Shared ρ = 0.5 yields 84.5/100% for acceleration. W0 t₄ fitted by Gaussian gives 74.5/94.5%, 69/96.5% and 74/96%. Avoid a general conservatism claim. Planted −2,500 compatibility is 100/100/100% under W0 and 96/100/92% under mixture (first/second/joint).

These are prior-averaged implementation checks with reused inference banks and shared generator physics. They cannot detect every shared defect, calibrate probabilities near 10⁻⁷, validate real reboot behaviour or test an ADIRU failure.

## (f) Mechanics and identification

A −184 Hz difference at 1.754 Hz per 100 ft/min gives about −10,490 ft/min or −53.3 m/s in eight seconds, hence −6.66 m/s² or −0.68 g. Mean W1 decay of 3 Hz reduces the magnitude by 0.011 g. The independent E-g difference has σ ≈ 6.24 Hz or 0.023 g. A common additive offset approximately cancels. W1 and W1c include differential decay. W2/W3 accelerations depend strongly on the differential offset law.

In a local vertical balance, −0.68 g corresponds to about 0.32 weight upward from non-gravitational forces. Unloading or bank can allow this during an uncontrolled descent. It is an interval mean, with no unique bank angle or cockpit load factor. At W0 medians linear velocity change costs about 1,259 ft of altitude. Some states in the height prior cannot survive that interval. Tails beyond 1 g downward require a downward non-gravitational component. Boeing simulations support plausibility of magnitudes, without identifying a particular trajectory or crew state.

At the threshold and level frequency near 248–264 Hz, −2 − L + 52.6 is about −197 to −213 Hz before noise. The text's −190 to −215 is a loose envelope. It is the **Acknowledge** that must be explained. A discarded or corrupt burst or altered compensation removes this argument. At either time the event includes climb and level flight. A rapid controlled descent can miss it, and later recovery is untested. Avoid literal exclusion.

## (g) Independent literature audit

“Replication with conditional sensitivity analysis” is fair. The velocity scale, threshold motivation, reliability debate and acceleration estimate all predate this bundle.

* The [Independent Group, September 2014, §2.3](https://tmfassociates.com/blog/wp-content/uploads/2014/09/MH370-IG-Further-Progress-Report.pdf#page=5) already inferred about 15,700 ft/min from the final value with caveats. [Ashton §§5.3 and 6.3](https://doi.org/10.1017/S037346331400068X) distinguished the Request and invoked vertical motion.
* [Davey et al., Chs 2 and 10, Table 10.1 and §10.3](https://doi.org/10.1007/978-981-10-0379-0) discarded **both frequencies** for transient operation while using timing. The neither case parallels that frequency decision alone. Independent uniform speed priors and 0.0482 are this package's choices.
* [ATSB, November 2016, pp. 8–14](https://bijlagen.nos.nl/nos/docs/021116_MH370.pdf#page=8) already used about ±13 Hz, up to roughly 130 Hz warm-up, 260/280 Hz and 1.7 Hz per 100 ft/min to give about 3,800–14,200 and 14,600–25,000 ft/min. It discusses Boeing runs, phugoids and simulation limits. The [First Principles Review](https://www.atsb.gov.au/sites/default/files/media/5772107/ae2014054_final-first-principles-report.pdf#page=17) relates these findings to search width.
* [Holland, §§V–VI, Tables III–VII](https://arxiv.org/pdf/1702.02432) gives 2,900–14,800 and 13,800–25,300, cautions against pairing incompatible extremes and derives about 0.68 g. His suspect 18:25 Request does not establish a corrupt final Request.
* I retrieved the [ATSB 2017 final report, pp. 99–101, especially note 29](https://www.atsb.gov.au/sites/default/files/media/5773565/operational-search-for-mh370_final_3oct2017.pdf#page=110) via ATSB's media URL. It uses 2,500–3,000 ft/min as a glide average, gives DST Group 2,900–**15,200** and 13,800–25,300, and rejects an unpowered range-extending glide assuming valid ADIRU track and speed inputs at 00:19:37. The 400 ft/min difference is real. An average over a glide and two instantaneous thresholds are different observables.
* [Iannello, June 2017](https://mh370.radiantphysics.com/2017/06/04/mh370-end-of-flight-with-banked-descent-and-no-pilot/) estimated 4,000 and 14,400 at a nominal state. [His August 2018 discussion](https://mh370.radiantphysics.com/2018/08/19/end-of-flight-simulations-of-mh370/) reports five of ten simulations crossed both 15,000 ft/min and 0.67 g at different times, away from the assumed log-on epoch.

I found no identical joint posterior with this set of omission and coverage tests in the sources checked. This is a limited literature finding. W3 can change the frozen classification by design. It supplies no new evidence for its own reliability assumptions.

## (h) Reconciliation of README and RESULT with the outputs

All six primary rows in both documents agree with real_all.json at displayed precision for both speeds, central 95% limits, acceleration, event probabilities and quoted BFs. The H-cond E-g W0 omission table also rounds correctly. Prior probability is 9/41 and joint 81/1681. Counts are 54 both, 108 single, 18 bank/grid checks, one timing sensitivity and one neither, plus nuisance summaries. **real_table.md shows only 36 single-burst cells** (H-cond). All 108 are in JSON. The files hold summaries, not posterior mass arrays.

**The cross-cell prose fails.** Maxima recomputed from the 54 standard cells in each category follow.

| Data retained | Max P₂ | Max P₁₂ | Maximiser of P₁₂ |
|---|---:|---:|---|
| Both | 1.457991e−7 | 1.998090e−8 | H-cond W3 t₄ |
| Acknowledge alone | 1.458015e−7 | 3.200521e−8 | H-cond W0 t₄ |
| Request alone | 0.219512 | 0.0945426 | H-cond W3 t₄ |

For Request alone the second speed integrates independently, so P₁₂ = P₁ × 9/41. For H-cond E-g, W0 gives 4.21001e−5, W3 0.0942182 and W-mix 0.0241652. Even W0 reaches 0.00340842 under H-wide E-7. All nine Request-only W3 cases are compatible (0.09097–0.09454). The blanket “≤ 4.2e-5” is false. The “< 1e-12” Acknowledge statement fails under t₄. “Every cell” for P₂ must specify cells **using** that burst. Neither probability is an unconditional aviation risk.

Other checks and qualifications follow.

* Both-BFO upper v₂ percentile reaches −13,610.61 ft/min. Frozen-horizontal P₁ spans 0.000191717–0.0155221 for W0/W2, 0.41440–0.43069 for W3 and 0.10624–0.11346 for mixture. W1 and W1c peaks are 1.52493e−5 and 1.27253e−5. Printed ranges work as rounded descriptions. Use ≈ for rounded extrema. W0 H-cond gives 0.0001917, 0.0018501 and 0.0082810. “Gaussian” must specify E-g since E-7 is Gaussian too.
* The three banks support the stated 2% and 5% comparisons. Maximum W3 first median spread is 144 ft/min and acceleration spread 0.00511 g. W0 step 50 gives 0.00019927 versus 0.00019172 at 100. The cell boundary is correct. The midpoint integral is approximate. Changing 50 to 29 µs gives 0.00019238 and shifts first median by 0.88 ft/min. Say practically unchanged. Avoid a universal error estimate below 10⁻¹⁰.
* Nuisance medians change from 24.48°S/97.75° to 29.33°S/127.53°, L₁ central interval 247.89–263.52 Hz. The W0/W2 H-cond E-g change 0.013997 → 0.00019172 involves direction and grid. H-path E-7 changes 0.0014349 → 0.00095890 solely through discretisation since H-path never uses 00:11. The headline 0.12 → 0.11, maximum second-median shift 206.48 ft/min and acceleration shift 0.00302 g support the approximate text.
* In 55 entries Pg2 and Pg12 underflow to zero. The 3.6e−300 and 2e−299 BFs shown in real_table.md are generated by the 10⁻³⁰⁰ probability floor. These are numerical placeholders. Print bounds or underflow flags. Finite Gaussian likelihoods have positive tails.
* Control figures are checked in (e). Test tolerances, version dates, prior inputs, hardware context and literature figures derive from code, logs or sources. They cannot all be certified by results JSON. The historical 30/20 replay and its interruptions remain author reports.

## (i) Release and reproducibility

I ran the unmodified code/run_all.sh in _referee_audit/repro with the supplied Python, JOBS=2, DESCENT_NG=4, DESCENT_ND=3, single-thread numerical settings and full 100,000-draw real banks. Python 3.14.9, NumPy 2.5.5 and SciPy 1.18.1 match ENV.txt. All scripts were invoked via nice -n 15 or inherited that launcher. The host denied setpriority and continued, so I cannot certify effective priority. I limited computational concurrency to two workers and batched the independent calculation. Peak RSS was not measured.

After 57 logged SIGTERM interruptions and automatic retries, the runner exited 0. All 182 real cells plus nuisance matched, C1 was byte-identical and all 20 control files matched their respective prefixes (70 rows total). I also compared all 18 per-pair files, merged real JSON and real_table.md byte for byte. I did not regenerate all 5,000 synthetic cases. Audit evidence is in _referee_audit/run.log, check.log, verify.py, invert.py and invert2.log. In the initial inversion log subtracting nearly equal CDFs gave roundoff on the order of 10⁻¹⁷ for W3 P₂. Direct survival evaluation in invert2.log underflows for both Gaussian second tails. Even the most favourable W0 sample is many tens of Gaussian standard deviations from the threshold. The t₄ check resolves the small probability without that cancellation.

I inspected the current and archived scripts, result files and metadata. No absolute workstation paths, secrets or unrelated personal data surfaced in the intended release. Name, repository handle and ORCID identify the author. This is unsuitable for anonymous distribution as-is. Omit source_pdfs and _referee_audit including the environment and review copies. LICENSE distinguishes original CC BY 4.0 work, Ashton CC BY 3.0 transcriptions, the BY-NC book and Holland copyright. Its “no text” and “only numerical” descriptions overlook short quotations in PRIOR_ART and the referee material. Describe these accurately, keep attribution, and identify the vendored revision. CC BY for code is explicit. A separate software licence is optional. Unused wind and field utilities need extra inputs.

The main script rejects an existing output directory. Downstream expected-file, length, key and comparison checks catch missing outputs. It does not propagate all exhausted job statuses directly, check code/parameter hashes on standalone resume, compare controls.json, per-file metadata or the rendered table, or provide tolerant mode. C1 and table writes are direct. Control rows are appended with partial-line recovery. Environment recording is useful but does not pin dependencies. Exact equality is environment-specific. The v1 archive README's model copy suffices for descent imports alone. Its old full runner also expects test_c1.py, c1_replication.py and reference paths. Treat it as archival material.

## Required fixes for release

1. **FATAL — Correct the omission conclusion** in README and RESULT, including “every cell”, “same pattern”, “whenever either” and the two blanket bounds. Give the conditional maxima in (h) and the W3 counterexample. Preserve the actual both-BFO conclusion. This is a release-blocking interpretation error, repairable from existing results.
2. **NON-FATAL — Reconcile numerical language and table scope.** Specify E-g, distinguish the 36 tabulated single-burst cases from the 108 stored ones, distinguish boundary alignment from quadrature accuracy, label underflow and remove blanket conservatism claims. Attribute the two H-path flips to the grid.
3. **NON-FATAL — Align provenance and metadata.** Retitle CITATION.cff to reflect conditional inference, replace “no independent data ... exist” with the limits of available validation data, qualify the revised control inventory, and correct the licensing descriptions. Keep the original freeze intact.
4. **NON-FATAL — Narrow replay guarantees** to the checks actually performed, or extend validation accordingly. Include the final Table 9 Request in the regression test and state the numerical environment needed for exact comparison.

VERDICT: REVISE
