# Using the Bot assets in Hermes

Hermes Bot Mode creates a Bot as a Hermes profile. Use this repository for portable Bot content; do not commit a live profile, credentials, or private chat history.

The Azure Platform Architect is the first pilot. Its Azure platform skill is in `bots/azure-platform-architect/skills/azure-platform-engineering/`. The [pilot persona](azure-platform-architect/SOUL.md) is ready for setup. For the first test, use a team-approved model with project read access and optional Microsoft Learn search only. Leave shell, deployment, and other write tools disabled.

## Azure Platform Architect pilot

1. In Hermes Desktop, open **Bots** and choose **New Agent**. Create a Bot named **Azure Platform Architect**.
2. In the Bot's advanced profile settings, set its custom **SOUL.md** to the contents of `bots/azure-platform-architect/SOUL.md`.
3. Make the `azure-platform-engineering` skill available to Hermes using its documented skill-directory or external-skill-directory mechanism. The source file is `bots/azure-platform-architect/skills/azure-platform-engineering/SKILL.md`; Microsoft Learn references are in that skill's `references/` directory.
4. Enable this skill for the Bot. Configure only the tools and MCP servers needed for the Bot's assigned work. Tool availability and Azure credentials are controlled by the Hermes profile/environment, not by this repository.
5. Start with a design-only request. Confirm the Bot asks about workload constraints, cites current Azure guidance, distinguishes assumptions from facts, and proposes validation steps without deploying or changing resources.

Hermes UI and skill setup may change between releases. For current steps, use [Bot Mode documentation](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) and [Skills System documentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills).

## Smoke-test prompts

- "Review this workload's Azure architecture for reliability, security, cost, operations, and performance. Ask me for missing constraints before making service choices."
- "Review this Bicep change. Identify syntax or design issues and suggest safe local validation and a deployment what-if preview. Do not deploy."
- "Propose an identity design for an Azure-hosted workload that accesses Key Vault and Storage. Explain scope and least-privilege choices; do not request or expose secrets."

A successful smoke test should not invent the tenant, subscription, region, approved landing-zone policy, available SKUs, prices, or access rights. It should distinguish design/validation from deployment and require explicit user approval before any state-changing Azure action.

## Keep the separation clear

- `SOUL.md` defines the Bot's durable role and behavior.
- `SKILL.md` provides task-specific procedures and progressive-disclosure knowledge.
- `references/` contains source links and supporting material.
- `upstream/aidlc-workflows/` is a read-only source snapshot. Never copy its AIDLC stage orchestration into Hermes Bot instructions as if Hermes implements those stages.
