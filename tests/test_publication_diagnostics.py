"""Regression tests for the separate post-SSAC27 workflow."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import recover_publication_cohort as recovery
import run_publication_diagnostics as diagnostics


class PublicationDiagnosticsTest(unittest.TestCase):
    def test_toss_compatibility(self):
        for innings, choice, expected in [(1, "bat", 1), (0, "bat", 0),
                                          (1, "field", 0), (0, "field", 1)]:
            self.assertEqual(diagnostics.coherent_toss_winner(innings, choice), expected)
        with self.assertRaises(ValueError):
            diagnostics.coherent_toss_winner(1, "invalid")

    def test_paired_bootstrap_identical_models(self):
        p = [.75, .25, .25, .75]
        result = diagnostics.paired_difference_intervals(
            [1, 0, 0, 1], {"a": p, "b": p}, ["1", "1", "2", "2"],
            [("a", "b")], reps=20,
        )[0]
        for metric in result["metrics"].values():
            self.assertEqual(metric["valid_resamples"], 20)
            self.assertEqual(metric["difference"], 0)
            self.assertEqual(metric["lower_95"], 0)
            self.assertEqual(metric["upper_95"], 0)

    def test_table_hash_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "wrong.csv"
            file.write_text("match_id,match_date\n1,2025-01-01\n")
            with self.assertRaisesRegex(ValueError, "Exact recovered table"):
                diagnostics.load_verified_table(file)

    def test_recovery_rejects_registry_before_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            registry = Path(tmp) / "registry.csv"
            registry.write_text("wrong")
            with patch.object(recovery, "materialize_unlocked") as extraction:
                with self.assertRaisesRegex(ValueError, "Registry hash"):
                    recovery.recover(Path("missing.zip"), registry, Path(tmp) / "out")
                extraction.assert_not_called()

    def test_recovery_does_not_publish_wrong_member_mapping(self):
        with tempfile.TemporaryDirectory() as tmp:
            registry = Path(tmp) / "registry.csv"
            registry.write_text("test")
            output = Path(tmp) / "out"
            def fake_extract(archive, registry, stage, **kwargs):
                stage.mkdir()
                (stage / "raw.json").write_text("{}")
                return {"unlocked_mapping_sha256": "wrong"}
            with patch.object(recovery, "REGISTRY_SHA256", recovery.sha256(registry)), \
                 patch.object(recovery, "materialize_unlocked", side_effect=fake_extract):
                with self.assertRaisesRegex(ValueError, "mapping differs"):
                    recovery.recover(Path("unused.zip"), registry, output)
            self.assertFalse(output.exists())

    def test_target_extraction_uses_only_verified_member_and_first_innings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            raw = {"info": {"dates": ["2024-01-01"]}, "innings": [
                {"overs": [{"deliveries": [{"runs": {"total": 45}}]}]},
                {"target": {"runs": 46, "overs": 50}, "overs": []},
            ]}
            blob = json.dumps(raw).encode()
            digest = hashlib.sha256(blob).hexdigest()
            mapping = hashlib.sha256(f"1:{digest}\n".encode()).hexdigest()
            (root / "1.json").write_bytes(blob)
            (root / "unregistered.json").write_text("invalid JSON")
            (root / "source_manifest.json").write_text(json.dumps({
                "unlocked_member_sha256": {"1": digest}, "locked_test_scored": False,
            }))
            with patch.object(diagnostics, "MEMBER_MAPPING_SHA256", mapping):
                targets, excluded = diagnostics.load_chase_targets(
                    root, [{"match_id": "1", "match_date": "2024-01-01"}])
                self.assertEqual(targets, {"1": 46})
                self.assertEqual(excluded, {})
                (root / "1.json").write_text("corrupted")
                with self.assertRaisesRegex(ValueError, "hash mismatch"):
                    diagnostics.load_chase_targets(root, [{"match_id": "1", "match_date": "2024-01-01"}])


if __name__ == "__main__":
    unittest.main()
