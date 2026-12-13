# Prior art: the final two MH370 BFOs (00:19:29, 00:19:37)

Revised 2026-12-13 after referee R1.
- Read in full by the author: Holland; Ashton; the DSTG book (Davey et al. 2016, local open-access PDF, not redistributed); and the ATSB "Search and debris examination update" of 2 Nov 2016, pp. 8-14 (fetched from the copy the referee linked).
- Not read by the author: the ATSB 2017 final report (WebFetch 403 twice; curl failed with an HTTP/2 stream error), the Independent Group 2014 report, and Iannello 2017/2018. Their entries below come from referee R1's report and are marked [per referees R1 and R2, not verified by the author].

## Holland, I. D. (2017/2018). "MH370 Burst Frequency Offset Analysis and Implications on Descent Rate at End-of-Flight." arXiv 1702.02432; IEEE AES Magazine 33(2), 2018. [read]
- Method: worst-case bounding, not a probability model. Expected level-flight BFO at 00:19 comes from a linear trend through the 19:41 to 00:11 BFOs, extrapolated (≈254 Hz) plus a 6 Hz track-angle adjustment from the 00:11 residual: 260 Hz for a south track, ≈280 Hz for a north track, ground speed ≤ 500 kt. Sensitivity 1.7 Hz per 100 ft/min (elevation 38.8°). BFO noise taken as strictly bounded in [−28, +18] Hz (the extremes of 2,501 in-flight BFOs on 20 prior flights; σ = 4.3 Hz, mean 0.18 Hz).
- Warm-up: from seven 9M-MRO log-ons after SATCOM outages (Table II, Fig. 7 to 8), Holland states three joint constraints:
  - the request BFO is 17 to 136 Hz above the settled value;
  - the acknowledge is 17 to 130 Hz above it;
  - the acknowledge is 0 to 6 Hz below the request.
  The ranges are envelopes inferred from few events, mostly ground log-ons after outages far longer than one minute (his footnote 13). The frozen W1 samples request and decay independently, which gives acknowledge support of 11 to 136 Hz, so about 5% of W1 violates his second constraint. W1c (D3) respects all three. Log-ons 1 to 6 (on the ground) were halved for closed-loop compensation. The first BFO of the 18:25:27 log-on (142 Hz, low C/N0, non-zero BER) is called untrustworthy.
- Results: Hyp. 1 (≈1 min SDU power-off, warm-up applies): 3,900 to 14,800 ft/min at 00:19:29 and 14,800 to 25,300 at 00:19:37. Hyp. 2 (no warm-up): 2,900 to 6,800 and 13,800 to 17,600. Outer bounds (Table VII): 2,900 to 14,800 and 13,800 to 25,300. Downward acceleration ≈ 0.68 g from the bound mid-points; he says other reasonable pairings give similar values.
- Not done: no probability for a glide, no propagation over position along the arc (one crossing point; the curve is said to be "relatively insensitive"), no coverage check, and no treatment of Ashton's reading that the request BFO is the reliable one.

## Ashton, C. et al. (2015). "The Search for MH370." J. Navigation 68(1), 1-22, DOI 10.1017/S037346331400068X. [read]
- Table 9: for the example path (34.7°S 93.0°E, track 180°, 829 km/h) the predicted level BFO at 00:19:29 is 256 Hz against the measured 182 Hz, an error of −74 Hz. §6.3 says the errors at 16:42, 16:55 and 00:19 "are thought to be due to vertical movement of the aircraft".
- §5.3: on other flights the BFOs right after log-on were inconsistent, *except* the first message (the Log-on Request), which "did provide a consistent and accurate BFO measurement". Ashton keeps the 18:25:27 and 00:19:29 requests and discounts 18:25:34 to 18:28:15 and the 00:19:37 acknowledge. This is the opposite of Holland's treatment of 18:25:27, and it is prior W2 in FREEZE.md. Ashton gives neither a sign nor a distribution for the final acknowledge's error. W2's one-sided U[0, 132] Hz law is this analysis's assumption: 132 Hz compares 18:25:34 with a level prediction at 18:25:27.

## ATSB (2016). "MH370 – Search and debris examination update." AE-2014-054, 2 Nov 2016, pp. 8-14. [read]
- Same structure as Holland, labelled "an approximate guide":
  - expected level-flight BFO ≈ 260 Hz from the 18:39 to 00:11 trend, with direction adding up to about 20 Hz, so 260/280 Hz south/north;
  - BFO error ±12.9 Hz, i.e. ±3 × 4.3 Hz, "a conservative choice";
  - maximum OCXO warm-up drift ≈ 130 Hz, "negligible" if the power interruption was short; the 9M-MRO SDU shows a decaying warm-up, so values shortly after power-up are above steady state;
  - sensitivity −1.7 Hz per 100 ft/min.
- Table 2 boundary cases: ≈ 3,800 to 14,200 ft/min at 00:19:29 and ≈ 14,600 to 25,000 ft/min at 00:19:37.
- Boeing engineering-simulator end-of-flight runs:
  - some reached descent rates, and 8-second increases in descent rate, equal to or above those from the BFOs;
  - some showed phugoid motion, and some went outside the simulation database.
- Already an explicit official analysis of the two final BFOs as a descent indicator, including the warm-up nuisance.

## ATSB (2017). "The Operational Search for MH370." AE-2014-054, 3 Oct 2017, pp. 99-101. [per referees R1 and R2, not verified by the author]
- Uses 2,500 to 3,000 ft/min as the average for a range-extending glide.
- Cites DST Group for 2,900 to **15,200** ft/min at 00:19:29 and 13,800 to 25,300 ft/min at 00:19:37. Note the 400 ft/min difference from Holland's published 14,800.
- p. 101 n. 29: rejects a range-extending unpowered glide, assuming valid ADIRU track and speed inputs to the compensation at 00:19:37.
- So the operational conclusion "no range-extending glide" is already explicit, and it carries the same compensation (ADIRU) assumption as this analysis.

## Independent Group (Sept 2014), Further Progress Report §2.3. [per referees R1 and R2, not verified by the author]
- Inferred about 15,700 ft/min from the last BFO and flagged the uncertainty in that interpretation.

## Iannello (June 2017; Aug 2018). [per referees R1 and R2, not verified by the author]
- 2017: about 4,000 and 14,400 ft/min at one nominal state, with a discussion of banked descent.
- 2018: five of ten Boeing cases reached both 15,000 ft/min and 0.67 g, at other times than the log-on epoch.

## Davey, S., Gordon, N., Holland, I., Rutten, M., Williams, J. (2016). "Bayesian Methods in the Search for MH370." SpringerBriefs, open access (CC BY-NC 4.0), DOI 10.1007/978-981-10-0379-0. [read]
- Final BFOs: **not used**. Ch. 2 (Table 2.1 and text) says the log-on messages at 18:25 and 00:19 "contain BFO measurements but the equipment was not in steady state", and that the values "were deemed to be unreliable at these times and cannot be used". Table 10.1 marks the BFOs at 00:19:29 (R600) and 00:19:37 (anomalous R1200) as unusable. §10.3 says the BFO "has been discarded at 18:25 and 00:19". The book makes no estimate of vertical speed or acceleration at 00:19. It keeps both final timing (BTO) observations despite their inconsistent residuals. The descent enters only as the ATSB-defined end-of-flight kernel (§10.5: a uniform disc of 15 nm with a 30 nm Gaussian fall-off, citing flight-simulator studies of uncontrolled descents).
- It treats the two 00:19 BFOs alike. It does not separate request from acknowledge, and it does not take up Ashton's §5.3 point that the Log-on Request is reliable.
- BFO noise (§5.3, Table 5.1, Fig. 5.5): 20 prior flights, 3,392 in-flight BFO errors, climb and descent excluded. In-flight std 5.48 Hz with outliers and 4.32 Hz without (means 0.11 and 0.18 Hz). The filter uses 7 Hz "to be conservative and allow for potential variation in the bias". The BFO bias is a per-flight unknown constant with a 25 Hz prior std. The compensation ignores vertical velocity (§5.3), as this model assumes. These figures support the three noise models used here: 4.4 Hz (E-g), the t4 tails, and 7 Hz (E-7).

## What is left for this check (after R1)
- The descent conclusion is not new: the ATSB 2016 update, Holland 2017 and the ATSB 2017 final report all draw it, and the IG and Iannello reached similar magnitudes.
- What remains is a reproducible, conditional sensitivity analysis:
  - posteriors in place of boxes, on stated priors;
  - one BFO, the other, or neither used, with Bayes factors against the prior-only baseline;
  - a coverage check of the code against planted cases.
- None of this is new evidence about the hardware.
- No source reviewed (by the author or by R1) reports a joint velocity posterior with this set of controls.
