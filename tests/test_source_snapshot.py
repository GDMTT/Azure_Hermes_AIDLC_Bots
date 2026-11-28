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

    def test_all_agents_and_skill_bundles_have_hermes_targets(self) -> None:
        agent_rows = [row for row in self.rows if row["source_path"].startswith("core/agents/")]
        self.assertEqual(len(agent_rows), 14)
        targets = {row["migration_target"] for row in agent_rows}
        self.assertEqual(len(targets), 14)
        for row in agent_rows:
            self.assertIn(row["migration_status"], {"persona_authored", "adapted_for_pilot"})
            self.assertTrue((ROOT / row["migration_target"]).is_file(), row["migration_target"])
        self.assertTrue(all(row["migration_target"].endswith("/SOUL.md") for row in agent_rows))

        by_source = {row["source_path"]: row for row in self.rows}
        skill_rows = [
            row for row in self.rows
            if row["source_path"].startswith("core/skills/") and row["source_path"].endswith("/SKILL.md")
        ]
        self.assertEqual(len(skill_rows), 5)
        for row in skill_rows:
            with self.subTest(source=row["source_path"]):
                self.assertEqual(row["migration_status"], "converted_for_hermes")
                self.assertTrue((ROOT / row["migration_target"]).is_file())
        self.assertEqual(
            by_source["core/agents/aidlc-aws-platform-agent.md"]["migration_status"],
            "adapted_for_pilot",
        )
        pilot = by_source["core/agents/aidlc-aws-platform-agent.md"]
        persona = (ROOT / pilot["migration_target"]).read_text(encoding="utf-8")
        self.assertIn("azure-platform-engineering", persona)
        self.assertIn("Do not apply infrastructure", persona)

    def test_azure_platform_skill_has_hermes_frontmatter_and_sources(self) -> None:
        skill = ROOT / "bots/azure-platform-architect/skills/azure-platform-engineering/SKILL.md"
        text = skill.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---"))
        self.assertIn("name: azure-platform-engineering", text)
        self.assertIn("description:", text)
        self.assertTrue((skill.parent / "references/microsoft-learn.md").is_file())
        self.assertIn("five pillars", text)
        self.assertIn("without explicit authorization", text)

    def test_source_license_is_preserved(self) -> None:
        license_row = next(row for row in self.rows if row["category"] == "license")
        text = (ROOT / license_row["snapshot_path"]).read_text(encoding="utf-8")
        self.assertIn("MIT No Attribution", text)


if __name__ == "__main__":
    unittest.main()
