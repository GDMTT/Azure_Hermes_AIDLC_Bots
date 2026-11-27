---
name: delivery-handover
description: Use when preparing a concise project or release handover for its next owner.
version: 0.1.0
metadata:
  hermes:
    tags: [Handover, Delivery, Documentation, Operations]
---

# Delivery Handover

Produce a practical handover from the repository, user-provided records, and test/deployment evidence that actually exists. Do not infer workflow stage counts or claim successful checks without evidence.

## When to use

- The user asks for a project closeout, delivery summary, release handover, or operations handoff.
- A team needs a concise guide to continue work without reconstructing the whole conversation.

## Procedure

1. Confirm the intended audience and deliverable location. Inspect the repository's README, architecture/decision records, deployment files, and relevant runbooks.
2. Read the current working-tree status before writing. Preserve unrelated user changes; do not overwrite existing handover documentation without reviewing it.
3. Record the product/workload purpose, delivered scope, key design decisions, repository map, setup prerequisites, and known limitations using source-backed facts.
4. List exact build/test commands only when found in the repository or verified by execution. Label checks as passed, failed, skipped, or not run; include the observed result.
5. Describe deployment and rollback steps only from existing IaC, pipelines, or approved docs. Never deploy resources as part of writing a handover.
6. Identify unresolved risks, assumptions, owners, and recommended next actions. Do not invent owners, dates, environment names, or compliance status.
7. Write the requested artifact (default suggestion: `OUTCOMES.md`) only with user authorization for the path. Review the diff for secrets and unsupported claims.

## Suggested structure

- Summary and scope
- Architecture and important decisions
- Repository layout
- Prerequisites and local setup
- Build and test evidence
- Deployment/rollback references
- Security, operations, and cost notes
- Known gaps and next actions
- Sources and owners (only when verified)

## Pitfalls

- A plan or pipeline configuration is not proof of a deployment.
- A successful command is not proof that production is healthy.
- Do not include credentials, tokens, secret values, or unnecessary personal data.

## Verification

Check every factual assertion against a file, a user-provided source, or command output. Confirm the target file and summarize what was added, what was verified, and what remains unknown.
