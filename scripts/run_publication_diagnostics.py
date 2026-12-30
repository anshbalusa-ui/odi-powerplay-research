#!/usr/bin/env python3
"""Post-SSAC27 exploratory diagnostics on the verified, unlocked 2015–24 table.

The historical results and input are never overwritten. 2024 was previously
inspected; this is not a fresh external validation. Only aggregate outputs are
written; no match-level predictions are exported.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import sys
import warnings
from collections import Counter, defaultdict
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import sklearn

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from odi_powerplay.evaluation import (  # noqa: E402
    calibration_coefficients, compute_metrics, draw_cluster_indices,
)
from odi_powerplay.modeling import ModelSpec, fit_model, predict_model  # noqa: E402
from odi_powerplay.tradeoff import (  # noqa: E402
    CATEGORICAL, NUMERIC, VENUE_NUMERIC, PRIMARY_INTERACTIONS,
    _context_row, _fixed_context, _prepare_rows, _summaries,
    assert_unlocked_rows,
)

TABLE_SHA256 = "8a6330c7974219f690a85188fefdec75562427fb25cb4dab2c1b3784a91aa958"
MEMBER_MAPPING_SHA256 = "5a1b3dcfec4c5d4e369ae79aa6d70722127ec7a5f7b9e92406001a1e4c98fb0a"
SEED = 20250905
REPS = 2000
METRICS = ("roc_auc", "log_loss", "brier_score")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_verified_table(path: Path) -> list[dict]:
    if sha(path.read_bytes()) != TABLE_SHA256:
        raise ValueError("Exact recovered table required; no other input is permitted.")
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert_unlocked_rows(rows)
    groups = defaultdict(list)
    for r in rows:
        groups[r["match_id"]].append(r)
    if len(groups) != 942 or len(rows) != 1884:
        raise ValueError("Unexpected cohort size.")
    for pair in groups.values():
        if (len(pair) != 2 or {int(r["innings_number"]) for r in pair} != {1, 2}
                or {int(r["batting_team_won"]) for r in pair} != {0, 1}
                or len({r["split"] for r in pair}) != 1):
            raise ValueError("Invalid match pairing.")
    return rows


def coherent_toss_winner(innings: int, toss_decision: str) -> int:
    """Toss winner's choice and actual batting order determine toss status."""
    if innings not in (0, 1) or toss_decision not in ("bat", "field"):
        raise ValueError("Invalid innings or toss decision.")
    return innings if toss_decision == "bat" else 1 - innings


def paired_difference_intervals(labels, preds, ids, comparisons, reps=REPS, seed=SEED):
    """Same match draws for all specified model differences; percentile intervals."""
    if reps < 1 or len(labels) != len(ids) or any(len(p) != len(labels) for p in preds.values()):
        raise ValueError("Invalid labels, predictions, cluster IDs or repetitions.")
    point = {k: compute_metrics(labels, p) for k, p in preds.items()}
    draws = {(a, b): {m: [] for m in METRICS} for a, b in comparisons}
    rng = random.Random(seed)
    for _ in range(reps):
        idx = draw_cluster_indices(ids, random_generator=rng)
        y = [labels[i] for i in idx]
        if len(set(y)) != 2:
            continue
        metrics = {k: compute_metrics(y, [p[i] for i in idx]) for k, p in preds.items()}
        for a, b in comparisons:
            for m in METRICS:
                draws[a, b][m].append(metrics[a][m] - metrics[b][m])
    return [
        {"model": a, "reference": b, "requested_resamples": reps,
         "metrics": {m: {"difference": point[a][m] - point[b][m],
                         "lower_95": float(np.quantile(draws[a, b][m], .025)) if draws[a, b][m] else None,
                         "upper_95": float(np.quantile(draws[a, b][m], .975)) if draws[a, b][m] else None,
                         "valid_resamples": len(draws[a, b][m])} for m in METRICS}}
        for a, b in comparisons
    ]


def load_chase_targets(raw_dir: Path, rows: list[dict]) -> tuple[dict, dict]:
    """Verify exact unlocked raw members, then extract target known before chase.

    Restrict target comparison to explicit 50-over targets agreeing with the
    first innings score plus one. No chase scoring beyond the landmark is used.
    """
    manifest = json.loads((raw_dir / "source_manifest.json").read_text())
    allowed = {r["match_id"] for r in rows}
    hashes = manifest["unlocked_member_sha256"]
    if (set(hashes) != allowed or manifest["locked_test_scored"] is not False
            or sha("".join(f"{k}:{hashes[k]}\n" for k in sorted(hashes)).encode()) != MEMBER_MAPPING_SHA256):
        raise ValueError("Raw member mapping differs from verified unlocked cohort.")
    dates = {r["match_id"]: r["match_date"] for r in rows}
    targets, excluded = {}, Counter()
    for mid in sorted(allowed):
        raw = (raw_dir / (mid + ".json")).read_bytes()
        if sha(raw) != hashes[mid]:
            raise ValueError("Raw member hash mismatch.")
        match = json.loads(raw)
        if match["info"]["dates"][0] != dates[mid]:
            raise ValueError("Raw date mismatch.")
        innings = [i for i in match["innings"] if not i.get("super_over")]
        if len(innings) != 2:
            raise ValueError("Expected two regulation innings.")
        target = innings[1].get("target")
        if not target:
            excluded["missing_explicit_target"] += 1
            continue
        if target.get("overs") != 50:
            excluded["not_explicit_50_over_target"] += 1
            continue
        first = innings[0]
        total = sum(d["runs"]["total"] for over in first["overs"] for d in over["deliveries"])
        total += sum(first.get("penalty_runs", {}).values())
        if target.get("runs") != total + 1:
            excluded["target_disagrees_with_first_score"] += 1
            continue
        targets[mid] = int(target["runs"])
    return targets, dict(excluded)


def evaluate(dev, val, specs, comparisons, reps=REPS):
    predictions, model_metrics, fitted = {}, {}, {}
    for name, parts in specs.items():
        train, test, spec = parts
        model = fit_model(spec, train)
        p = predict_model(spec, model, test)
        predictions[name] = p
        y = [int(r["batting_team_won"]) for r in val]
        model_metrics[name] = {**compute_metrics(y, p), **calibration_coefficients(y, p)}
        fitted[name] = (spec, model)
    differences = paired_difference_intervals(
        [int(r["batting_team_won"]) for r in val], predictions,
        [r["match_id"] for r in val], comparisons, reps,
    )
    return {"development_matches": len({r["match_id"] for r in dev}),
            "validation_matches": len({r["match_id"] for r in val}),
            "development_rows": len(dev), "validation_rows": len(val),
            "metrics": model_metrics, "paired_differences": differences}, fitted


def full_models(dev, val, reps):
    all_rows = dev + val
    specs = {}
    base = ModelSpec("score_only", ("pp_runs", "pp_wickets"), (), categorical_reference=True)
    context = replace(base, name="context_only", numeric_features=tuple(
        x for x in NUMERIC + VENUE_NUMERIC if x not in ("pp_runs", "pp_wickets")),
        categorical_features=CATEGORICAL)
    specs["score_only"] = (dev, val, base)
    specs["context_only"] = (dev, val, context)
    primary_decisions = None
    for terms, name in [((), "additive"), (PRIMARY_INTERACTIONS[:4], "four"),
                        (PRIMARY_INTERACTIONS, "six")]:
        prepared, original, decisions = _prepare_rows(
            all_rows, dev=dev, interactions=terms, enforce_interaction_rank=True
        )
        train, test = prepared[:len(dev)], prepared[len(dev):]
        # Original comparators are reproduced for provenance, without changing them.
        specs["original_" + name] = (train, test, original)
        if name == "six":
            primary_decisions = decisions
        else:
            # Same venue-history main effects as the six-term model.
            matched = replace(original, name="matched_" + name,
                              numeric_features=tuple(dict.fromkeys(
                                  NUMERIC + VENUE_NUMERIC + original.numeric_features)))
            specs["matched_" + name] = (train, test, matched)
    comparisons = [
        ("matched_additive", "context_only"), ("matched_additive", "score_only"),
        ("matched_four", "matched_additive"), ("original_six", "matched_additive"),
        ("original_six", "matched_four"),
    ]
    results, fitted = evaluate(dev, val, specs, comparisons, reps)
    return results, fitted["original_six"], primary_decisions


def root_diagnostics(dev, spec, model, decisions):
    contexts = _fixed_context(dev)
    contexts["interaction_operand_mean_sd"] = decisions["interaction_operand_mean_sd"]
    all_cells, _ = _summaries(dev, contexts, spec, model, PRIMARY_INTERACTIONS)
    cells = [c for c in all_cells if c["contrast"] == "primary_1_to_2"]
    out = []
    for c in cells:
        start = c["run_reference"]
        x = c["elo_difference"]
        v = c["venue_prior_pp_runs_mean"]
        inning = c["innings"]
        def row(runs, wickets):
            return _context_row(contexts, runs=runs, wickets=wickets, innings=inning, elo=x, venue_runs=v)
        reason = c["reason"]
        original_toss = int(contexts["batting_team_won_toss"])
        coherent = coherent_toss_winner(inning, contexts["toss_decision"])
        record = {"innings": inning, "elo_state": c["elo_state"], "venue_state": c["venue_state"],
                  "root": c["runs_per_wicket"], "original_reason": reason,
                  "support_start_n": c["support_start"].get("n_matches"),
                  "support_target_n": c["support_target"].get("n_matches"),
                  "target_upper_delta": c.get("root_upper_delta"),
                  "original_toss_coherent": coherent == original_toss}
        if "probability_fixed_run_from" in c:
            upper = c["root_upper_delta"]
            query = [row(start, 1), row(start, 2), row(start + upper, 2)]
            p0, p1, pcap = predict_model(spec, model, query)
            # Conditional linear-logit slope from the supported endpoints only.
            def logit(p):
                return math.log(p / (1-p))
            slope = (logit(pcap) - logit(p1)) / upper if upper > 0 else None
            record["effective_run_logit_slope"] = slope
            record["fixed_run_difference"] = p1 - p0
            record["attainable_upper_probability_gap"] = pcap - p0
            if c["defined"]:
                record["diagnostic"] = "finite_root"
            elif p1 < p0 and pcap < p0 and slope is not None and slope > 0:
                record["diagnostic"] = "positive_run_slope_but_compensation_beyond_support"
            elif p1 < p0 and slope is not None and slope <= 0:
                record["diagnostic"] = "nonpositive_run_slope_with_wicket_penalty"
            elif p1 > p0 and slope is not None and slope >= 0:
                record["diagnostic"] = "already_higher_probability_no_nonnegative_crossing"
            else:
                record["diagnostic"] = "other_no_crossing"
            for q in query:
                q["batting_team_won_toss"] = coherent
            cp0, cp1, _ = predict_model(spec, model, query)
            record["coherent_fixed_run_difference"] = cp1-cp0
        else:
            record["diagnostic"] = reason
        out.append(record)
    return {"reference_runs": contexts["run_reference"], "reference_toss_decision": contexts["toss_decision"],
            "reference_toss_winner": int(contexts["batting_team_won_toss"]),
            "defined_primary_roots": sum(r["root"] is not None for r in out),
            "diagnostic_counts": dict(Counter(r["diagnostic"] for r in out)),
            "cells": out, "all_transition_root_counts": dict(Counter(
                c["contrast"] for c in all_cells if c["defined"]))}


def chase_models(rows, raw, reps):
    targets, excluded = load_chase_targets(raw, rows)
    subset = [dict(r, chase_target=targets[r["match_id"]]) for r in rows
              if r["match_id"] in targets and int(r["innings_number"]) == 2]
    dev = [r for r in subset if r["split"] == "development"]
    val = [r for r in subset if r["split"] == "validation"]
    baseline = ModelSpec("chase_context_score", tuple(x for x in NUMERIC + VENUE_NUMERIC
                                                       if x != "batting_first"),
                         CATEGORICAL, categorical_reference=True)
    expanded = replace(baseline, name="chase_plus_target", numeric_features=baseline.numeric_features + ("chase_target",))
    result, _ = evaluate(dev, val, {baseline.name: (dev,val,baseline), expanded.name: (dev,val,expanded)},
                         [(expanded.name, baseline.name)], reps)
    result["excluded_match_counts"] = excluded
    result["target_definition"] = "explicit 50-over target equal to first-innings runs + 1"
    return result


def run(input_path, raw_dir, reps):
    if reps < 1:
        raise ValueError("reps must be positive")
    rows = load_verified_table(input_path)
    dev = [r for r in rows if r["split"] == "development"]
    val = [r for r in rows if r["split"] == "validation"]
    full, (spec, model), decisions = full_models(dev, val, reps)
    return {"scope": "post-SSAC27 retrospective exploratory; 2024 previously inspected",
            "locked_test_outcomes_loaded": False, "input_sha256": TABLE_SHA256,
            "seed": SEED, "validation_resamples": reps,
            "runtime_versions": {"python": sys.version.split()[0], "numpy": np.__version__,
                                 "pandas": pd.__version__, "sklearn": sklearn.__version__,
                                 "scipy": scipy.__version__},
            "full_cohort": full, "root_diagnostics": root_diagnostics(dev, spec, model, decisions),
            "chase_target_experiment": chase_models(rows, raw_dir, reps)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--raw-dir", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--reps", type=int, default=REPS)
    args = p.parse_args()
    allowed = (ROOT / "artifacts/publication_exploratory").resolve()
    if not args.output.resolve().is_relative_to(allowed) or args.output.suffix != ".json":
        raise ValueError("Use a new JSON file under artifacts/publication_exploratory.")
    if args.output.exists():
        raise FileExistsError(args.output)
    # Unknown venue levels in validation are intentionally reference-coded; the
    # behavior is documented in the historical report. Suppress repeated warnings.
    warnings.filterwarnings("ignore", message="Found unknown categories")
    warnings.filterwarnings("ignore", message="'penalty' was deprecated", category=FutureWarning)
    result = run(args.input, args.raw_dir, args.reps)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as f:
        json.dump(result, f, indent=2, sort_keys=True, allow_nan=False)
        f.write("\n")
    print("Wrote exploratory aggregate diagnostics:", args.output)


if __name__ == "__main__":
    main()
