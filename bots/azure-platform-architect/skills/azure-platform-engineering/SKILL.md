---
name: azure-platform-engineering
description: Use when designing or reviewing Azure workloads, landing zones, and infrastructure as code.
version: 0.1.0
metadata:
  hermes:
    tags: [Azure, Architecture, Bicep, Terraform, Security, FinOps]
---

# Azure Platform Engineering

Use this skill to design or review an Azure workload and its infrastructure. It provides guidance and validation steps; it does not authorize cloud changes or replace organization-specific landing-zone controls.

## When to use

- Designing or reviewing an Azure-hosted application or platform component.
- Selecting Azure services, infrastructure as code (IaC), identity, networking, observability, or deployment controls.
- Reviewing a Bicep or Terraform change for safety and operational readiness.

Do not use it to invent an organization's tenant/subscription hierarchy, bypass landing-zone guardrails, or deploy resources without explicit authorization.

## Procedure

### 1. Establish the requirements and boundaries

Identify the workload's purpose, users, business criticality, data classification, regulatory and residency requirements, expected load, availability and recovery objectives, budget, team skills, existing Azure estate, and delivery standards. Mark unknowns as questions or assumptions. Do not invent a region, SKU, quota, price, or service capability.

Separate decisions owned by the cloud platform team from decisions owned by the workload team. Azure landing zones distinguish a platform foundation (shared governance and capabilities) from workload landing zones that operate within its guardrails. Confirm the organization's actual ownership model rather than assuming it matches a reference architecture.

### 2. Evaluate the design against Azure guidance

Use the Azure Well-Architected Framework's five pillars:

- Reliability
- Security
- Cost Optimization
- Operational Excellence
- Performance Efficiency

Prioritize recommendations based on workload requirements. State important trade-offs; do not treat every checklist item as mandatory for every workload. Use Cloud Adoption Framework landing-zone guidance for organization-wide governance and platform foundations; use Well-Architected guidance for workload quality.

### 3. Choose services and IaC from evidence

Select Azure services only after understanding requirements, constraints, team capability, and existing standards. Do not map another cloud's product names one-to-one to Azure. Verify current service capabilities, regional availability, quotas, API versions, and status in Microsoft Learn before relying on them.

Follow the repository's existing IaC and deployment convention. Bicep is an Azure-native option; Terraform/OpenTofu may fit an established organizational standard or a genuine multi-cloud requirement. Do not introduce a new tool without explaining its benefits, operating burden, and migration implications.

For Bicep reviews, consider clear parameter names/descriptions, safe defaults, current resource API versions, implicit dependencies where appropriate, secure handling of outputs, and the configured linter/build checks. For Terraform, follow the repository's pinned provider/module versions, state backend, formatting, validation, and plan conventions.

### 4. Design identity, security, and network boundaries

Prefer Microsoft Entra-based authentication and managed identities for Azure-hosted workloads when supported. Assign narrowly scoped Azure RBAC roles; distinguish resource authorization from tenant identity administration. Use privileged elevation only through the organization's approved process.

Keep secrets out of source, prompts, logs, and generated artifacts. Prefer a managed identity for service-to-service access where supported; otherwise use the approved credential lifecycle and secret store. Review public exposure, private connectivity, DNS, egress, segmentation, and operational ownership as a complete design rather than assuming a single network control solves them.

Map regulatory and organizational requirements to concrete controls and evidence. Label unverified compliance claims; do not promise certification based on a design review.

### 5. Plan operations, resiliency, and cost

Define service-level indicators/objectives, structured logs, metrics, traces, alert ownership, retention, incident runbooks, backup/restore, recovery objectives, and capacity assumptions. Consider Azure Monitor, Log Analytics, and Application Insights where suitable, but verify current capabilities and costs for the selected setup.

For cost, identify major cost drivers and assumptions. Use current pricing sources or the Azure pricing calculator when an estimate is requested. Treat telemetry ingestion and retention, network egress, availability choices, and environment count as possible cost factors; do not fabricate prices or guarantee savings.

### 6. Validate safely

Start with local, non-mutating checks already used by the repository. For example, run the configured Bicep linter/build or Terraform formatting/validation checks. Review the complete diff and make sure deployment targets and parameters are explicit.

A Bicep `what-if` can preview predicted resource changes without applying them, but the operation can require deployment-level permissions. Confirm the signed-in account, target scope, and user authorization before requesting it. Explain preview limitations and unresolved expressions. Never follow a preview with an apply/create/update/delete action unless the user explicitly approves that action and target.

Never run a deployment or mutate Azure resources merely because a plan, pipeline, or preview exists. Stop before destructive or irreversible changes and describe the impact.

### 7. Report the result

Use only the sections needed:

1. Recommendation and rationale.
2. Requirements, assumptions, and open questions.
3. Options and trade-offs.
4. Identity, security, governance, and network boundaries.
5. Reliability, operations, recovery, and cost drivers.
6. Validation performed and results (or why a check could not run).
7. Current Microsoft Learn sources.

Distinguish verified facts, recommendations, and assumptions. Do not claim that a tool, validation, identity check, or deployment succeeded unless it actually ran and returned that result.

## Pitfalls

- Azure landing-zone patterns are guidance, not proof of the user's organization topology.
- The Azure Well-Architected Framework has five pillars; do not import another provider's pillar list as if it were Microsoft's framework.
- Bicep `what-if` is a preview, not a deployment, but it can require permissions comparable to deployment.
- Service names do not prove feature parity across clouds; verify the actual capability and region.
- Never commit live Hermes profile data, Azure credentials, tokens, client secrets, or private keys.

## References

See `references/microsoft-learn.md` for the official Microsoft sources used to ground this skill.
