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

PILOT_MAP = {
    "core/agents/aidlc-aws-platform-agent.md": (
        "adapted_for_pilot",
        "bots/azure-platform-architect/SOUL.md",
        "Persona adapted; original retained verbatim in the source snapshot.",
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
    if source_path.startswith("core/agents/"):
        return ("pending_bot_mapping", "", "Source preserved; Bot mapping remains to be reviewed.")
    if source_path.startswith("core/knowledge/"):
        return ("pending_relevance_review", "", "Source preserved; adapt, share, or exclude after review.")
    if source_path.startswith("core/skills/"):
        return (
            "pending_security_and_fit_review",
            "",
            "Source preserved; AIDLC scripts and workflow assumptions are not enabled as Hermes skills.",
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
        raw_paths = run_git(source, "ls-files", "-z", "--", *SOURCE_GROUPS, SOURCE_LICENSE)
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
        source_file = source / Path(source_path)
        if not source_file.is_file():
            parser.error(f"tracked source file is missing: {source_path}")
        target = destination_root / Path(source_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_file, target)
        if sha256(source_file) != sha256(target):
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
