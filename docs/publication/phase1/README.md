# Phase 1 — research integrity and reproducibility

This publication-development record preserves the amended-source SSAC27 submission at `125043a9f14735968bf5da772c326428a7dfa68c`. The existing exploratory implementation is at `ff5e485707a6b7d9c5718ee0ed5aced61e9508dd`. No historical file or estimator was changed. No 2025+ match record was opened or scored.

| Deliverable | Evidence |
|---|---|
| [Original reproduction report](reproduction.md) | Corrected SSAC27 scope, bootstrap replay and reconciliation verdict |
| [Data integrity report](data-integrity.md) | Source identities, counts, exclusions, missingness, duplicates and feature timing |
| [Numerical reconciliation](reconciliation.md) | All 18 primary contexts, finite-root intervals, paired counts, predictive metrics and discrepancies |
| [Exploratory reproduction](exploratory-reproduction.md) | All implemented follow-up comparisons checked; no new fits beyond that implementation |
| [Statistical audit and unresolved issues](statistical-audit.md) | Demonstrated limitations, open risks and priorities |
| [Reproducibility manifest](manifest.md) | Archive, input and source hashes; runtime, settings and executed checks |

## Replay in an isolated clone

Use Python 3.11 with the frozen project pins. Set `SEP29_ARCHIVE` and `AUGUST_ARCHIVE` to authorized local files; do not fetch or substitute the current public archive. The August and September source manifests are retained separately. Archive/member mismatch is a stop condition. Keep original private reference files read-only, and follow [data integrity](data-integrity.md) for the additional aggregate checks.

```sh
set -eu
: "${SEP29_ARCHIVE:?set the authorized September 29 archive path}"
: "${AUGUST_ARCHIVE:?set the authorized August archive path}"
python3.11 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MPLBACKEND=Agg
PY=.venv/bin/python
P=artifacts/publication_exploratory/phase1
S=data/raw/cricsheet/unlocked_20260929
A=data/raw/cricsheet/publication_recovered
T=data/processed/model_team_innings.csv
mkdir -p "$P/original"
"$PY" scripts/materialize_ssac27_unlocked_raw.py --archive "$SEP29_ARCHIVE" --output-dir "$S"
"$PY" scripts/recover_publication_cohort.py --archive "$AUGUST_ARCHIVE" --output-dir "$A"
"$PY" - "$S" "$A" <<'PY'
import json, sys
from pathlib import Path
s, a = (json.loads((Path(d) / 'source_manifest.json').read_text()) for d in sys.argv[1:])
for key in ('registry_sha256', 'unlocked_member_sha256', 'unlocked_mapping_sha256',
            'locked_registry_match_count_metadata_only', 'locked_test_scored'):
    assert s[key] == a[key], key
assert len(s['unlocked_member_sha256']) == 942
assert s['locked_registry_match_count_metadata_only'] == 152
assert not s['locked_test_scored']
PY
"$PY" scripts/build_clean_dataset.py --input-dir "$S"
"$PY" scripts/build_team_strength.py
"$PY" scripts/build_venue_conditions.py
"$PY" scripts/build_model_table.py
test "$(shasum -a 256 "$T" | cut -d' ' -f1)" = 8a6330c7974219f690a85188fefdec75562427fb25cb4dab2c1b3784a91aa958
"$PY" scripts/audit_full_cohort_analysis.py --summary-output "$P/original/data_audit.json"
"$PY" scripts/run_ssac27_tradeoff_pipeline.py --input "$T" --output-dir "$P/original" \
  --bootstrap-repetitions 1000 --validation-repetitions 2000 --seed 20250905
"$PY" scripts/audit_ssac27_tradeoff_results.py --input "$T" --artifact-dir "$P/original" \
  --raw-manifest "$S/source_manifest.json"
"$PY" scripts/release_ssac27_tradeoff_results.py --artifact-dir "$P/original"
"$PY" scripts/run_publication_diagnostics.py --input "$T" --raw-dir "$A" \
  --reps 2000 --output "$P/diagnostics.json"
"$PY" -m unittest discover -s tests -v
"$PY" -m compileall -q src scripts
```

Phase 1 also rebuilt separately from August at the development base and from September in a detached frozen-main worktree. The original pipeline and exploratory scripts ran on the table rebuilt from August, which `cmp` confirmed byte-identical to the table rebuilt from the exact September archive. The original pipeline, builders and QA code are unchanged between those commits. For an artifact-level comparison, verify the original private release manifest against the handoff SHA, verify its 14 entries against the private files, and compare corresponding decoded numerical fields and statuses. Do not treat a new file's hash as a tolerance test; metadata and environments can change bytes independent of the estimands.

## Completion checklist

- [x] Corrected September 29 source and authorized August source independently verified; registry, 942 selected member hashes and built table reconciled; no locked outcomes accessed.
- [x] Cohort counts, pairing, date split, duplicates, missingness, exclusions and predictor availability checked.
- [x] Original specifications rerun; all primary contexts, development and validation resamples, performance metrics and frozen discrepancies reconciled.
- [x] Implemented exploratory comparisons and all previously published uncertainty endpoints reproduced to reported precision.
- [x] Adversarial limitations and priorities documented separately from observed results.
- [x] Relevant regression and compile checks executed; results in the manifest.
- [x] Historical source/artifacts left untouched; only this aggregate documentation is included in the development-branch commit.

The missing September 10 snapshot, source redistribution and prospective validation remain unresolved; they do not invalidate replay of the corrected September 29 results. This baseline is ready for author review and an explicit Phase 2 scope decision. It is not publication clearance or authorization to unlock outcomes.
