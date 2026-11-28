# Azure Hermes AIDLC Bots

Azure-focused Hermes Bot assets derived from the agent, skill, and knowledge sources in [AWS AIDLC Workflows](https://github.com/awslabs/aidlc-workflows).

This repository keeps the upstream source snapshot separate from Azure-adapted Hermes assets. AIDLC agent files are source material; they are not loaded by Hermes as Bots without conversion. Hermes Bots are profiles with their own persona (`SOUL.md`), selected skills, model, memory, and tool permissions. AIDLC stage routing and approval gates are not included.

## Current status

- All 14 AIDLC agent roles and the five core skill bundles are inventoried and mapped to Hermes targets in `docs/source-manifest.csv`; all 14 repository personas and five shared skill drafts are authored. Role-specific knowledge conversion remains in progress; live testing is deferred.
- The Azure Platform Architect skill draft is available at `bots/azure-platform-architect/skills/azure-platform-engineering/`. Its [persona](bots/azure-platform-architect/SOUL.md) is ready for profile testing.
- The migration is tracked in [issue #1](https://github.com/GDMTT/Azure_Hermes_AIDLC_Bots/issues/1).

## Repository layout

- `bots/` — Bot packages and setup guidance.
- `skills/` — five reusable Hermes skill drafts adapted from AIDLC.
- [`docs/bot-rollout.md`](docs/bot-rollout.md) — rollout batches, tool boundaries, and acceptance gates.
- `upstream/aidlc-workflows/` — verbatim source snapshot; do not edit by hand.
- `docs/source-manifest.csv` — source revision, source path, checksum, and migration status for each snapshotted file.
- `docs/source-inventory.md` — inventory, provenance, and refresh procedure.
- `scripts/snapshot_aidlc_sources.py` — reproducible snapshot/update tool.

See the [persona model and reasoning-effort guide](docs/persona-models-and-effort.md) for the five-vendor comparison and recommended test baseline.

## First Bot

See [`bots/azure-platform-architect/`](bots/azure-platform-architect/) for the initial Bot persona, Azure platform engineering skill, and Microsoft Learn references. See [`bots/README.md`](bots/README.md) for setup and smoke-test steps in Hermes Bot Mode.

## Source refresh

The snapshot script only manages the `upstream/aidlc-workflows/` source trees and `docs/source-manifest.csv`; it does not touch Bot assets. See [Source inventory](docs/source-inventory.md) before refreshing. Never copy credentials or live Hermes profile data into this repository.
