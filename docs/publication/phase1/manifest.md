# Phase 1 — reproducibility manifest

## Provenance

| Item | SHA-256 |
|---|---|
| Exact September 29 ODI ZIP (authorized local copy) | `f8423531b24183bc2cfc1e3e27f9bd29ad7c4d5a4bdc2469bf681d7fe2f5c5ce` |
| Authorized August 3 local copy | `24bd8b58a384a562f3dd59dbc284cd6b24cc8e4b484051f702f69ba72c5aac8d` |
| September 10 archive, expected but unavailable | `28350ee04a2ee710f959de939eb2240f737e684a2f7f93e00f3c2be26e4f415e` |
| Frozen registry CSV | `294470beb778b0007453a5c3ab0a35f094881bc941eef45bb4e9daa6662960eb` |
| Canonical sorted `ID:SHA-256\n` member mapping, both archives | `5a1b3dcfec4c5d4e369ae79aa6d70722127ec7a5f7b9e92406001a1e4c98fb0a` |
| Team strength CSV, both builds | `7ce4514430738190ab156b516d79c70658aeded3f18032d5ed6def3ec274dcda` |
| Venue history CSV, both builds | `d434cbcc1941dc4e7852788c1251b4ad0b46da5c36c9de6509855af45ec69344` |
| Processed model table CSV, both builds | `8a6330c7974219f690a85188fefdec75562427fb25cb4dab2c1b3784a91aa958` |
| Frozen private release manifest (14/14 listed files verified) | `99574bd3b67b20ee68face49ad58e155c08811b5f6229a9e7b2084b3effdcdcf` |
| Frozen analysis manifest | `5c2a86f8fe549d30d0874a0d598d41334cbdfc308a7e44c9f56d7ef4d75edeee` |
| Frozen QA | `69b8757d311ba4f004d4e04d25596a34c595c53458437a9eabd523e9539e86c6` |
| Frozen primary model parameters | `665035c2bd757a157b36ac59684c3670e3c58a8f280281e890cb13582c3c10e2` |
| Phase 1 exploratory diagnostics JSON | `7f5cfb34a831d6d9f6720342810a5656ccb76a37226b6b2acffb2d1cd493388e` |
| Phase 1 original release manifest | `e19bbb3a186fb42e82069dc2b4d2e3d370becd0439965c0cd2e05ecf11d44c9c` |
| Phase 1 data audit | `7f24b49540dc9467ad4e14e34eaf11ffda21c83e8fa49f5438c7c367e0b727a4` |

Full frozen code/history: `125043a9f14735968bf5da772c326428a7dfa68c` (submission) and `ff5e485707a6b7d9c5718ee0ed5aced61e9508dd` (pre-Phase-1 development). The only source/test changes between these commits are the exploratory runner, August recovery wrapper and exploratory tests. Build and model implementations were not patched for this run.

| Source path relative to repository root | SHA-256 |
|---|---|
| `pyproject.toml` | `536cdb0eafb82cf7900e649897503a091ab3622e15a3057c174b3bb3f5473954` |
| `docs/ssac27_powerplay_tradeoff_protocol.md` | `561dfe063bd5c176c4556217d79bcd3db62716c5dcf0882bb0803577a8b64fe0` |
| `docs/ssac27_tradeoff_statistical_spec.md` | `d84e4288113327ae56e5ab348f933712dc9f13d7af9b993e6d1c781e35a45c6e` |
| `scripts/materialize_ssac27_unlocked_raw.py` | `25c167845b3988700cc84ff34019217c3db6a49dff230da7a3331e94cedeaea5` |
| `scripts/run_ssac27_tradeoff_pipeline.py` | `223d10b33d4ce89c99fcd23e37ac3e65352402f603a8af4e693629856700fe0a` |
| `scripts/audit_ssac27_tradeoff_results.py` | `67383df5ea2c37a784aea629ad371e2ea43975f40d73df2fa27fb263edb05a58` |
| `scripts/release_ssac27_tradeoff_results.py` | `82ca549045a27330ad37d16ae29b8492698d16cd7b54c02b7ba7a9cbce704c99` |
| `scripts/recover_publication_cohort.py` | `278c5225f53ac2d1e642bd8a65ee7d25cbeb2c1aa38aeb1c423e90e404468964` |
| `scripts/run_publication_diagnostics.py` | `48b0f1de808e573f000df62700dc4ae7ea4003af60238f4ad2c4e5f9edbf7fce` |
| `src/odi_powerplay/tradeoff.py` | `820e5b4d2816ed2d68cd1adbc8b4d1744c7ccf855482a7f69da82e28fb30826b` |
| `src/odi_powerplay/modeling.py` | `bcab9bbace2df563c093cf40c8ebc6b849d0eaba48b48264bf67fc88d388221c` |
| `src/odi_powerplay/evaluation.py` | `a99fa60c445248e25b1dc240424fc9a8394b2bc1479dac63c53390c62b7a0cef` |

## Runtime and frozen settings

- CPython 3.11.16 (Clang 21.0.0), Darwin 25.6.0 x86_64, `pip 26.2.1`, `setuptools 84.0.0`, Homebrew `libomp 23.1.1`. Direct project dependencies installed at all declared pins (including NumPy 2.1.3, pandas 2.2.3, scikit-learn 1.5.2, SciPy 1.14.1, statsmodels 0.14.4, XGBoost 2.1.2, matplotlib 3.9.3, joblib 1.4.2); numerical/runtime transitive packages include `threadpoolctl 3.8.0`, `patsy 1.0.2`, `python-dateutil 2.9.0.post0`, `pytz 2026.6`, `tzdata 2026.6`, `pillow 13.0.0`, `contourpy 1.3.3`. This does not establish equality with the historical machine or compiled libraries.
- Analytics environment: `PYTHONPATH=src`, `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `VECLIB_MAXIMUM_THREADS=1`; `MPLBACKEND=Agg` for the SSAC27 run. Dataset builders are deterministic here across both inputs.
- Elo starts at 1500, K=20, prior-20 form and prior-20 venue summaries; updates use strictly earlier dates. 871 matches (1,742 innings) train through 2023, 71 (142 innings) score in previously inspected 2024, 152 locked registry entries counted from metadata only.
- Historical primary: development-only L2 logistic `C=1`, `liblinear`, `max_iter=2000`, explicit reference drop; six run/wicket by first/chase, Elo and venue-history products. Start 47 runs, 1→2 wickets; one-SD local context neighborhoods, ≥20 distinct matches in each stratum and 5th–95th run envelopes. Use the ending-wicket upper bound for the root; bisection interval tolerance 0.01 run.
- Seed `20250905`. Development 1,000 whole-match refits; validation 2,000 fixed-prediction resamples per original specification and complete-case validation. Exploratory 2,000 shared fixed-prediction match resamples, with chase subset following the frozen explicit-target rule.

## Executed checks

- Both raw fingerprints, frozen registry, all 942 allowed per-member hashes (dictionary equality), locked metadata counts, the independently rebuilt strength and venue tables, and byte-for-byte model table identity: passed. Frozen release manifest and 14/14 listed file hashes: passed.
- `scripts/audit_full_cohort_analysis.py`: 942 matches, 1,884 rows, zero structure or powerplay issues and zero forbidden predictors. `scripts/audit_extraction.py --raw-dir data/raw/cricsheet/unlocked_20260929 --n-matches 942`: 52,752 field comparisons, zero discrepancies. `scripts/audit_powerplay_metrics.py`: 942 matches, 1,884 rows, zero issues. [Focused aggregate integrity checks](data-integrity.md) also ran.
- `scripts/run_ssac27_tradeoff_pipeline.py`: passed, 1,000/1,000 valid development refits; all eight original validation models and the complete-case sensitivity each completed 2,000/2,000 resamples. `scripts/audit_ssac27_tradeoff_results.py` with the exact September raw manifest: passed (0 issues; max finite-root probability residual `3.01568259943874e-5`). `scripts/release_ssac27_tradeoff_results.py` built the 14-file ignored release.
- Frozen/replay SHA-256 comparison: 13/14 exact file matches; data-audit JSON differed only in two path strings. Recursive comparisons of grid, bootstrap ledger, paired contrasts, validation, parameters and sensitivities found zero numerical or structural discrepancies. A separate ledger check used `statistics.quantiles(..., n=40, method='inclusive')` and counted non-null values for each primary fixed-run contrast and point-eligible root; counts and percentile endpoints agreed within `1e-12`.
- `scripts/run_publication_diagnostics.py` with 2,000 resamples: passed; tracked progress values and uncertainty endpoints match at their printed precision.
- `.venv/bin/python -m unittest discover -s tests -v`: **193 passed**. `.venv/bin/python -m compileall -q src scripts` and `.venv/bin/python -m pip check`: **passed**. No regression code changes. The 193 include six exploratory tests and 17 `test_ssac27*` tests.

Private outputs are under ignored `artifacts/publication_exploratory/phase1/`. Raw snapshots, registry-derived member-level manifests, tables, predictions, modeled parameters and generated figures are not included in the commit. [Replay commands](README.md#replay-in-an-isolated-clone) and [reconciliation](reconciliation.md) specify the analysis and whether each conclusion is based on byte, numerical or published-precision comparison.
