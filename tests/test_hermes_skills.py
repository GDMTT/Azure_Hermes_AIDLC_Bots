from __future__ import annotations

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIRS = (
    ROOT / "skills/project-document-knowledge",
    ROOT / "skills/delivery-handover",
    ROOT / "skills/work-session-replay",
    ROOT / "skills/session-usage-report",
    ROOT / "skills/privacy-safe-incident-report",
    ROOT / "bots/azure-platform-architect/skills/azure-platform-engineering",
)
REQUIRED_FRONTMATTER = ("name:", "description:", "version:", "metadata:")
SECRET_PATTERNS = (
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
)


class HermesSkillTests(unittest.TestCase):
    def test_all_expected_skills_have_valid_basic_frontmatter(self) -> None:
        self.assertEqual(len(SKILL_DIRS), 6)
        for directory in SKILL_DIRS:
            with self.subTest(skill=directory.name):
                skill_file = directory / "SKILL.md"
                self.assertTrue(skill_file.is_file())
                text = skill_file.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"))
                frontmatter = text.split("---\n", 2)[1]
                for field in REQUIRED_FRONTMATTER:
                    self.assertIn(field, frontmatter)
                self.assertIn(f"name: {directory.name}", frontmatter)
                self.assertIn("tags:", frontmatter)

    def test_converted_skills_do_not_retain_aidlc_runtime_tokens(self) -> None:
        banned = ("{{INVOKE}}", "{{HARNESS_DIR}}", "aidlc-orchestrate.ts", "aidlc-state.ts")
        for directory in SKILL_DIRS:
            text = (directory / "SKILL.md").read_text(encoding="utf-8")
            for token in banned:
                with self.subTest(skill=directory.name, token=token):
                    self.assertNotIn(token, text)

    def test_local_markdown_links_resolve(self) -> None:
        link_pattern = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
        for directory in SKILL_DIRS:
            for md in directory.rglob("*.md"):
                text = md.read_text(encoding="utf-8")
                for target in link_pattern.findall(text):
                    if target.startswith(("https://", "http://", "#", "mailto:")):
                        continue
                    with self.subTest(file=md.relative_to(ROOT), target=target):
                        self.assertTrue((md.parent / target.split("#", 1)[0]).is_file())

    def test_no_common_credential_markers_are_present(self) -> None:
        for directory in SKILL_DIRS:
            for md in directory.rglob("*.md"):
                text = md.read_text(encoding="utf-8")
                for pattern in SECRET_PATTERNS:
                    with self.subTest(file=md.relative_to(ROOT), pattern=pattern.pattern):
                        self.assertIsNone(pattern.search(text))


if __name__ == "__main__":
    unittest.main()
