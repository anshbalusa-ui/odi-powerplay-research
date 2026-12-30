# Independent ODI research — first post-submission empirical milestone

**Ansh Balusa | 30 December 2026 | exploratory follow-up, not SSAC27 results**

The project continues as independent research. The historical submission, its frozen model and reported uncertainty are preserved on main at 125043a9f14735968bf5da772c326428a7dfa68c. This note reports newly executed work; it does not rewrite either the original results or the manuscript draft. All comparisons use previously inspected 2015–2024 data, never 2025+ outcomes. No individual-match data, predictions, original restricted artifacts or model binaries are published here.

## 1. Reproduction breakthrough

Recovered the user's previously saved Cricsheet file `odis_json (2).zip` (August archive). Its archive hash differs from the September 29 source, but each of the 942 selected members was read only through the frozen 2015–2024 registry and matched the documented aggregate member mapping. The original September ZIP containers are still unavailable.

| Check | Verified |
|---|---|
| Saved August ZIP SHA-256 | `24bd8b58a384a562f3dd59dbc284cd6b24cc8e4b484051f702f69ba72c5aac8d` |
| Frozen registry SHA-256 | `294470beb778b0007453a5c3ab0a35f094881bc941eef45bb4e9daa6662960eb` |
| 942-member mapping SHA-256 | `5a1b3dcfec4c5d4e369ae79aa6d70722127ec7a5f7b9e92406001a1e4c98fb0a` |
| Rebuilt model table SHA-256 | `8a6330c7974219f690a85188fefdec75562427fb25cb4dab2c1b3784a91aa958` (exact match) |
| Cohort | 942 matches, 1,884 paired innings; 871 development/71 temporal validation |
| Data audit | 0 issues, 0 forbidden predictors; no locked outcomes loaded/scored |
| Local tests | 17 existing SSAC27 tests and 6 new tests passed |

The recreated table is byte-identical to the documented model table from September 29. The three original primary run-equivalent point estimates round to 14.143, 13.248 and 29.763 runs; 3/18 roots and all three original model AUC/log-loss/Brier values reproduce to the previously reported precision. The 0→1 and 2→3 sensitivities also reproduce their counts (6 and 0). The full original 1,000 development bootstrap and all original validation diagnostics have **not** yet been rerun here. Runtime dependencies differ from the frozen package pins (Python 3.12.16, numpy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, scipy 1.17.0). Therefore this is exact input-table recovery and numerical point-estimate replication, not a byte-identical reproduction of the entire historical analysis release.

## 2. New exploratory experiment A: what does powerplay scoring add?

All specifications fit on the same 871 development matches (1,742 innings) and evaluate on the same 71 temporally held-out 2024 matches (142 innings). The period was inspected in previous research; this is not independent external validation. Models use the existing fixed L2 logistic settings and development-fitted preprocessing. The new matched additive and four-interaction specifications retain the venue-history main effects of the six-interaction specification, so comparisons no longer mix main-effect inclusion with interaction inclusion. Context-only excludes current powerplay runs/wickets; score-only uses just those two variables.

| Model | 2024 AUC | Log loss | Brier |
|---|---:|---:|---:|
| Context only | 0.5356 | 0.7481 | 0.2722 |
| Runs and wickets only | 0.7395 | 0.6134 | 0.2118 |
| Matched additive | 0.6731 | 0.6656 | 0.2335 |
| Matched four interactions | 0.6770 | 0.6679 | 0.2335 |
| Original six interactions (matched main effects) | 0.6626 | 0.6726 | 0.2368 |

Higher AUC and lower log loss/Brier are preferable. All paired differences below use the same 2,000 match-cluster draws of fixed predictions (seed 20250905), both innings retained per sampled match. These are pointwise exploratory 95% percentile intervals, not multiplicity-adjusted tests, and reflect validation-sample uncertainty conditional on fitted models.

- Matched additive minus context-only: AUC +0.1375 (95% interval +0.0625 to +0.2119); log loss −0.0825 (−0.1394 to −0.0189). This supports incremental predictive information from runs and wickets in this temporal comparison.
- Matched additive minus score-only: AUC −0.0665 (−0.1683 to +0.0259); log loss +0.0522 (−0.0286 to +0.1449). The score-only model is strongest by these point metrics, but the paired intervals include zero; no established superiority or model selection is claimed.
- Matched four minus matched additive: AUC +0.0040 (−0.0097 to +0.0200); log loss +0.0023 (−0.0074 to +0.0124). No demonstrated incremental improvement.
- Six minus matched additive: AUC −0.0105 (−0.0262 to +0.0063); log loss +0.0070 (−0.0048 to +0.0183). Six minus matched four: AUC −0.0145 (−0.0270 to −0.0022); log loss +0.0047 (−0.0044 to +0.0137). The extra venue interactions do not improve these point metrics; the AUC interval vs matched four excludes zero but is exploratory and conditional on the already-inspected 2024 sample.

## 3. New exploratory experiment B: why 15 roots were undefined

Recomputed frozen point predictions and examined the sign of the effective run slope and the probability gap at the supported second-wicket upper run limit. In **all 15** of the undefined primary cells, the fitted run slope is positive, the second wicket lowers modeled probability at 47 runs, and modeled probability remains below its one-wicket reference at the upper support cap.

Thus the original missing roots are explained by a crossing beyond the prespecified support boundary in the fitted linear-logit model, not negative scoring returns or absent support at the starting reference. No numerical extrapolated wicket prices are reported. This diagnostic is conditional on the original fitted model; it does not show that compensation is impossible in real matches.

At the synthetic reference, toss decision is field and batting-team toss-winner flag is 0. That combination is coherent for batting first but not for chasing. Correcting just the logically determined toss-winner flag in the nine chase contexts changes the fixed-run contrasts; neutral Elo/median venue changes from −15.6904 to −15.7174 percentage points. The original fixed-run estimates remain archived. This repair does not establish joint support for the other fixed nuisance controls. The equal-probability root is invariant to this additive-only toss-winner intercept adjustment for a fixed linear-logit fit; no new root interval is asserted.

## 4. New exploratory experiment C: chase-target context

Derive the target from the explicit Cricsheet second-innings target field only when it agrees with the first-innings total plus one and is explicitly a 50-over target. It is known before the chase, and no second-innings final scores or post-powerplay features are included. All raw files are individually hash-verified against the recovered unlocked mapping before reading. Of 942 original matches, 916 meet the target rule (848 development, 68 2024 validation); 3 are missing an explicit target and 23 lack an explicit 50-over target. The original sample and original analyses are unchanged.

Two chase-only models with identical context and first-ten-over features, preprocessing and fitting settings were compared on these identical 68 validation matches (one chase row per match). The second adds only the numeric target, avoiding the deterministically related required-run-rate variable. No model selection was conducted.

| Chase-only model | AUC | Log loss | Brier |
|---|---:|---:|---:|
| Context and powerplay state | 0.6799 | 0.6534 | 0.2296 |
| Same features + match target | 0.8447 | 0.4923 | 0.1596 |

The paired AUC change is +0.1648 (95% pointwise match-resample interval +0.0759 to +0.2676), log loss change −0.1610 (−0.2852 to −0.0384), and Brier change −0.0701 (−0.1176 to −0.0242), all 2,000 valid fixed-prediction match resamples. This is promising exploratory evidence that target context is important for interpreting chase powerplays. It is not a causal batting-policy result, a new context-dependent wicket-price result, or evidence of independently validated predictive performance. The chase-only sample is not the same as the full two-innings validation sample and their AUCs should not be directly compared.

## 5. How to rerun locally

Run from the publication-development branch with an authorized private copy of the August archive. No archive is uploaded to Git. The scripts fail closed on wrong registry, archive, mapping or model table hashes. Re-run in a disposable clone; legacy build scripts write their standard ignored local paths. Do not run them over any previous locally frozen artifacts.

```bash
export PYTHONPATH=src
python scripts/recover_publication_cohort.py \
  --archive "/path/to/odis_json (2).zip" \
  --output-dir data/raw/cricsheet/publication_recovered
python scripts/build_clean_dataset.py --input-dir data/raw/cricsheet/publication_recovered
python scripts/build_team_strength.py
python scripts/build_venue_conditions.py
python scripts/build_model_table.py
python scripts/audit_full_cohort_analysis.py
python -m unittest discover -s tests -p 'test_ssac27*.py'
python -m unittest discover -s tests -p 'test_publication_diagnostics.py'
python scripts/run_publication_diagnostics.py \
  --input data/processed/model_team_innings.csv \
  --raw-dir data/raw/cricsheet/publication_recovered \
  --output artifacts/publication_exploratory/new-run/diagnostics.json
```

Full exploratory output uses aggregate summaries only and is kept ignored pending the project's rights review. Two independent invocations produced identical diagnostic contents apart from the corrected metadata key for fixed-prediction resamples. The final run output SHA-256 is `9fa8eb4a6ce39bc942a86b31bfa7af81bea3be6d700b6b2a843e19b75d1ed4d5`. Note that other software versions may differ slightly.

## 6. Next research decision

The empirical results motivate focusing on par/target pressure rather than adding arbitrary complexity. Define a chase-specific support-aware run–wicket exchange-rate framework incorporating target pressure; then compare it to a separate first-innings model. Predefine target-context grids, use coherent observed reference states and rolling-origin development validation, and evaluate uncertainty of state-specific roots under nonlinear run/wicket response. Preserve the fixed historical reference and the 2025+ outcome lock until a separately authorized future validation protocol is finalized.

Do not use these exploratory estimates to make batting action recommendations: a model predicting outcome conditional on observed scoring does not identify the causal effect of a strategy. Review the data license, permissions and immutable archive availability before any public data release.
