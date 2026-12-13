# Timeline (file-system times, 2026-12-13, local time UTC-5)

Times are the macOS birth and modification times of files in the working directory. This is a self-reported freeze written with the data known: the two BFO values and the published bounds had been read before it. File birth times do not prove when code ran. There is no immutable history or independent timestamp.

| Time | Event | Evidence |
|---|---|---|
| 09:38:15 | Geometry probe written and run (level-flight BFO and sensitivity along the 7th arc; no inference on 182 Hz or −2 Hz) | geom_probe.py birth time |
| 09:39:32 | FREEZE.md written. Never modified afterwards (birth = modification time) | FREEZE.md |
| 09:40:37 | C1 replication result written. C1 uses Holland's BFO bands, which are derived from the real observations, and computes model bounds; it is not a posterior run | results/c1.json |
| ~09:42 to 09:57 | C2/C3 control campaign, including the D1 rerun | runs/*.jsonl, results/controls.json (09:57:25) |
| after 09:57:25 | First real-data computation started (real.py, K = 200,000). It was killed before writing a file; its printed output matches the later cells | session log; STATUS notes |
| 10:06:50 | Earliest surviving real-data file (log of the second attempt) | runs/log_real.txt modification time |
| 10:08:46 | First real-data results JSON | results/real_E-g.json birth time |
| later | H-path sensitivity added (P1), all 45 cells completed, RESULT.md written | FREEZE_AMENDMENTS.md |

On these times, FREEZE.md came before any **posterior** run on the real data, by about 18 minutes. The two real BFO values and the published bounds were known before it was written.

## Revision after referee R1 (D3), same day
| Time | Event | Evidence |
|---|---|---|
| 11:17:55 | R1 report finalised | REFEREE_REPORT.md modification time |
| 11:20:22 | descent.py corrected; closure test written and passing | descent.py modification time, test_closure.py birth time |
| 11:21:14 | v1 code copied to superseded_v1/ | directory birth time |
| 11:21:44 / 11:22:08 | v2 controls and v2 real-data runs started in new directories | runs_v2/, results_v2/ birth times |

The v2 control and real-data campaigns ran at the same time, so the controls-before-real ordering above applies to v1 only.

## Revision after referee R2 (D4), same day
Text and presentation only, plus code/test_table9.py and the "underflow" labels in code/table.py. No posterior or control was recomputed. The independent Antigravity results were read at about 12:15, after the v2 numbers were computed (about 11:50).
