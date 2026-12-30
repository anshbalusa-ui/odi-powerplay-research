# Phase 1 — numerical reconciliation

Comparators: the tracked [numeric handoff](../../ssac27_numeric_handoff.md) and its hash-verified private release, not the invalid pilot or the unrecovered September 10 source. Probability differences are percentage points (pp); roots and caps are added runs. Intervals are pointwise 95% match-bootstrap percentiles. A dash is **undefined**, not zero.

## All 18 primary contexts

At 47 runs, the fixed-run contrast is `p(47, 2 wickets) − p(47, 1 wicket)`. Elo states are approximately −107.473, 0 and +107.473; prior-venue mean powerplay-run states are 43.141, 47.908 and 53.014. The upper cap is taken from the ending-wicket stratum. All fixed-run cells pass the frozen local baseline support criterion.

The frozen and rerun context files are byte-identical, so the table displays each common value once. The same exact result extends to all 54 cells in the three transitions.

| Innings | Elo | Venue scoring | Fixed-run Δ pp [95% interval] | Cap | Added runs |
|---|---|---|---:|---:|---:|
| First | Weaker | Low | −9.493 [−15.194, −5.362] | 8.900 | — |
| First | Weaker | Median | −10.327 [−15.645, −6.750] | 11.000 | — |
| First | Weaker | High | −11.228 [−17.045, −7.265] | 11.050 | — |
| First | Neutral | Low | −9.647 [−14.730, −5.610] | 11.000 | — |
| First | Neutral | Median | −10.505 [−15.473, −7.215] | 12.350 | — |
| First | Neutral | High | −11.424 [−16.783, −7.783] | 12.150 | — |
| First | Stronger | Low | −8.998 [−15.174, −3.371] | 13.400 | — |
| First | Stronger | Median | −9.814 [−15.858, −4.819] | 19.150 | 14.143 |
| First | Stronger | High | −10.681 [−17.256, −5.845] | 17.950 | 13.248 |
| Chase | Weaker | Low | −14.590 [−20.701, −10.460] | 24.000 | — |
| Chase | Weaker | Median | −15.453 [−21.452, −11.614] | 23.650 | — |
| Chase | Weaker | High | −16.381 [−22.815, −12.194] | 18.400 | — |
| Chase | Neutral | Low | −14.843 [−20.122, −11.340] | 31.400 | — |
| Chase | Neutral | Median | −15.690 [−20.614, −12.698] | 30.100 | — |
| Chase | Neutral | High | −16.593 [−21.968, −13.531] | 28.950 | — |
| Chase | Stronger | Low | −13.902 [−19.693, −9.255] | 32.800 | — |
| Chase | Stronger | Median | −14.671 [−20.187, −10.378] | 31.550 | — |
| Chase | Stronger | High | −15.483 [−21.572, −11.138] | 31.400 | 29.763 |

| Context | Frozen root → rerun root | Conditional 95% interval, both | Root-valid fits / 1,000, both |
|---|---:|---:|---:|
| First, stronger Elo, median venue | 14.143 → 14.143 | [4.124, 18.450] | 735 |
| First, stronger Elo, high venue | 13.248 → 13.248 | [4.713, 17.481] | 758 |
| Chase, stronger Elo, high venue | 29.763 → 29.763 | [13.844, 30.934] | 563 |

All 15 dashes mean `no_bracketed_nonnegative_root`. The 0→1 transition has six bounded roots and the 2→3 transition has none (15 unbracketed, three under-supported). For root differences, 43/45 comparisons are point-ineligible; the remaining two are first minus chase (stronger Elo, high venue), −16.516 runs with 476 jointly valid refits, and median minus high venue (first innings, stronger Elo), +0.895 runs with 703 jointly valid refits. Both intervals are undefined under the frozen ≥800/1,000 gate. The analogous neutral-Elo/median-venue **fixed-run** first-minus-chase contrast is +5.185 pp [−0.457, 11.182], with 1,000 jointly valid refits.

The development run completed **1,000/1,000 refits, no failures**. The ledger and all 90 paired records (45 fixed-run and 45 root-difference statuses) match exactly; the individual primary root/fixed-run intervals and counts above were independently recomputed from the replay ledger. Independent final fit checks give a maximum root-probability equality residual of **0.000030156826**, within the original `1e-4` QA bound. This residual is from bounded numerical solving, not a difference between releases.

## Temporal validation

The metrics, interval endpoints, calibration summaries and reliability bins for all eight specifications agree exactly with the frozen machine-readable results. The 2024 sample was temporally held out from fitting but previously inspected.

| Original specification | Frozen AUC → rerun AUC | 95% AUC interval, both | Log loss, both | Brier, both | Accuracy ≥0.50, both | Calibration slope, both |
|---|---:|---:|---:|---:|---:|---:|
| Additive benchmark | 0.6737 → 0.6737 | [0.5554, 0.7764] | 0.6650 | 0.2335 | 0.5986 | 0.568 |
| Four-term innings/Elo | 0.6784 → 0.6784 | [0.5606, 0.7810] | 0.6669 | 0.2334 | 0.6127 | 0.557 |
| Six-term primary | 0.6626 → 0.6626 | [0.5461, 0.7681] | 0.6726 | 0.2368 | 0.5986 | 0.536 |
| Prior-20 strength | 0.6713 → 0.6713 | [0.5509, 0.7737] | 0.6693 | 0.2342 | 0.5986 | 0.558 |
| Boundary/dot sensitivity | 0.6701 → 0.6701 | [0.5503, 0.7729] | 0.6672 | 0.2352 | 0.5845 | 0.557 |
| Three-knot run spline | 0.6570 → 0.6570 | [0.5370, 0.7626] | 0.6755 | 0.2378 | 0.5845 | 0.524 |
| Random Forest | 0.6465 → 0.6465 | [0.5304, 0.7493] | 0.6717 | 0.2394 | 0.5845 | 2.865 |
| XGBoost | 0.6237 → 0.6237 | [0.5049, 0.7374] | 0.7271 | 0.2549 | 0.5986 | 0.356 |
| Complete-case primary (64 matches) | 0.6414 → 0.6414 | [0.5173, 0.7598] | 0.6981 | 0.2457 | 0.5781 | 0.445 |

Every specification completed **2,000/2,000 fixed-prediction match resamples**, including the complete-case sensitivity. The latter retains 742 matches (1,484 innings) and excludes 200 matches (400 innings) from the original cohort. The spline's development knots are 31, 47 and 68. For the primary, calibration intercept is −0.016874 [−0.091666, 0.042397] and slope 0.536120 [0.168265, 1.008360]. Independent QA recomputed the primary predictions, metrics and all 2,000 interval draws. Primary point metrics still do not show predictive improvement over the comparators.

## Discrepancy classification

| Comparison | Frozen vs rerun | Classification |
|---|---|---|
| 14 files listed by the SSAC27 release manifest | 13 byte-identical, including analysis manifest, all estimates/ledgers, primary parameters, validation predictions/metrics, rendered figure and statistical QA. | No numerical, substantive or detected implementation discrepancy in the corrected results. |
| `data_audit.json` and consequent release manifest | Only the `input` and `issues_output` path strings differ in the data audit; all findings agree. Thus the release manifest changes only its hash entry for that file. | Run-location metadata; not a data or statistical difference. |
| Historical numerical handoff vs original replay | All numerical claims shown there match its rounding. The 2024 heading “Untouched” is not supported by the research history. The earlier 2,000-development-refit specification sentence does not describe the corrected run. | Reporting/protocol-history discrepancies, not re-estimation errors; preserve historical files, supersede these readings. |
| Prior exploratory output vs exploratory replay | All tracked point estimates and reported interval endpoints reproduce at printed precision. Versions embedded in the replay JSON differ from versions reported previously. The original JSON was not available to identify other byte-level differences. | Reported-precision agreement only. Do not attribute unobserved numeric differences to software. |

The byte agreement is stronger than a numerical tolerance comparison for the corrected release. It does not imply statistical validity outside the frozen scope or recover the earlier archive.
