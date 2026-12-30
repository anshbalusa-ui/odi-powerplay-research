# Proposed post-SSAC27 exploratory analysis plan

**Status: proposed, not run, not a preregistration of the historical study.** Date: 2026-12-30. The original corrected SSAC27 main commit 125043a9f14735968bf5da772c326428a7dfa68c, results, model, evidence files and abstract remain immutable for this publication development. The author must approve a separately versioned analysis protocol and source before any new fitting. No new estimates are asserted here. Do not access the 2025+ outcome lock or add pitch outcomes under this plan.

## Stage 0 — reproduction and integrity (blocking)

1. Recover the Sept 29 exact archive SHA-256 f8423531b24183bc2cfc1e3e27f9bd29ad7c4d5a4bdc2469bf681d7fe2f5c5ce and frozen registry. Record file provenance, permissions and hashes without extracting locked members. The earlier Sept 10 source remains a distinct unavailable version. If the archived version cannot be recovered, stop exact reproduction; separately propose an amended source including selection and history reconciliation. Do not silently substitute the current download.
2. Obtain the ignored original numerical release if accessible and authorization permits; verify the source, analysis/table, QA and release hashes against the numerical handoff. Obtain permission for redistributing exact frozen inputs, or a permitted immutable unlocked subset with a documented provenance chain. Cricsheet's October 2026 [license announcement](https://cricsheet.org/article/licensing-and-venues-registry/) postdates archive retrieval; confirm applicability and attribution with the provider.
3. Run the original code at the pinned submission commit in an isolated environment, record package/platform versions, and reproduce 942 matches, 871/71 split, 1,884 rows, the three roots and 15 undefined cells, probability contrasts, paired status, and performance metrics with documented numerical tolerances. Run all tests. Record divergences rather than patching old files.
4. Inventory registry-selection rules, per-year/team series coverage, and history availability using unlocked inputs. Separate selection of the original registry from the within-registry eligibility check.

## Stage 1 — most important new diagnostics

All items below are **exploratory follow-up**, even if specified now; 2015–2024 outcome history is already known. Use only the approved unlocked cohort; keep original results as a named comparator, not a target to match. Model development, preprocessing, support and choice of complexity must use development data only. Evaluate 2024 as a previously inspected temporal set, not a fresh test.

| Question | Proposed comparison | Required evidence |
|---|---|---|
| How much information do runs/wickets add? | Context-only; runs+wickets-only; same-main-effects additive/four/six interaction models | Paired AUC, log loss, Brier and calibration with common rows; paired differences with whole-match intervals. |
| Are context predictions coherent? | Compare original synthetic reference with logically compatible toss/innings states and empirical averaging over observed eligible contexts. | Explicit compatibility test; support counts; original-vs-revised predicted probabilities and roots. |
| Why do 15 roots fail? | Retain the original support rule and classify each undefined root by effective slope, bracketing, and upper bound. Compare analytic latent root where defined to numerical equality and local envelope. | All 18 context rows, both neighborhood counts, bound, sign of the run slope and target shortfall; no out-of-support estimate promoted as a real price. |
| Is a linear logit enough? | Compare original linear terms against prespecified nonlinear run terms, nonlinear/categorical wicket terms, and a limited run-by-wicket term. | Development rolling-origin diagnostics, calibration, support and conditional root availability. No outcome-guided grid changes. |
| Is chasing context sufficient? | In a separate chase-specific analysis add the known first-innings target and required run rate at the 10-over landmark, after validating their timing and extraction. | Explicit information availability, common cohort and comparisons; no use of final chase totals as features. |
| Is uncertainty adequately represented? | Compare match-level intervals with series or chronological-block resampling, where metadata and cluster counts permit. Quantify conditionality of feature histories and support estimates. | Count actual independent clusters, justify assumptions and persist failed refits. Sensitivity results only. |

## Stage 2 — reporting and uncertainty

- Fix an additive baseline and primary exploratory comparison before model fitting. Use rolling-origin development folds with whole-match groups and timeline-appropriate history. Development-only complexity selection must be recorded, not retroactively described as part of the original specification.
- Reproduce and report both old and new models under distinct identifiers. Keep paired metrics on the same data where feasible, and report complete-case differences separately.
- Record all context cells and all relevant pairwise comparisons; distinguish pointwise intervals from any newly proposed family-level inference. Do not condition on favorable effects or suppress unstable roots. For exploratory support sensitivities, declare candidate thresholds before scoring and report all tested rules; never replace the original threshold to increase the number of finite roots.
- For future visualizations, plan a 2-by-9 fixed-run interval display and separate bounded-root panel with explicit undefined markers, root-valid refit counts and local support ceilings. Plot calibration with bin counts and reference line. Provide publication-quality caption, units, sample counts, and machine-readable source table after clearance. Do not publish the restricted original PNG or fabricate absent cells.
- Maintain a run-level manifest (source hash, parent commit, specification version, date, split counts, RNG seed, environment, artifact hashes, author-approved changes, rights state). Store outputs under a distinct ignored local path such as artifacts/publication_exploratory/<run-id>/, never artifacts/ssac27_tradeoff/ or artifacts/abstract/. Keep validated aggregate public results separate and clearly labeled.

## Stage 3 — independent validation (not authorized here)

A genuinely fresh temporal assessment would materially strengthen publication, but 2025+ remains locked. Before requesting separate authorization: freeze estimand, model and preprocessing, complete the development diagnostics, establish immutable source and data-rights permissions, choose scoring and uncertainty rules, document any prior exposure, and obtain independent methodological review. Do not infer result direction or performance. If the boundary cannot be maintained, report the limitation rather than call previously seen data untouched.

## Publication gates

- [ ] Frozen release exact replication or transparent failure with reason.
- [ ] Dataset eligibility and immutable availability documented; data licensing/attribution cleared.
- [ ] Coherent reference and target-agnostic interpretation checked.
- [ ] Complete grid, support and uncertainty tables available; model comparison accounts for main-effect differences.
- [ ] Scientific claims reviewed against evidence, with no unsupported context difference or causal coaching advice.
- [ ] Author approves manuscript, target outlet, affiliation and AI-assistance disclosure.
