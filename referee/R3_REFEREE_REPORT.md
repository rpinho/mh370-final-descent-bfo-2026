# Round 3 referee report on MH370 final-burst vertical speeds

| R2 requirement | Status | Round 3 evidence |
|---|---|---|
| 1. FATAL omission conclusion | Resolved | Both documents give all three conditional maxima, the nine W3 Request-only cases and the prior-only baseline. The universal second-burst and joint conclusions now require the Acknowledge. |
| 2. Numerical language and table scope | Resolved | E-g is distinguished from E-7, the 36 displayed single-burst cases from the 108 stored, boundary placement from quadrature, and underflow from measured probability. The two H-path changes are attributed to the grid. The mismatch conclusions are case-specific. |
| 3. Provenance and metadata | Resolved | Conditional title, limited validation evidence, control inventory and concurrent v2 runs, quotation notices, source hashes and revised timeline are present. |
| 4. Replay guarantees | Resolved | README specifies versions, comparison coverage and exclusions. The runner invokes the new final Request regression. |

## Executive assessment

**Accept as a conditional replication.** The strongest result is the dependence on a single observation. With normal navigation inputs, the stipulated noise tails and an Acknowledge offset that is zero or positive, −2 Hz gives very little posterior support for a vertical speed at or above −3,000 ft/min. Removing that observation leaves the second speed at its prior. Under W3 the Request alone actually increases the odds of meeting the threshold twice. The corrected release communicates this distinction. No release-blocking scientific defect remains.

The unpublished comparison is ancillary. The printed point estimates agree to the stated accuracy, but one interval protrudes beyond the authors' interval. I cannot authenticate the other analysis from this bundle. The verdict gives it no evidential weight.

## (a) Freeze and amendments

TIMELINE places the geometry probe at 09:38:15, the freeze at 09:39:32, C1 at 09:40:37, control completion at 09:57:25 and the first posterior thereafter. The probe computes geometry without fitting either final frequency. C1 uses data-derived bounds. The values and published conclusions were known. This supports a self-reported design before fitting. The copied files cannot establish priority, execution times or an immutable preregistration.

D1 restarts jobs with fixed seeds. D2 retains the target but changes the numerical sample (40,000 planned, 200,000 attempted, 100,000 retained). P1 introduces H-path after results. Comparing both versions of descent.py confirms that D3 changes inference through the earlier velocity direction and the support and threshold discretisation. It also adds W1c, omissions and numerical checks. Seeds, trial counts and diagnostics changed. The t₄-under-W1 and planted W1/W2 cases were dropped. The revised campaigns started 24 seconds apart. The numerical decision bands survived. D4 concerns presentation and a regression test. Neither the inference code nor the runner takes Antigravity values as inputs. Reading that work after computing v2 is author-reported. There is no independent D3 snapshot here to certify byte history.

## (b) Forward model

[Ashton et al., Tables 1, 4, 6 and 9](https://doi.org/10.1017/S037346331400068X) give the earlier 18,040 µs and 252 Hz, the Request timing correction 23,000 − 4,600 = 18,400 µs and the two final frequencies 182 and −2 Hz. **Table 9 has only one 00:19 prediction.** At 34.7°S, 93°E, southbound at 829 km/h and 10.7 km, the replay gives −715.0 + 51.9 + 102.1 + 705.2 − 38 + 150 Hz, versus the printed −717 + 52 + 102 + 708 − 38 + 150. The unrounded model sum is 256.187 Hz, residual −74.187 Hz. The exact arc at this latitude and height is at 93.293°E. Bias and satellite/AFC corrections are inputs, so agreement tests implementation.

Let n and n₀ point from aircraft to actual and nominal satellite, u be local up, h horizontal velocity and vₛ satellite velocity. Uplink plus compensation in SI is (fᵤ/c)[n·(h + u v − vₛ) − n₀·h]. Downlink has no aircraft velocity. The derivative per ft/min is (fᵤ/c)0.00508(n·u), positive. Affinity is exact conditional on this geometry and first-order model. The code holds height, east/north components and the last −38 Hz correction across eight seconds while advancing horizontal position. Compensation uses actual altitude where Holland Eq. 4 assumes sea level.

The return bearing of a backward leg points forward in time. D3 now uses it directly. The 16-case closure test reaches 1.52 × 10⁻¹² km. Gate path error reaches 0.54 km, bias −495679.1 µs, cruise error 1.35 Hz rounded. The new Request test passes both the 3 Hz source tolerance and 256.19 ± 0.05 Hz regression check.

## (c) Nuisance evidence

* H-wide's independent uniform latitude (20–40°S), height (0–12 km), track and speed (250–520 kt) are modelling choices. Holland's any-track exercise near 500 kt motivates an envelope. H-cond adds the 00:11 pair using 509 seconds of constant-speed great-circle travel, earlier level flight at 10.7 km, 50 µs timing scatter and the selected frequency law. The final Request arc is exact by assumption. [Davey et al., Table 10.1](https://doi.org/10.1007/978-981-10-0379-0) give 29 µs at the earlier epoch and 63 and 43 µs at the last two. The 29 µs sensitivity changes only the earlier timing. H-path confines the state near an example.
* [Holland, §§IV–VI](https://arxiv.org/pdf/1702.02432) supports W0 as the no-drift hypothesis and gives Request excess 17–136 Hz, Acknowledge excess 17–130 Hz and decay 0–6 Hz. Seven log-ons with ground adjustments, different outage durations and a suspect 18:25 Request give limited evidence for a reboot distribution. W1 implies 11–136 Hz for the second offset. The two forbidden triangles occupy 36/714 ≈ 5.04% of its rectangle. W1c rejection enforces all three constraints. Uniform density within them is assumed.
* Ashton §5.3 favours retaining the Request and discounting later bursts. The W2 endpoint 132 Hz subtracts the 18:25:27 prediction of 141 from the 18:25:34 measurement of 273. Neither the sign nor the uniform distribution follows from Ashton. Request-only more closely follows that treatment. W3's ±150 Hz is an assumed bound, with a separate 17–130 Hz second offset. It still conveys information. W-mix weights W0, W1, W2 and W3 equally, excluding W1c.
* Holland's predicted-minus-observed convention explains the −0.18 Hz mean here. E-g adds 1 Hz in quadrature to 4.3 Hz, giving 4.415 Hz. Holland's 2,501 errors and Davey's 3,392 observations are distinct. Davey Table 5.1 gives 4.32 Hz after exclusions and 5.48 Hz with outliers, and the filter uses 7 Hz. The symmetric variance-matched t₄, independent residuals and fixed bias are choices. Ordinary flight statistics cannot establish reboot tail probabilities.

## (d) Independent inversion

I wrote `_referee_audit/inversion.py` without importing package code or results. I linearly interpolated Ashton's last two satellite position and velocity vectors. I solved longitude from the intersection of the WGS84 constant-latitude circle and the range sphere. For backward angle θ = 509 × speed / 6381.7 I rotated unit radius u and unit forward tangent d to u cos θ − d sin θ and d cos θ + u sin θ. This avoids the package bearing routine. Level predictions at the printed positions are 251.811 Hz at 00:11 and 256.183 Hz at the Request, with slope 1.75850 Hz per 100 ft/min for the latter. Holding those last coordinates solely for illustration gives 256.232 Hz at 00:19:37.

I used 262,144 scrambled Sobol points (seed 9281), including offsets and paired error draws. For each burst the inverse is (observed − level − offset − error)/slope. I weighted states by the earlier likelihood divided by the product of slopes, integrated error CDFs over the speed bounds and solved for marginal quantiles. Acceleration uses paired draws restricted to both bounds. Gaussian effective weight count was about 26,629. Results are H-cond E-g with both observations, median [central 95%], in ft/min and g.

| Calculation | Request | Acknowledge | Acceleration | P₁ |
|---|---:|---:|---:|---:|
| Independent W0 | −4192 [−4860, −3527] | −14689 [−15361, −14021] | −0.680 [−0.725, −0.635] | 0.0001990 |
| Released W0 | −4190 [−4865, −3521] | −14688 [−15366, −14016] | −0.680 [−0.725, −0.634] | 0.0001917 |
| Independent W3 | −4194 [−12333, 3951] | −18880 [−22060, −15706] | −0.951 [−1.563, −0.338] | 0.43040 |
| Released W3 | −4210 [−12326, 3963] | −18859 [−22038, −15713] | −0.952 [−1.567, −0.339] | 0.42921 |

Both Gaussian P₂ and P₁₂ are below 10⁻¹². Even the most favourable sampled conditional Gaussian tail, allowing for normalisation, bounds P₂ below 10⁻³⁷⁸ in W0 and 10⁻⁴⁵² in W3. These are sample-based checks on numerical zeros. The continuous W0 P₁ is 3.8% higher than the 100-step result and close to 0.00019927 at step 50. The other differences are small relative to bank variability and grid resolution. With t₄ I obtain W0 P₂ = 1.45761 × 10⁻⁷, W3 P₁₂ = 2.00067 × 10⁻⁸ and W3 Request-only P₁₂ = 0.09460. Treat reported maxima as estimates for the shipped cells.

## (e) Controls

I checked C1 and independently recounted all 5,000 shipped rows with `_referee_audit/verify.py`. The 16 Holland rates follow exactly after rounding the supplied frequency-band arithmetic. At 36°S the model gives 256.749/278.085 Hz and 1.7514 Hz per 100 ft/min. All three latitudes pass both ingredient tolerances. The ungated model envelope is 2,600–14,200 and 13,100–24,400 ft/min.

C2 samples horizontal state, offsets, speeds, errors and earlier observations. Across six matched cells the 18 interval pairs cover 62.0–73.7% and 93.3–97.3%, within the frozen 62–74% and 92–98% bands and marginal 99% binomial bands. W1 H-cond acceleration touches the lower 68% gate. C3 false positives by burst are (3,2), (4,14), (13,13), (7,7) per 300, all ≤5%. The criteria pass at 300 trials. The planned 500-trial design was curtailed. A sample rate of 14/300 does not establish a population upper limit of 5%.

The 200-trial diagnostics genuinely vary some assumptions. Matched W3 is near nominal. Matched mixture second-speed 95% coverage is 91.5%. Matched W1c first-speed coverage is 99.5% with minimum ESS 18.16. W1c fitted by W1 gives 73/97.5% for the first speed. Fitting the mixture to W2 gives 93/99.5%, to W3 only 36/92% and 39/86.5% for acceleration. Shared error at ρ = 0.5 yields 84.5/100% for acceleration. Gaussian fitting to W0 t₄ truth gives 69–74.5% and 94.5–96.5%. Planted −2,500 compatibility is 100/100/100% under W0 and 96/100/92% under the mixture. Reused banks and common generator physics limit these prior-averaged tests. They cannot calibrate a 10⁻⁷ event, validate ADIRU operation or settle the transient law.

## (f) Physics and scope

At 1.754 Hz per 100 ft/min the −184 Hz change implies about −10,490 ft/min change in vertical speed or −53.3 m/s over eight seconds, about −0.68 g. Mean W1 or W1c decay of 3 Hz reduces the magnitude by about 0.011 g. Only the common part cancels. Independent E-g errors contribute about 0.023 g standard deviation to the difference estimate.

In a local force balance this leaves about 0.32 weight upward from non-gravitational forces. Unloading or steep bank makes this plausible in an uncontrolled 777 descent. It is an interval mean, with no unique load factor, attitude or crew state. A linear change between W0 medians consumes about 1,259 ft. Low starting heights can be infeasible, and downward accelerations beyond 1 g require additional downward force. These limitations are acknowledged.

At the threshold, −2 − (248 to 264) + 52.6 gives roughly −197 to −213 Hz of unexplained frequency before noise. This is why the sign and usability of the Acknowledge matter. The current claim addresses two instantaneous speeds, including level flight and climb. A rapid controlled descent need not meet the threshold and later recovery is untested. I find no remaining blanket exclusion of glide in the release conclusions.

## (g) Prior art

“Replication with a conditional sensitivity analysis” is fair. The following checks support the distinction between previously known magnitudes and the present probability calculations.

* The [Independent Group, September 2014, §2.3](https://tmfassociates.com/blog/wp-content/uploads/2014/09/MH370-IG-Further-Progress-Report.pdf#page=5) already inferred about 15,700 ft/min from the last frequency with qualifications. Ashton §§5.3 and 6.3 discuss reliability and vertical movement.
* Davey et al., Chapters 2 and 10, discard both transient frequencies while keeping timing observations. The neither case mirrors that frequency decision only. Its 0.048 joint prior belongs to this analysis.
* The [ATSB November 2016 analysis, Table 2 and simulations](https://www.atsb.gov.au/investigations/ae-2014-054) already used about ±13 Hz and up to 130 Hz drift, obtaining about 3,800–14,200 and 14,600–25,000 ft/min. Some Boeing simulations reached comparable rates and eight-second increases. Some exceeded the simulation database. Holland Tables IV–VII give 2,900–14,800 and 13,800–25,300 and discuss the 0.68 g estimate.
* I read the relevant [ATSB 2017 report pages 99–101, especially note 29](https://www.atsb.gov.au/sites/default/files/investigation-reports/operational-search-for-mh370_final_3oct2017.pdf#page=110). The report uses 2,500–3,000 ft/min as a glide average and gives DST Group ranges of 2,900–15,200 and 13,800–25,300. The 400 ft/min difference from Holland is real. It rejects a range-extending unpowered glide assuming valid ADIRU track and speed at 00:19:37.
* [Iannello in 2017](https://mh370.radiantphysics.com/2017/06/04/mh370-end-of-flight-with-banked-descent-and-no-pilot/) gives 4,000 and 14,400 ft/min in a nominal case. [His 2018 discussion](https://mh370.radiantphysics.com/2018/08/19/end-of-flight-simulations-of-mh370/) identifies five simulations exceeding both 15,000 ft/min and 0.67 g at different times away from the expected log-on.

I found no equivalent joint velocity calculation with these omission and control comparisons in the sources reviewed. The new contribution is a transparent comparison of conditional results. A change of classification under an assumed law supplies no evidence for that law.

## (h) Numerical reconciliation and the new comparison

I parsed every results JSON, checked the per-pair files against the merged entries, verified the ordered quantiles, event odds and single-burst factorisation, and checked the six main rows in each document against the underlying values. All displayed speeds, 95% intervals, accelerations, probabilities and quoted BFs in those tables round correctly. The W0 omission table also agrees. The following are my recomputed maxima over 54 standard cells per row.

| Retained | Maximum P₂ | Maximum P₁₂ | Maximiser of P₁₂ |
|---|---:|---:|---|
| Both | 1.457991 × 10⁻⁷ | 1.998090 × 10⁻⁸ | H-cond W3 t₄ |
| Acknowledge only | 1.458015 × 10⁻⁷ | 3.200521 × 10⁻⁸ | H-cond W0 t₄ |
| Request only | 9/41 | 0.09454259 | H-cond W3 t₄ |

Both P₂ maxima occur under H-cond W0 t₄. They coincide at printed precision. The least negative both-burst upper 97.5th percentile is −13,610.61 ft/min. The R2 FATAL is closed in README and RESULT. For Request alone P₁₂ = P₁ × 9/41. All nine W3 cases are compatible (0.090966–0.094543), with H-cond E-g giving 0.094218 and BF 2.05469. The corresponding mixture gives 0.024165 and W0 gives 0.00004210, rising to 0.003408 with H-wide E-7. With neither, P₁₂ = 81/1681 ≈ 0.04819 and BF = 1. That prior is already below 0.05.

Additional cross-checks follow.

* Frozen-horizontal both-burst P₁ spans 0.000191717–0.0155221 for W0/W2, 0.414396–0.430690 for W3 and 0.106244–0.113463 for the mixture. W1 and W1c peak at 0.0000152493 and 0.0000127253. W0 H-cond gives 0.000191717, 0.00185009 and 0.00828102 in E-g, t₄ and E-7. W1 E-g gives 2.85 × 10⁻¹³. These support the rounded prose.
* Seed spreads for W0, W2, W3 and the mixture are 0.66%, 0.66%, 1.21% and 4.94% by max/min minus one. Maximum median spreads are 144.09 ft/min and 0.005107 g, so 0.005 g is rounded. Earlier timing at 29 µs gives 0.000192376 and shifts the median by 0.88 ft/min. There are 55 joint and second simultaneous zeros. Floor-derived BFs are correctly flagged in the presentation.
* Of 182 cells, 162 are standard, 18 repeat banks or change grid, one changes timing and one drops both. The nuisance block is separate. V1 to v2 medians shift from 24.48°S/97.75° to 29.33°S/127.53°, with new level interval 247.89–263.52 Hz. W0/W2 change from 0.013997 to 0.000191717 in H-cond E-g and 0.00143488 to 0.000958896 in H-path E-7. Only the latter pair isolates the grid. The mixture moves from 0.12161 to 0.11009. Maximum second-median and acceleration shifts are 206.48 ft/min and 0.00302 g.
* Input constants, test tolerances, external literature, historical execution times, R2's independent estimates and private results are not JSON outputs. Where available I checked them against the tests, source material and prior reports. The historical 30/20 run remains author-reported.

**Antigravity.** The unpublished status, shared data and model, and claimed timing are explicit. The tabulated speed differences are 53–228 ft/min using displayed values. The largest central acceleration difference is about 0.02 g. Every listed central estimate falls within the corresponding interval. The W1 interval [−0.694, −0.607] g extends above this analysis's upper endpoint −0.621595 g. Thus “every Antigravity value” is too broad in RESULT and RESPONSE. Different fitting methods may give different intervals. The private files, blinding, implementation and uncertainty definitions cannot be verified. This is a reported cross-check on central estimates only and changes no numerical conclusion.

## (i) Release and reproducibility

I ran the unedited runner in `_referee_audit/replay` with the supplied Python, JOBS=2, DESCENT_NG=3 and DESCENT_ND=2. Real-data banks retained 100,000 draws. Python 3.14.9, NumPy 2.5.5 and SciPy 1.18.1 match ENV.txt. I invoked scripts through nice -n 15, including the parent runner. The host denied setpriority and continued, so effective priority could not be certified. I used at most two computational workers, single-thread numerical settings and batched geometry. Peak memory was not directly measured.

After 42 logged SIGTERM interruptions the runner's retries succeeded. Exit status was 0, all 183 merged entries matched, C1 was byte-identical and all 20 control files matched their prefixes (50 rows total). Separate byte comparisons also matched every per-pair real file, real_all.json, real_table.md and ENV.txt. I recounted the full controls without regenerating all 5,000. The reduced run tests reproducibility of the prefixes only. The advertised exclusions for controls.json, table, metadata and resume hashes are appropriate. Audit evidence is in `_referee_audit/replay.log`, `verify.py`, `verify.log`, `inversion.py` and `inversion.log` under the audit directory.

I inspected active and archived code, metadata, supplied results and release text. The four supplied bytecode files in `code/__pycache__` embed absolute workstation source paths. I found no such paths in release source text, exposed credentials or unrelated personal records. Name, ORCID and repository handle intentionally identify the author. The two SHA-256 values in LICENSE match. It distinguishes original CC BY 4.0 material, Ashton's CC BY 3.0 transcriptions, the BY-NC book, Holland copyright and attributed quotations. Source PDFs and the audit directory, including the environment and extracted text, must remain outside distribution.

## Required fixes

No FATAL items remain. These are editorial and packaging corrections that require no new inference.

1. **NON-FATAL** — In RESULT and the R2 response, limit the Antigravity containment claim to central estimates. Describe independence and blinding as reported. The interval endpoint above is a concrete exception.
2. **NON-FATAL** — Exclude all Python bytecode and cache directories from the release. Four files in the supplied copy contain local paths.
3. **NON-FATAL** — README's method calls 0.22 and 0.048 prior odds. They are probabilities. The corresponding odds are 9/32 and 81/1600. The code and RESULT use the correct odds ratio.

VERDICT: ACCEPT
