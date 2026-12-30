# Phase 1 — data integrity and availability

**Scope.** Aggregate-only checks on the frozen 2015–2024 men's ODI registry and reconstructed `model_team_innings.csv` in the disposable publication-development clone. This is a data-integrity review, not a model rerun or an expansion of the cohort. The table SHA-256 is `8a6330c7974219f690a85188fefdec75562427fb25cb4dab2c1b3784a91aa958`; 942 matches / 1,884 team-innings rows. No match-level records, outcomes, predictions, parameters, or restricted data are reproduced here.

The exact September 29 archive and the separately authorized August copy were independently materialized through the frozen allowlist. Their physical archive hashes differ, but all 942 selected per-member SHA-256 entries agree exactly, and so do both reconstructed model tables (`cmp`). See the [manifest](manifest.md) for source, registry, mapping and table hashes. The raw reader verified selected dates, gender and ODI type. Both manifests record 152 locked registry IDs counted as metadata only; no locked member was opened. The September 10 archive remains unavailable. The matching 14/14 frozen release hashes authenticate the comparison files against the frozen manifest, not a substitute source or the current mutable download.

## Aggregate integrity results

- **Duplicate observations and keys:** 0 exact duplicate rows in the 1,884-row table; 0 duplicate `(match_id, innings_number)` keys; 0 collisions on the plausible logical key `(match_date, venue, batting_team, opponent, innings_number)`. Every one of the 942 match IDs has exactly two rows, innings 1 and 2. This key screen detects only duplicates represented within this extracted registry; it cannot establish that no match is absent from or duplicated in Cricsheet’s broader schedule. A schedule-like screen on one row per match found no collisions for same date + teams, same date + venue + teams, or same date + event + teams. These are conservative plausibility screens, not authoritative schedule reconciliation: doubleheaders, neutral/renamed venues, event metadata, date/time-zone conventions, and registry selection can create false positives or evade detection.
- **Row joins and match coherence:** all 942 pairs have one date, split, winner and match-level event/gender/type/venue/city/competition/rule-era value; no pair crosses splits. Each match has one winner, and exactly one of its two batting-team outcome labels is 1. Team-innings rows therefore remain paired at match level; treating all 1,884 rows as independent would be incorrect. Pre-match Elo differences are exact opposites within each pair (maximum absolute pair-sum 0). The stock audit’s zero structural/metric issues and the 942/1,884 totals are consistent with these independent checks.
- **Split and date boundaries:** development has 871 matches / 1,742 innings, 2015-01-11 through 2023-12-23; validation has 71 / 142, 2024-01-08 through 2024-12-19. All 2015–2023 rows are development and all 2024 rows validation; no year/date disagreement or cross-split match. Both outcomes occur equally often at the row level (871 wins and 871 losses development; 71 and 71 validation), expected because each match contributes both teams. This is a deterministic chronological split, not prospective preregistration or a never-seen test: 2024 labels were previously viewed in preliminary work (see repository audit).
- **Missing predictors, by split:** the analysis-relevant feature families are context, primary powerplay state and powerplay-intensity sensitivities. Elo values and counts, innings state/toss/context, competition/year/rule-era, pitch availability, runs/wickets and the boundary/dot-ball sensitivity measures have no missing values in either split. For Elo rolling win-rate features, 22/1,742 development rows are missing per team-side rate; none are missing in validation. Venue-history summary measures (prior powerplay runs, wickets, boundary rate and dot rate) are each missing for 374/1,742 development and 14/142 validation innings; `venue_history_available` and prior-match/prior-innings counts themselves are complete. Those missing values are cold-start/unavailable prior venue history, not evidence that a focal match’s pitch is missing. `pitch_available` is 0 throughout; all new expected-condition categories are blank in the 1,884 rows. Thus the new expected-condition group is unavailable, not an observed predictor with all categories represented. `pp_run_rate` is a deterministic transform of runs/legal balls and is not in the allowlisted primary or sensitivity sets; it should not be treated as an extra independent predictor. The outcome `batting_team_won` is complete and is the target, never a predictor. This is a missingness audit, not imputation or model fitting.
- **Chronology / prospective availability:** date-grouped chronology was reviewed, including dates shared by multiple matches (up to three distinct match IDs on one date). The frozen feature construction supplies pre-match Elo/team history and prior venue history, and the table’s pre-match fields do not include the outcome or post-match event fields in the allowlist. Same-date Elo updates are batched by the established strength implementation; no future-date rows are used as prior history. Team prior-match counts may be zero at the start of a team’s observed history; that is a legitimate cold start. The chronology check establishes table-level ordering and consistency, not independent revalidation of every historical rating input or source publication timestamp. In particular, this table does not establish that a pitch report was available before scheduled start; no pitch expectation is present here. Avoid claims that all potential pre-match conditions were measured.
- **Outcome selection and registry coverage:** the frozen table contains only the fixed 942-match registry; its 1,884 rows all have `analysis_eligible_core=1` and `analysis_eligible_primary=1`, with zero *within-registry* exclusions (`data/processed/dataset_summary.json`). That is not evidence that all otherwise eligible real-world men's ODIs from 2015–2024 entered the registry. The registry was preselected from the source snapshot; absence outside it cannot be inferred from the cohort audit. The outcome is the match winner mapped to each innings’ batting team, yielding a complementary pair per match. The 2025+ locked records were not opened or scored; the source manifest records 152 such registry entries as metadata-only. No record-level information about those entries is disclosed.

## Predictor availability at the original landmark

| Features used | Earliest information and safeguard |
|---|---|
| Venue, competition, year, rule era | Scheduled/known match context; year and rule era derive from the date. Venue names are historical metadata, not a focal pitch reading. |
| Elo difference, team/opponent prior-match counts and prior-20 win rates | Prior completed matches on strictly earlier dates; strength updates are batched after predictions/features for each date. |
| Venue available flag, count, prior mean PP runs and wickets | Last 20 available earlier-date matches at that venue; batches exclude same-date and focal-match scoring. Prior boundary/dot summaries are audited table fields, not used in the original fit. |
| Batting order, toss winner flag and toss decision | Known following the toss; before either powerplay. An incoherent synthetic chase reference is a separate modeling issue. |
| PP runs/wickets; PP boundary and dot-ball rates for applicable sensitivities | Known at ten completed overs of the focal batting innings; the first- and second-innings landmarks are different times. No final innings score is used by the original models. |
| Interaction products and run spline | Functions of available fields above, with development-only operand summaries/knots; imputation, feature encoding and scaling are fitted on development. |
| Explicit 50-over chase target (exploratory only) | Before the chase; agreed with first-innings score plus one. It is extracted separately from verified raw members, not present in the historical feature allowlist. No post-landmark chase scores enter. |

The materializer restricts the primary source to men's ODIs in the 2015–2024 registry. Clean rules then reject matches without exactly two regulation innings, ties/no-results and unknown outcomes, nonblank result methods (DLS/revision flag), incomplete powerplays, missing required metadata or inconsistent win labels. The cleaner's result-method check is distinct from the exploratory target-completeness rule. The full cohort includes 110 World Cup matches; years 2015–2024 respectively have 109, 70, 92, 89, 110, 39, 55, 133, 174 and 71 matches.

## Reproducible checks

Run from the disposable clone root, with its existing `.venv`; these commands only read the frozen processed table and emit aggregates. Do not run against or materialize in the original checkout. Exact focused checks used:

```sh
.venv/bin/python scripts/audit_extraction.py \
  --raw-dir data/raw/cricsheet/unlocked_20260929 --n-matches 942 \
  > artifacts/publication_exploratory/phase1/extraction.log
.venv/bin/python scripts/audit_powerplay_metrics.py
.venv/bin/python - <<'PY'
import pandas as pd
p = 'data/processed/model_team_innings.csv'
d = pd.read_csv(p)
print('exact duplicate rows', int(d.duplicated().sum()))
print('duplicate match/innings', int(d.duplicated(['match_id','innings_number']).sum()))
print('plausible logical-key duplicates', int(d.duplicated(['match_date','venue','batting_team','opponent','innings_number']).sum()))
m = d.drop_duplicates('match_id')
for key in (['match_date','batting_team','opponent'],
            ['match_date','venue','batting_team','opponent'],
            ['match_date','event_name','batting_team','opponent']):
    print('schedule screen', key, int(m.duplicated(key, keep=False).sum()))
print('rows/matches by split', d.groupby('split').agg(rows=('match_id','size'), matches=('match_id','nunique')))
print('dates by split', d.groupby('split').match_date.agg(['min','max']))
print('missing predictor values by split')
cols = ['team_elo_pre','opponent_elo_pre','elo_difference','team_prior_matches',
        'opponent_prior_matches','team_prior20_win_rate','opponent_prior20_win_rate',
        'venue_history_available','venue_prior_matches','venue_prior_innings',
        'venue_prior_pp_runs_mean','venue_prior_pp_wickets_mean',
        'venue_prior_boundary_pct','venue_prior_dot_ball_pct','pitch_available',
        'pitch_primary_category','batting_ease','pace_seam_support','spin_support',
        'bounce_profile','two_paced_expected','dew_expected','pp_runs','pp_wickets',
        'pp_boundary_pct','pp_dot_ball_pct','batting_team_won']
print(d.groupby('split')[cols].apply(lambda x: x.isna().sum()).to_string())
print('pair sizes', d.groupby('match_id').size().value_counts().to_dict())
print('pair winner-label sums', d.groupby('match_id').batting_team_won.sum().value_counts().to_dict())
print('pair Elo-difference max abs sum', float(d.groupby('match_id').elo_difference.sum().abs().max()))
print('year/date mismatches', int((pd.to_datetime(d.match_date).dt.year != d.year).sum()))
PY
```

The raw re-extraction compared 52,752 fields across all 942 matches with zero discrepancies. The stock powerplay-metric audit found zero issues; the inline checks are focused aggregate screens beyond those scripts. An additional toss-state check confirmed logically coherent toss/order combinations in all 1,884 observed rows, separate from the nine impossible synthetic chase references. A passing aggregate screen is not a substitute for schedule completeness evidence, source-by-source timestamp verification, rights clearance, or an independent model reproduction. No new model was fit and no experiment was run. Keep this report aggregate-only; do not append IDs, predictions, parameters, row extracts, or raw data.
