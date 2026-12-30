#!/usr/bin/env python3
"""Recover the verified 2015–2024 cohort from the saved August archive.

This is NOT a recovery of the September archive itself. Only the frozen registry's
unlocked match members may be opened. No original SSAC27 files are modified.
"""
from __future__ import annotations

import argparse
import json
import os
import tempfile
from pathlib import Path

from materialize_ssac27_unlocked_raw import materialize_unlocked, sha256

ROOT = Path(__file__).resolve().parents[1]
AUGUST_ARCHIVE_SHA256 = "24bd8b58a384a562f3dd59dbc284cd6b24cc8e4b484051f702f69ba72c5aac8d"
REGISTRY_SHA256 = "294470beb778b0007453a5c3ab0a35f094881bc941eef45bb4e9daa6662960eb"
MEMBER_MAPPING_SHA256 = "5a1b3dcfec4c5d4e369ae79aa6d70722127ec7a5f7b9e92406001a1e4c98fb0a"


def recover(archive: Path, registry: Path, output: Path) -> dict:
    """Install a subset only if archive, registry and member mapping all agree."""
    if sha256(registry) != REGISTRY_SHA256:
        raise ValueError("Registry hash does not match the frozen registry.")
    if output.exists():
        raise FileExistsError(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="publication_recovery_", dir=output.parent) as tmp:
        stage = Path(tmp) / "verified"
        manifest = materialize_unlocked(
            archive, registry, stage,
            expected_archive_sha256=AUGUST_ARCHIVE_SHA256,
            expected_unlocked_matches=942,
        )
        if manifest["unlocked_mapping_sha256"] != MEMBER_MAPPING_SHA256:
            raise ValueError("Unlocked member mapping differs from the frozen mapping.")
        if manifest["locked_registry_match_count_metadata_only"] != 152:
            raise ValueError("Unexpected locked metadata count.")
        manifest["source_version_note"] = (
            "Recovered saved August archive, NOT the September 29 or September 10 "
            "archive. The 942 selected 2015–2024 member bytes match the documented "
            "September 29 unlocked mapping. No locked member bodies were opened."
        )
        manifest["recovery_scope"] = "member-identical frozen unlocked input only"
        (stage / "source_manifest.json").write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        if output.exists():
            raise FileExistsError(output)
        os.replace(stage, output)
    return manifest


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--registry", type=Path, default=ROOT / "data/manual/match_start_times_template.csv")
    p.add_argument("--output-dir", type=Path, required=True)
    args = p.parse_args()
    result = recover(args.archive, args.registry, args.output_dir)
    keys = ("archive_sha256", "registry_sha256", "unlocked_mapping_sha256",
            "json_file_count", "locked_registry_match_count_metadata_only", "locked_test_scored")
    print(json.dumps({key: result[key] for key in keys}, indent=2))


if __name__ == "__main__":
    main()
