# Phase 1 — original SSAC27 reproduction

## Scope and evidence before rerun

The original claim is a **conditional predictive association**: at 47 runs after the first ten overs, how many extra runs with two wickets lost would match the modeled win probability with one wicket lost, at a fixed listed context and within the supported added-run path? The frozen corrected release uses six context interactions and predeclared first/chase × Elo × prior-venue scoring settings. The earlier September 10 snapshot, preliminary predictive/pitch work, positional-slice pilots and provisional tradeoff estimates are not alternative claims to reconcile against. Pitch fields did not enter this fit.

The tracked [handoff](../../ssac27_numeric_handoff.md) previously reported full bootstraps and QA for the corrected September 29 release. The [static audit](../repository_audit.md) was not an empirical reproduction. The [later exploratory milestone](../2026-12-30_research_progress.md) recovered identical selected members from the August copy and replicated point results, but explicitly did not rerun all original uncertainty and validation. Phase 1 independently located the exact September 29 archive and verified the original, private 14-file release against its manifest before comparing it. It rebuilt the frozen table from both available archives with byte identity; see [data integrity](data-integrity.md).

## What was executed

The unchanged SSAC27 pipeline used the exact table bytes, fit the additive, four-term and primary six-term logistic models, and ran the original strength, boundary/dot, spline, tree and complete-case sensitivities. The replay retains the L2 specification, development-fitted encoding and preprocessing, development-only knots and support, target-wicket cap, 1,000 whole-match development refits and 2,000 validation match resamples. Development excludes all 2024 rows from fit; 2024 remains a previously inspected temporal validation sample. No alternative specifications, outcome-guided tuning or Phase 2 analyses were conducted.

The private audit refits the primary model, checks equality at the reported roots, recomputes validation predictions, metrics and bootstrap intervals, and checks whole-match structure and aligned paired-context calculations. The separate frozen-to-rerun comparison checks the context grid, all 54 transition rows, intervals, availability/status counts, all validation models, calibration/reliability outputs and model parameters. Individual primary percentile intervals and root-valid counts are also recomputed from the indexed replay ledger without using the pipeline percentile routine. See [numerical reconciliation](reconciliation.md) and [manifest](manifest.md) for outcomes and hashes.

## Result

**Corrected SSAC27 reproduced exactly at the numerical-artifact level.** Both source builds match the frozen model table byte-for-byte. Statistical QA passed; **13 of 14** release files match byte-for-byte, and the remaining data-audit file differs only in two recorded paths. The **1,000/1,000 development refits** and **2,000/2,000 validation resamples per specification** completed with no failures. Three supported 1→2 roots are **14.143**, **13.248** and **29.763** added runs (735, 758 and 563 valid-root refits, respectively); the other **15/18** have no bounded root. The primary AUC is **0.6626**, log loss **0.6726**, Brier **0.2368**. All conditional intervals, paired statuses, calibration and sensitivity results agree with the verified private release.

## Interpretation and remaining limits

The three finite roots are conditional on their bounded existence; no paired root-difference interval is supported. The 15 undefined cells are not zero and cannot be treated as causal or physical limits. The observed validation scores are estimates in a small, previously inspected temporal sample, not proof of predictive superiority or a fresh external test. [Existing exploratory diagnostics](exploratory-reproduction.md) were reproduced separately, not pooled with the historical release.

This Phase 1 baseline does not recover the September 10 archive, verify schedule-wide inclusion beyond the frozen registry, resolve prior exposure or grant redistribution rights. See [statistical audit and unresolved issues](statistical-audit.md) before interpreting the findings or approving new work. The main branch, historical findings and reserved outcomes remain unchanged.
