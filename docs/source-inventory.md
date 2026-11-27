# Upstream source inventory

The source snapshot in `upstream/aidlc-workflows/` was generated from [`awslabs/aidlc-workflows`](https://github.com/awslabs/aidlc-workflows) at commit `9889bf329547cb8c06b0ec591941d78bd05c87ed`.

## Snapshot contents

| Source area | Files | Handling |
| --- | ---: | --- |
| `core/agents/` | 14 | Preserved verbatim and mapped to 14 Hermes Bot targets in the manifest. The platform persona is authored; the other persona conversions remain pending. |
| `core/skills/` | 24 | Preserved verbatim. All five skill entry points have Hermes-compatible drafts under `skills/`; AIDLC scripts remain inert and are not ported without review. |
| `core/knowledge/` | 61 | Preserved verbatim. Three platform knowledge files informed the Azure skill; remaining files are mapped or queued for relevance review. |
| `LICENSE` | 1 | Preserved with the upstream snapshot. The source repository declares MIT No Attribution (MIT-0). |
| **Total** | **100** | SHA-256 checksums and migration status are recorded in [`source-manifest.csv`](source-manifest.csv). |

This is a targeted source snapshot, not a copy of the complete AIDLC runtime. It contains all tracked files in the three requested core areas plus the upstream license. AIDLC stage definitions and other dependencies should be added only when a concrete Bot requirement needs them.

## Refreshing the snapshot

PowerShell is the default shell for this project. Run from this repository using a separate AIDLC checkout:

```powershell
python .\scripts\snapshot_aidlc_sources.py --source "C:\path\to\aidlc-workflows"
```

The script records the checkout's current Git commit, copies tracked files, verifies each copy by SHA-256, and regenerates the manifest. The first run refuses to replace an existing snapshot. To refresh it intentionally:

```powershell
python .\scripts\snapshot_aidlc_sources.py --source "C:\path\to\aidlc-workflows" --replace
```

`--replace` only replaces the managed `upstream/aidlc-workflows/core/{agents,skills,knowledge}/` trees, its `LICENSE`, and `docs/source-manifest.csv`. It does not edit `bots/`, this inventory, or other Azure adaptations. Review the resulting diff and migration statuses after every refresh.

## Migration rules

- Treat the snapshot as read-only upstream evidence; author Hermes assets under `bots/`.
- Every manifest row has a source path, snapshot destination, source revision, checksum, and current migration status.
- Only the AWS platform agent and selected platform knowledge files are marked as adapted for the pilot. Other source files are inventoried and preserved, but remain pending review.
- AIDLC-specific scripts are dormant source material, not automatically enabled Hermes capabilities.
- Preserve applicable license and attribution information when adapting or distributing source-derived content.

## Pilot source mapping

| AIDLC source | Hermes destination/disposition | Notes |
| --- | --- | --- |
| `core/agents/aidlc-aws-platform-agent.md` | `bots/azure-platform-architect/SOUL.md` | Persona rewritten for Azure; AIDLC frontmatter and stage-routing instructions are not copied. |
| `core/knowledge/aidlc-aws-platform-agent/infrastructure-guide.md` | `bots/azure-platform-architect/skills/azure-platform-engineering/SKILL.md` | Only cloud-neutral lifecycle practices are reused. |
| `core/knowledge/aidlc-aws-platform-agent/well-architected-framework.md` | Same Azure platform skill | Reframed for the Azure Well-Architected Framework and its five pillars. |
| `core/knowledge/aidlc-aws-platform-agent/cost-optimization-patterns.md` | Same Azure platform skill | General cost discipline is retained; AWS service and pricing advice is not. |
| `core/knowledge/aidlc-aws-platform-agent/cdk-best-practices.md` | No direct translation | AWS CDK-specific; retained only in the source snapshot. The pilot uses Microsoft Learn guidance for Bicep and Azure deployment. |

The pilot's Azure technical references are maintained in `bots/azure-platform-architect/skills/azure-platform-engineering/references/microsoft-learn.md`. The related AIDLC source materials and current conversion status are recorded in `docs/source-manifest.csv`.
