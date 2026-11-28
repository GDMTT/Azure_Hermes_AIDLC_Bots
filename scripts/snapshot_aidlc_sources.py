#!/usr/bin/env python3
"""Snapshot tracked AIDLC agent/skill/knowledge sources into this repository."""

from __future__ import annotations

import argparse
import csv
import hashlib
import shutil
import subprocess
from pathlib import Path

SOURCE_GROUPS = ("core/agents", "core/skills", "core/knowledge")
SOURCE_LICENSE = "LICENSE"
SNAPSHOT_ROOT = Path("upstream/aidlc-workflows")
MANIFEST = Path("docs/source-manifest.csv")
PILOT_SKILL = "bots/azure-platform-architect/skills/azure-platform-engineering/SKILL.md"

AGENT_BOTS = {
    "aidlc-architect-agent": "architect",
    "aidlc-architecture-reviewer-agent": "architecture-reviewer",
    "aidlc-aws-platform-agent": "azure-platform-architect",
    "aidlc-compliance-agent": "compliance",
    "aidlc-composer-agent": "workflow-composer",
    "aidlc-delivery-agent": "delivery-manager",
    "aidlc-design-agent": "ux-designer",
    "aidlc-developer-agent": "developer",
    "aidlc-devsecops-agent": "devsecops",
    "aidlc-operations-agent": "operations-sre",
    "aidlc-pipeline-deploy-agent": "azure-delivery-engineer",
    "aidlc-product-agent": "product-manager",
    "aidlc-product-lead-agent": "product-lead",
    "aidlc-quality-agent": "quality-engineer",
}

SKILL_TARGETS = {
    "aidlc-issue-report": "privacy-safe-incident-report",
    "aidlc-knowledge": "project-document-knowledge",
    "aidlc-outcomes-pack": "delivery-handover",
    "aidlc-replay": "work-session-replay",
    "aidlc-session-cost": "session-usage-report",
}

PILOT_MAP = {
    "core/agents/aidlc-aws-platform-agent.md": (
        "adapted_for_pilot",
        "bots/azure-platform-architect/SOUL.md",
        "Azure persona authored in the repository; live profile validation is separate.",
    ),
    "core/knowledge/aidlc-aws-platform-agent/infrastructure-guide.md": (
        "adapted_for_pilot",
        PILOT_SKILL,
        "Cloud-neutral lifecycle guidance selectively adapted; AWS examples excluded.",
    ),
    "core/knowledge/aidlc-aws-platform-agent/well-architected-framework.md": (
        "adapted_for_pilot",
        PILOT_SKILL,
        "Principles selectively adapted; Azure guidance follows Microsoft's five-pillar WAF.",
    ),
    "core/knowledge/aidlc-aws-platform-agent/cost-optimization-patterns.md": (
        "adapted_for_pilot",
        PILOT_SKILL,
        "Cost-management principles selectively adapted; AWS products/prices excluded.",
    ),
    "core/knowledge/aidlc-aws-platform-agent/cdk-best-practices.md": (
        "reviewed_not_translated",
        "No Azure translation; see the Azure skill's Microsoft Learn references.",
        "AWS CDK-specific material is preserved only as upstream source.",
    ),
}


def run_git(source: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(source), *args])


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def category_for(source_path: str) -> str:
    if source_path == SOURCE_LICENSE:
        return "license"
    return source_path.split("/", 2)[1]


def migration_for(source_path: str) -> tuple[str, str, str]:
    if source_path in PILOT_MAP:
        return PILOT_MAP[source_path]
    path = Path(source_path)
    if source_path.startswith("core/agents/"):
        bot = AGENT_BOTS.get(path.stem)
        if bot:
            return (
                "pending_persona_conversion",
                f"bots/{bot}/SOUL.md",
                "Mapped to a Hermes Bot persona; source AIDLC lifecycle instructions must be removed or rewritten.",
            )
        return ("needs_manual_mapping", "", "Source preserved; no Hermes persona mapping is defined.")
    if source_path.startswith("core/knowledge/"):
        parts = path.parts
        if len(parts) > 3 and parts[2] == "aidlc-shared":
            if path.name in {"audit-format.md", "state-template.md", "worktree-info-schema.md"}:
                return ("source_reference_only", "", "Runtime-specific contract; not implemented by Hermes Bot packages.")
            if path.name in {"adding-a-repo.md", "ai-dlc-principles.md", "brownfield.md", "knowledge-readme-template.md", "memory-template.md", "rules-reading.md", "verification.md"}:
                return ("adapted_shared_practice", "docs/shared-project-practices.md", "Portable practice retained without AIDLC runtime dependencies.")
            return ("pending_shared_knowledge_review", "", "New upstream file requires manual review.")
        agent_name = parts[2] if len(parts) > 3 else ""
        bot = AGENT_BOTS.get(agent_name)
        if bot == "azure-platform-architect":
            return (
                "pending_relevance_review",
                f"bots/{bot}/skills/azure-platform-engineering/references/{path.name}",
                "Retained in the upstream snapshot; adapt only after Azure relevance and source-specific claims are reviewed.",
            )
        if bot:
            return (
                "pending_knowledge_conversion",
                f"bots/{bot}/skills/{bot}-knowledge/references/{path.name}",
                "Mapped to the related Bot; classify cloud-neutral guidance and update examples before reuse.",
            )
        return ("pending_relevance_review", "", "Source preserved; classify before conversion.")
    if source_path.startswith("core/skills/"):
        parts = path.parts
        bundle = parts[2] if len(parts) > 3 else ""
        target_name = SKILL_TARGETS.get(bundle)
        if not target_name:
            return ("needs_manual_mapping", "", "Source preserved; no Hermes skill mapping is defined.")
        target = f"skills/{target_name}/"
        if "scripts" in parts:
            return (
                "pending_script_review",
                "No direct script port until dependencies, side effects, and privacy behavior are reviewed.",
                "AIDLC-specific executable source remains inert in the upstream snapshot.",
            )
        if path.name == "SKILL.md":
            return (
                "converted_for_hermes",
                f"{target}SKILL.md",
                "Hermes skill draft created; verify its setup and test the installed Bot before production use.",
            )
        if bundle == "aidlc-issue-report":
            return (
                "source_reference_only",
                "No direct port; this schema describes the AIDLC diagnostic bundle.",
                "Retained verbatim in the upstream snapshot; not part of the generic Hermes report skill.",
            )
        return (
            "pending_reference_review",
            f"{target}references/{path.name}",
            "Review format, provenance, privacy, and portability before bundling as a Hermes reference.",
        )
    return ("source_license", "", "Upstream license copied with the source snapshot.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="AIDLC git checkout")
    parser.add_argument("--replace", action="store_true", help="Replace only the managed upstream snapshot")
    args = parser.parse_args()

    source = args.source.resolve()
    repo_root = Path(__file__).resolve().parents[1]
    if not source.is_dir():
        parser.error(f"source checkout does not exist: {source}")
    if source == repo_root or repo_root in source.parents or source in repo_root.parents:
        parser.error("source checkout and destination repository must be separate trees")

    try:
        revision = run_git(source, "rev-parse", "HEAD").decode().strip()
        raw_paths = run_git(source, "ls-tree", "-r", "--name-only", "-z", revision, "--", *SOURCE_GROUPS, SOURCE_LICENSE)
    except subprocess.CalledProcessError as exc:
        parser.error(f"could not read the source git checkout: {exc}")

    source_paths = sorted(path.decode() for path in raw_paths.split(b"\0") if path)
    expected = [p for p in source_paths if p == SOURCE_LICENSE or p.startswith(tuple(g + "/" for g in SOURCE_GROUPS))]
    if not expected or SOURCE_LICENSE not in expected:
        parser.error("source checkout must track the requested core directories and LICENSE")

    destination_root = repo_root / SNAPSHOT_ROOT
    managed_paths = [destination_root / group for group in SOURCE_GROUPS]
    managed_paths.append(destination_root / SOURCE_LICENSE)
    manifest_path = repo_root / MANIFEST
    snapshot_exists = any(path.exists() for path in managed_paths) or manifest_path.exists()
    if snapshot_exists and not args.replace:
        parser.error("managed snapshot already exists; pass --replace to refresh it")
    if snapshot_exists:
        for path in managed_paths:
            if path.is_dir():
                shutil.rmtree(path)
            elif path.exists():
                path.unlink()
        if manifest_path.exists():
            manifest_path.unlink()

    rows: list[dict[str, str]] = []
    for source_path in expected:
        target = destination_root / Path(source_path)
        contents = run_git(source, "cat-file", "blob", f"{revision}:{source_path}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(contents)
        if hashlib.sha256(contents).hexdigest() != sha256(target):
            parser.error(f"copy verification failed: {source_path}")
        status, migration_target, notes = migration_for(source_path)
        rows.append(
            {
                "source_revision": revision,
                "source_path": source_path,
                "snapshot_path": target.relative_to(repo_root).as_posix(),
                "category": category_for(source_path),
                "sha256": sha256(target),
                "migration_status": status,
                "migration_target": migration_target,
                "notes": notes,
            }
        )

    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with manifest_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    counts: dict[str, int] = {}
    for row in rows:
        counts[row["category"]] = counts.get(row["category"], 0) + 1
    print(f"Source revision: {revision}")
    print(f"Files copied and SHA-256 verified: {len(rows)}")
    for name, count in sorted(counts.items()):
        print(f"  {name}: {count}")
    print(f"Manifest: {manifest_path.relative_to(repo_root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
