# What Is a Powerplay Wicket Worth?
## Context-Dependent Run–Wicket Tradeoffs in Men's One-Day International Cricket

**Ansh Balusa — sole author**

**Working manuscript v0.1 | 30 December 2026.** Original SSAC27 corrected-release results, not a new analysis. The publication draft refines the interpretation without altering the submitted abstract or estimates. Tables are transcribed from the tracked numerical handoff and aggregate evidence. The archived inputs and full local release have not been independently reproduced in the present review.

### Abstract

One-Day International (ODI) cricket teams face a tradeoff between scoring runs and preserving wickets during the opening ten overs. I investigate whether a single run-equivalent for an additional powerplay wicket is supported across match contexts. I analyze the existing corrected SSAC27 cohort of 942 men's ODIs (1,884 paired team innings) from 2015–2024, using an amended, checksummed Cricsheet source. An L2-regularized logistic model estimates eventual batting-team victory as a function of first-ten-over runs, wickets, innings order, earlier-date team strength and historical venue scoring. At 47 runs, I estimate the additional runs associated with equal modeled win probability after a change from one to two wickets, restricting the solution to development-data support. All 18 prespecified contexts supported fixed-run contrasts, but only three yielded bounded roots (14.143, 13.248 and 29.763 runs); the roots existed in 73.5%, 75.8% and 56.3% of 1,000 whole-match development refits, respectively. Neither available between-context root comparison satisfied the prespecified joint-validity criterion. For neutral team strength and median venue history, losing a second wicket at 47 runs was associated with modeled probability reductions of 10.505 percentage points batting first and 15.690 chasing; their paired difference was uncertain. In 71 2024 matches excluded from the corrected development fit, the six-interaction model achieved ROC AUC 0.6626 and did not improve observed AUC or log loss over simpler comparators. Earlier exploratory modeling had used 2024 outcomes. The results support a method for distinguishing estimable run–wicket compensation from unsupported comparisons, not a universal exchange rate, a demonstrated context difference, or a causal strategy.

**Keywords:** cricket analytics; powerplay; run–wicket tradeoff; logistic regression; empirical support; temporal validation.

## 1. Introduction

An ODI is ordinarily played over two innings, with each side allocated up to 50 overs. An over normally consists of six legal deliveries. A batting side accumulates runs while losing wickets when batters are dismissed; an innings can end before all allocated overs have been bowled. The first ten overs constitute the opening powerplay, during which fielding restrictions influence scoring opportunities. The team batting first establishes a target, while the second team attempts to exceed that score.

Powerplay evaluation often depends on two related outcomes: runs scored and wickets lost. A high run total can place a team in a favorable scoring position, but wickets reduce the resources available for later overs. A single run target therefore gives an incomplete description of a team's early performance. Match circumstances complicate interpretation further: an identical score may have different implications for teams of different strengths, or for teams setting and pursuing a target.

The question examined here is: **how many additional first-ten-over runs correspond to the same fitted eventual win probability as losing one additional wicket, conditional on the specified match context?** A secondary question is whether differences across the evaluated contexts are supported by the data and model uncertainty.

I distinguish three quantities: a fixed-run probability contrast, a bounded equal-probability run increment, and a paired difference between contexts. This distinction matters because a probability contrast can be estimable even when an equal-probability crossing lies outside the observed range or does not exist in the specified model. The contribution is a support-aware framework for interpreting these comparisons at a common innings landmark. It neither estimates the effect of a deliberate batting action nor establishes an optimal batting policy.

The study is retrospective. The original SSAC27 estimand was specified before the corrected tradeoff fits, but exploratory outcome modeling preceded that specification. This manuscript reports that corrected release and does not treat it as a fully prospective preregistered study.

## 2. Related work

### 2.1 Strategy and cricket resources

Clarke (1988) applied dynamic programming to scoring decisions in both innings of one-day cricket. Preston and Thomas (2000) examined how scoring strategies can differ between the first and second innings, using a simplified optimization model and data from English limited-overs cricket. These studies articulate the tradeoff between scoring pace and preserving batting resources. Unlike a strategy-optimization model, the present study compares fitted probabilities at a defined end-of-powerplay state, rather than selecting an action at each delivery.

Duckworth and Lewis (2004) demonstrate an operational use of the relationship between wickets and remaining overs in revising targets after interruptions. Their method concerns remaining scoring resources, not an additional opening-powerplay wicket's equal-win-probability run increment.

### 2.2 Powerplay research

Silva, Manage and Swartz (2015) study historical one-day powerplay rules by comparing observed matches with imputed match scenarios without the relevant powerplays. Their analysis identifies both additional scoring and additional wickets associated with the powerplay. This is close prior work because it directly examines competing runs and wickets outcomes; the present question differs in its focus on the mandatory first-ten-over landmark, eventual match outcome, and a bounded equality of modeled probabilities across two wicket states.

### 2.3 Win-probability models and the research gap

Asif and McHale (2016) use dynamic logistic regression to produce ODI outcome probabilities as a match progresses, fitting their method to 606 matches. Agrawal and Kandhway (2023 issue; published online 2024) employ state-based supervised learning with match situation and static context features, reporting 1,359 men's ODIs from January 2004 to January 2022. Consequently, neither cricket win prediction nor accounting for context is in itself a novel contribution.

The narrower contribution of the present work is operationalizing a run-equivalent at the fixed opening-ten-over landmark, checking local wicket-stratified support, and describing its estimation stability rather than reporting an unrestricted coefficient conversion. This targeted review does not establish that no other study has used similar valuation methods. Calibration is also essential where absolute probabilities are interpreted (Van Calster et al., 2019); discrimination alone is insufficient.

## 3. Data and cohort

### 3.1 Source and eligibility

The corrected study uses Cricsheet ODI JSON records (Cricsheet, 2026), retrieved in an amended archive dated 29 September 2026. The fixed archive originally retrieved on 10 September was unavailable. The 942 unlocked selected members matched an available August archive at the member-byte level; this does not establish equality with the missing September 10 file.

The amended analysis extracts a predetermined registry of men's ODIs dated 2015–2024. A clean match has two regulation innings, a decided winner, complete opening ten overs in both innings, and required metadata. Ties, no-results, unknown results, revised-target/result-method records, incomplete powerplays and inconsistent outcome labels are excluded by the cleaning rules. All 942 preselected matches passed these checks; zero exclusions within this subset is not evidence of complete coverage of all ODIs played during the period.

**Table 1. Study partitions.**

| Partition | Dates | Matches | Team innings |
|---|---|---:|---:|
| Development | 2015–2023 | 871 | 1,742 |
| Temporal validation of corrected fit | 2024 | 71 | 142 |
| Total analyzed | 2015–2024 | 942 | 1,884 |

A separate registry of 152 later match IDs (2025 onward) remains metadata-only. No corresponding outcomes were included in the corrected release. Within each included match, batting-team outcomes are complementary. The effective cluster unit is the match rather than the individual innings.

Annual analyzed match counts were 109 (2015), 70 (2016), 92 (2017), 89 (2018), 110 (2019), 39 (2020), 55 (2021), 133 (2022), 174 (2023) and 71 (2024). The cohort included 110 World Cup matches; no World Cup-specific exchange-rate estimate is claimed here.

### 3.2 Variables and timing

For match \(m\) and batting innings \(i\), define \(Y_{mi}=1\) when the batting team ultimately wins, and zero otherwise. The focal variables are total runs \(R_{mi}\) in over indices 0–9, including extras, and wickets lost \(W_{mi}\) in those overs, excluding retired hurt. A complete opening segment contains at least 60 legal balls for a six-ball-over match; wides and no-balls do not count as legal deliveries.

Pre-match strength is represented by the batting team's Elo difference relative to its opponent. Ratings initialize at 1,500 and are updated with \(K=20\). The model also uses prior match counts and last-20 available-match win rates. Features for each date are emitted before results from that date are used to update history. This avoids use of the focal match outcome in its pre-match predictors. Ratings depend on the available clean cohort and are not independent official team rankings.

Historical venue scoring is the average first-ten-over total from available earlier-date matches at the venue, over a rolling window of at most 20 matches. Both innings contribute to this historical measure. Venue history was available for 748 matches, while 194 had no such history. This feature measures prior scoring, not the physical condition of the match-day pitch. Later validation-date matches can use earlier-date match histories already available by their own dates; coefficients and preprocessing remain development-fitted.

Other covariates in the corrected six-interaction model include batting order, year, toss decision, whether the batting team won the toss, venue category, competition type, rule-era category, prior venue match count, venue history availability and prior venue wicket mean. Missing numeric values are median-imputed with missingness indicators and standardized within the development fit; categorical levels are development-fitted with a dropped reference and unknown categories mapped to that encoding. Pitch variables are excluded.

## 4. Statistical methods

### 4.1 Model

Let \(C\) collect the context variables. The fitted probability \(p(R,W,C)\) is obtained from an L2 logistic regression with linear run and wicket terms, main effects and six prespecified interactions: runs and wickets each interact with batting-first status, pre-match Elo difference and prior mean venue powerplay runs. Interaction operands are standardized on development data (batting-first remains a binary operand); the model uses scikit-learn logistic regression with \(C_{\mathrm{penalty}}=1\) and the liblinear solver.

Two simpler frozen models serve as comparators: an additive benchmark and a four-interaction specification involving innings order and Elo. The primary also contains venue-history main effects absent from those comparators, so the performance differences cannot isolate the venue interaction terms. Models are not selected by performance on 2024.

### 4.2 Estimands

The signed fixed-run probability contrast at \(R=47\) runs, from one wicket to two wickets, is

\[
D(C)=p(47,2,C)-p(47,1,C).
\]

A negative \(D\) indicates that the second-wicket state has a lower fitted probability. The run-equivalent is the nonnegative \(d\) satisfying

\[
p(R+d,W+1,C)=p(R,W,C).
\]

The question is conditional equality of fitted win probabilities, not whether runs gained by adopting a particular strategy will compensate for dismissals.

For the original primary model, the predictor at a fixed context can be written \(\eta=a(C)+b_R(C)R+b_W(C)W\). Because the logistic link is strictly monotonic, any unique unconstrained solution with nonzero run slope is \(d=-b_W(C)/b_R(C)\). This algebraic observation follows from the existing model specification; it is not a new fitted result. It highlights a limitation: within fixed context, the candidate root is constant across starting scores and wicket counts, while its reportability varies with support. The numerical bounded solver, rather than the unrestricted ratio, governs the original reported results.

### 4.3 Reference contexts and support

The 18 prespecified contexts cross two innings orders, three Elo differences (−107.473, 0, +107.473) and three earlier-date venue means (43.141, 47.908, 53.014 runs). Elo levels are the development median plus or minus one standard deviation; venue levels are the development quartiles among available histories. Starting runs are the rounded development median, 47. Other controls are fixed at development modes/medians; venue is the development mode, Harare Sports Club, with history availability set to one.

Local support requires the exact innings order and wicket count, Elo and venue values within one development standard deviation of the reference, available venue history, and at least 20 distinct matches in each wicket stratum. In each stratum, the support envelope spans the fifth to 95th run percentiles. The fixed-run state must be supported in both strata; the candidate added-run path must stay within the target wicket stratum's upper envelope. The root is found by bisection with a 0.01-run bracket tolerance. A missing or out-of-support root is undefined rather than zero.

This rule is a practical overlap screen, not proof of joint positivity for all covariates. In particular, fixing toss decision and toss-winner status while toggling innings order can imply an impossible toss/order combination; the reported values are predictions at the original synthetic reference. This limitation is not retroactively repaired in the SSAC27 release.

### 4.4 Development uncertainty and temporal validation

Development uncertainty comes from 1,000 whole-match bootstrap refits (seed 20250905), resampling match IDs with replacement and retaining their two innings. Preprocessing and coefficients are refit; original reference contexts and support envelopes stay fixed. Percentile intervals for a root are computed only in refits where that root is defined, and their valid counts are reported. A paired root difference requires two supported point roots and at least 800 of 1,000 refits with both roots defined. Other paired fixed-run contrasts are evaluated using the same indexed refits.

The corrected model fits exclude all 2024 rows from preprocessing and coefficient estimation. Temporal performance uses ROC AUC, log loss, Brier score, accuracy at 0.50 and calibration. For each model, 2,000 whole-match resamples of fixed 2024 predictions quantify validation-sample uncertainty. The protocol originally contained inconsistent development-resampling counts; the corrective record specifies 1,000, which is what the corrected release completed. Earlier preliminary modeling used 2024 outcomes, including a now-invalid positional-slice pilot; thus 2024 is a temporal holdout for the corrected model, not a previously unseen external test. No 2025+ outcome is used.

## 5. Results — frozen SSAC27 release

### 5.1 Fixed-run differences

At the 47-run reference, all 18 primary contexts satisfied the fixed-run support criterion. For neutral Elo and median prior-venue scoring, the fitted probability changes from 0.5046 to 0.3995 when batting first and from 0.5578 to 0.4009 when chasing.

**Table 2. Fixed-run probability contrasts, neutral Elo and median venue history.**

| Context | One wicket | Two wickets | Difference (percentage points) | 95% match-refit interval (points) |
|---|---:|---:|---:|---:|
| Batting first | 0.5046 | 0.3995 | −10.505 | −15.473 to −7.215 |
| Chasing | 0.5578 | 0.4009 | −15.690 | −20.614 to −12.698 |
| Paired first-minus-chase contrast | — | — | +5.185 | −0.457 to +11.182 |

The two fixed-run intervals for this example exclude zero, whereas the paired difference between innings orders does not. The estimates describe model associations at the fixed reference states.

### 5.2 Supported finite run-equivalents

Three of the 18 contexts yielded bounded nonnegative roots. All three are in the higher-Elo state. The remaining 15 have no bracketed nonnegative root within the designated scoring envelope; this is not evidence that no compensation could exist outside the chosen range.

**Table 3. Finite 1-to-2 wicket roots at the 47-run reference.**

| Innings | Elo difference | Prior venue mean | Additional runs | Conditional 95% interval | Valid roots / 1,000 refits |
|---|---:|---:|---:|---:|---:|
| First | +107.473 | 47.908 | 14.143 | 4.124–18.450 | 735 |
| First | +107.473 | 53.014 | 13.248 | 4.713–17.481 | 758 |
| Chase | +107.473 | 53.014 | 29.763 | 13.844–30.934 | 563 |

Numerical precision is retained to match the archived handoff, not to imply fractional-run tactical precision. The intervals condition on root existence, and no root was defined in every refit. In particular, the chase estimate is much less stable than its conditional interval alone might suggest.

Forty-five prespecified between-context pairs have fixed-run difference intervals. Only two have both finite point roots. A first-minus-chase comparison at high Elo/high venue gives −16.516 runs but only 476 jointly valid refits; a first-innings median-minus-high venue comparison at high Elo gives +0.895 runs with 703 jointly valid refits. Neither qualifies for a paired root-difference interval. Hence the values in Table 3 should not be read as establishing a statistically resolved context difference.

### 5.3 Temporal predictive evaluation

**Table 4. Frozen model performance on 71 2024 matches (142 innings).**

| Model | ROC AUC (95% match interval) | Log loss | Brier score | Accuracy | Calibration slope |
|---|---:|---:|---:|---:|---:|
| Additive | 0.6737 (0.5554–0.7764) | 0.6650 | 0.2335 | 0.5986 | 0.568 |
| Four-interaction | 0.6784 (0.5606–0.7810) | 0.6669 | 0.2334 | 0.6127 | 0.557 |
| Six-interaction primary | 0.6626 (0.5461–0.7681) | 0.6726 | 0.2368 | 0.5986 | 0.536 |

The primary model had lower observed AUC and higher log loss than both alternatives. Paired model-performance difference intervals have not been reported in the accessible release summary. The primary calibration slope's interval spans 0.168 to 1.008; point estimates suggest overextreme predictions but uncertainty is substantial given the small validation sample. These results do not justify presenting the six-interaction model as a superior forecast.

### 5.4 Frozen sensitivities

The 0-to-1 wicket sensitivity yields six finite roots ranging from 13.251 to 19.571 runs. The 2-to-3 wicket sensitivity yields none (15 unbracketed and three locally under-supported). These results reflect both the original model form and the different wicket-stratified envelopes.

Predictive diagnostics yield AUCs of 0.6713 for prior-20 strength, 0.6701 for boundary/dot scoring, 0.6570 for the three-knot run spline (knots 31, 47, 68), 0.6465 for random forest and 0.6237 for XGBoost. The complete-case primary uses 742 matches overall, with 64 validation matches and AUC 0.6414; its validation cohort differs. These are frozen diagnostics, not an exercise in model selection.

## 6. Discussion

### 6.1 Main interpretation

A fixed-run wicket comparison has a broader domain of reportability than a finite equal-probability run-equivalent in this analysis. This distinction is the main empirical finding. Although the fitted model generates different point values in three contexts, those estimates have unstable availability across refits and do not establish an innings-order or venue difference. The observed failure to improve on simpler validation models further limits the strength of a heterogeneous valuation claim.

The original primary model assumes a linear run and wicket response on the logit scale within each context. Consequently, the result that a root is available for some wicket transitions but not others cannot by itself demonstrate nonlinear wicket value. Explicit support constraints prevent extrapolating that linear relation to implausible scoring states, but do not repair misspecification.

### 6.2 Implications for cricket analysis

The framework gives analysts a structured way to compare opening-score profiles at the 10-over interval and in post-match review. For example, the neutral-strength, median-venue illustration quantifies the fitted distinction between 47/1 and 47/2 rather than assessing the run total alone. Where an equal-probability crossing is unsupported, an analyst can display the fixed-run contrast and report no bounded run-equivalent rather than invent a universal target.

The original model is not a full live match-state assessment. In a chase, the target and required scoring rate are known at this landmark but excluded from the original specification. The estimates should therefore be read as target-agnostic early-innings comparisons, suitable for exploratory performance analysis rather than decisions to pursue a particular risky shot or batting policy.

### 6.3 Limitations

The data are observational; lineups, opposition quality beyond rating proxies, actual playing conditions, batting actions, target pressure and other factors may confound or modify the associations. No intervention or action probabilities are modeled. The source registry is not equivalent to a reconstructed census of ODIs, and incomplete histories can alter estimated team strength and venue context. Venue mean is not direct pitch evidence.

The synthetic reference can combine incompatible toss/innings states or otherwise rare nuisance states. The equal-logit root does not depend on additive nuisance intercept terms for a fixed fitted model, while the fixed-run probability contrasts do. The proposed follow-up will evaluate coherent contexts without overwriting this release.

Local support does not establish full joint overlap. Root intervals are conditional on existence and omit support-estimation uncertainty. Cluster resampling preserves both innings but conditions on dated feature histories and does not model longer-range series dependence. Comparisons are pointwise and not simultaneous across the grid. The relatively small 2024 cohort and prior exposure to its outcomes limit validation claims. The stronger predictive settings required for deploying absolute win probabilities have not been established.

## 7. Conclusion

In 942 men's ODIs, the corrected SSAC27 model produced a supported fixed-run comparison in all 18 prespecified contexts, yet only three bounded equal-probability run-equivalents. Those finite estimates were unstable across match refits and no available paired root comparison satisfied the specified stability criterion. A universal run value is therefore not justified by the present evidence; neither is a proven context-specific difference. A support-aware framework that states when an exchange rate cannot be reported provides a more transparent interpretation of early-innings scoring and wickets than a single unqualified conversion.

## Data and code availability

The original research repository is [anshbalusa-ui/odi-powerplay-research](https://github.com/anshbalusa-ui/odi-powerplay-research), frozen submission reference commit [125043a](https://github.com/anshbalusa-ui/odi-powerplay-research/tree/125043a9f14735968bf5da772c326428a7dfa68c). This draft relies on [numeric handoff](../ssac27_numeric_handoff.md), [data audit](../ssac27_tradeoff_data_audit.md), [protocol](../ssac27_powerplay_tradeoff_protocol.md), and [tracked aggregate evidence](../../artifacts/abstract/ssac27_evidence.json). Their underlying corrected archive hash is f8423531b24183bc2cfc1e3e27f9bd29ad7c4d5a4bdc2469bf681d7fe2f5c5ce. The source URL is mutable; exact archive recovery and independent execution are outstanding. Cricsheet published a new explicit license announcement on 7 October 2026, after this archive was retrieved; frozen-source redistribution permission and attribution remain to be verified. No raw data are released here.

## References

- Agrawal, Y., & Kandhway, K. (2023 issue; published online 2024). Winner prediction in an ongoing one day international cricket match. *Journal of Sports Analytics*, 9(4), 305–318. https://doi.org/10.3233/JSA-220735
- Asif, M., & McHale, I. G. (2016). In-play forecasting of win probability in One-Day International cricket: A dynamic logistic regression model. *International Journal of Forecasting*, 32(1), 34–43. https://doi.org/10.1016/j.ijforecast.2015.02.005
- Clarke, S. R. (1988). Dynamic programming in one-day cricket—optimal scoring rates. *Journal of the Operational Research Society*, 39(4), 331–337. https://doi.org/10.1057/jors.1988.60
- Cricsheet. (2026). Match data downloads and licensing. https://cricsheet.org/downloads/ ; https://cricsheet.org/licensing/ (accessed for this review 30 December 2026).
- Duckworth, F. C., & Lewis, A. J. (2004). A successful operational research intervention in one-day cricket. *Journal of the Operational Research Society*, 55(7), 749–759. https://doi.org/10.1057/palgrave.jors.2601717
- Preston, I., & Thomas, J. (2000). Batting strategy in limited overs cricket. *The Statistician*, 49(1), 95–106. https://doi.org/10.1111/1467-9884.00223
- Silva, R. M., Manage, A. B. W., & Swartz, T. B. (2015). A study of the powerplay in one-day cricket. *European Journal of Operational Research*, 244(3), 931–938. https://doi.org/10.1016/j.ejor.2015.02.004
- Van Calster, B., McLernon, D. J., van Smeden, M., Wynants, L., Steyerberg, E. W., & the STRATOS Topic Group on evaluating diagnostic tests and prediction models. (2019). Calibration: the Achilles heel of predictive analytics. *BMC Medicine*, 17, 230. https://doi.org/10.1186/s12916-019-1466-7

---

### Editorial completion checklist (not part of final manuscript)

- Verify exact source and independently rerun the archived release; supply reproducible full grid with neighbor counts and root reasons, all 45 paired statuses, reference vector, coefficients, and calibration bins from the original rights-cleared artifacts.
- Figure 1: sample flow including registry selection and exclusions; Figure 2: fixed-run contrasts and bounded roots with availability; Figure 3: calibration curve with bin counts. No omitted figure is represented as having been prepared in this draft.
- Check source selection representativeness, coherent toss/innings reference, and original coefficient/feature history diagnostics. Review the separate [exploratory protocol](exploratory_analysis_plan.md) before any further fitting.
- Verify final venue-specific formatting, author affiliation, disclosures, research permissions and AI-assistance policy with the author. No funding, affiliations, approval or external endorsement is presumed.
