# Phase 1 — reproduction of existing exploratory diagnostics

This is a rerun of `scripts/run_publication_diagnostics.py` at `ff5e485`, not a new analysis. The table exactly matches the frozen September 29 SHA-256; raw target extraction used the verified August members, with independently confirmed identical per-member SHA-256 values in September. Training used 2015–2023; scoring used previously inspected 2024 only. No models were selected and no reserved outcomes were accessed.

## Full-cohort models

Both runs used 871 development and 71 validation matches, two innings each. All reported point metrics reproduced at the precision of the [progress note](../2026-12-30_research_progress.md).

| Model | AUC | Log loss | Brier |
|---|---:|---:|---:|
| Context only | 0.5356 | 0.7481 | 0.2722 |
| Runs and wickets only | 0.7395 | 0.6134 | 0.2118 |
| Matched additive | 0.6731 | 0.6656 | 0.2335 |
| Matched four interactions | 0.6770 | 0.6679 | 0.2335 |
| Original six interactions | 0.6626 | 0.6726 | 0.2368 |

The five reported paired AUC and log-loss differences and all their endpoints also matched the published rounding. Brier intervals were executed but not printed in the prior progress note; they are listed here as rerun output, not directly verified historical values. Each cell is A minus B, with a pointwise percentile 95% interval from 2,000/2,000 shared match draws of fixed predictions.

| A minus B | AUC | Log loss | Brier |
|---|---:|---:|---:|
| Matched additive − context only | +0.1375 [0.0625, 0.2119] | −0.0825 [−0.1394, −0.0189] | −0.0386 [−0.0612, −0.0143] |
| Matched additive − runs/wickets only | −0.0665 [−0.1683, 0.0259] | +0.0522 [−0.0286, 0.1449] | +0.0217 [−0.0111, 0.0586] |
| Matched four − matched additive | +0.0040 [−0.0097, 0.0200] | +0.0023 [−0.0074, 0.0124] | −0.00003 [−0.0042, 0.0042] |
| Original six − matched additive | −0.0105 [−0.0262, 0.0063] | +0.0070 [−0.0048, 0.0183] | +0.0032 [−0.0018, 0.0079] |
| Original six − matched four | −0.0145 [−0.0270, −0.0022] | +0.0047 [−0.0044, 0.0137] | +0.0032 [0.0002, 0.0067] |

In this sample the runs-and-wickets features add predictive information relative to context alone; scoring alone leads on point metrics, but its paired comparison to matched additive does not establish superiority. The extra venue interactions showed no improvement. Intervals condition on fitted models and previously inspected 2024, and are not adjusted for multiple comparisons.

## Undefined roots and reference coherence

All 15 undefined primary cells have a positive effective run slope, a negative second-wicket contrast at 47 runs, and a probability at the target-wicket support cap still below the one-wicket reference. This reproduces the beyond-support explanation under the original linear logit, not an estimate of an extrapolated real-world wicket cost. The frozen toss reference is coherent for batting first but impossible for the nine chase cells. Changing only the toss-winner flag reproduces the neutral-Elo/median-venue contrast of −15.6904 → −15.7174 percentage points. That additive intercept shift cancels in a fixed-fit equal-logit root, but not in a probability difference. No toss-corrected root interval or new joint-support check was run.

## Chase target

The target rule retains 916 matches (848 development, 68 validation); three lack an explicit target and 23 lack an explicit 50-over target. A qualifying target equals the first innings total plus one. The two models score the same single chase row per validation match.

| Model | AUC | Log loss | Brier |
|---|---:|---:|---:|
| Chase context and powerplay state | 0.6799 | 0.6534 | 0.2296 |
| Same features plus target | 0.8447 | 0.4923 | 0.1596 |
| Paired difference, 95% interval | +0.1648 [0.0759, 0.2676] | −0.1610 [−0.2852, −0.0384] | −0.0701 [−0.1176, −0.0242] |

All point metrics, paired differences, interval endpoints and 2,000 valid resamples match the published precision. This is evidence about prediction in the target-complete chase subset, not a generalization to curtailed chases or a causal result.

## Artifact boundary

The ignored rerun JSON SHA-256 is `7f5cfb34a831d6d9f6720342810a5656ccb76a37226b6b2acffb2d1cd493388e`; the prior note records `9fa8eb4a6ce39bc942a86b31bfa7af81bea3be6d700b6b2a843e19b75d1ed4d5`. The earlier JSON was not located in the checked private release or among indexed local candidates, so unprinted values cannot be compared directly and the precise cause of byte differences cannot be established. The JSON embeds the observed runtime versions, which differ from those in the prior note. No original source code, estimator, support rule or sample was modified.
