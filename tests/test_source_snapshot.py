from __future__ import annotations

import csv
import hashlib
from collections import Counter
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "source-manifest.csv"


class SourceSnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with MANIFEST.open(newline="", encoding="utf-8") as stream:
            cls.rows = list(csv.DictReader(stream))

    def test_manifest_covers_expected_source_counts(self) -> None:
        counts = Counter(row["category"] for row in self.rows)
        self.assertEqual(counts, {"agents": 14, "skills": 24, "knowledge": 61, "license": 1})
        self.assertEqual(len(self.rows), 100)

    def test_each_snapshot_exists_and_matches_manifest_hash(self) -> None:
        revisions = {row["source_revision"] for row in self.rows}
        self.assertEqual(len(revisions), 1)
        for row in self.rows:
            with self.subTest(source=row["source_path"]):
                snapshot = ROOT / row["snapshot_path"]
                self.assertTrue(snapshot.is_file(), f"missing snapshot: {snapshot}")
                digest = hashlib.sha256(snapshot.read_bytes()).hexdigest()
                self.assertEqual(digest, row["sha256"])

    def test_platform_architect_pilot_sources_are_mapped(self) -> None:
        by_source = {row["source_path"]: row for row in self.rows}
        expected = {
            "core/agents/aidlc-aws-platform-agent.md": "bots/azure-platform-architect/SOUL.md",
            "core/knowledge/aidlc-aws-platform-agent/infrastructure-guide.md": "bots/azure-platform-architect/skills/azure-platform-engineering/SKILL.md",
            "core/knowledge/aidlc-aws-platform-agent/well-architected-framework.md": "bots/azure-platform-architect/skills/azure-platform-engineering/SKILL.md",
            "core/knowledge/aidlc-aws-platform-agent/cost-optimization-patterns.md": "bots/azure-platform-architect/skills/azure-platform-engineering/SKILL.md",
        }
        for source, target in expected.items():
            with self.subTest(source=source):
                self.assertIn(source, by_source)
                self.assertEqual(by_source[source]["migration_status"], "adapted_for_pilot")
                self.assertEqual(by_source[source]["migration_target"], target)

    def test_aws_cdk_guidance_is_not_mapped_as_azure(self) -> None:
        row = next(
            row for row in self.rows
            if row["source_path"] == "core/knowledge/aidlc-aws-platform-agent/cdk-best-practices.md"
        )
        self.assertEqual(row["migration_status"], "reviewed_not_translated")
        self.assertIn("No Azure translation", row["migration_target"])

    def test_source_license_is_preserved(self) -> None:
        license_row = next(row for row in self.rows if row["category"] == "license")
        text = (ROOT / license_row["snapshot_path"]).read_text(encoding="utf-8")
        self.assertIn("MIT No Attribution", text)


if __name__ == "__main__":
    unittest.main()
