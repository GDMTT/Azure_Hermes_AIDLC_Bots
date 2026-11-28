# Shared practices for repository work

Use this checklist alongside the existing project-document-knowledge and delivery-handover skills. It describes project artifacts, not profile memory or an automated workflow.

1. **Scope:** Identify the requested outcome and the repositories already authorized for it. Record each checkout, branch, revision, owner if known, and any uncommitted work. A reference to another repository is not authorization to clone or modify it.
2. **Ground the decision:** Locate the team's actual policy section and its scope. An empty template is not policy. If sources disagree, cite both and ask the responsible person rather than silently choosing. Catalog sources by title, path, purpose and revision instead of copying private material into another profile.
3. **Protect existing behavior:** Trace the changed interface to its consumers. Run the relevant baseline before changing code, retain known failures, and identify the smallest reversible change. Never reset unrelated work to obtain a clean baseline.
4. **Verify coverage:** Connect each material requirement to an artifact and an observed check. Record the command, revision, result and any untested case. A successful build alone does not demonstrate recovery, accessibility, or production readiness.
5. **Hand off:** State the decision, evidence, alternatives rejected, outstanding risk and next owner. Mark assumptions separately. Use human review for consequential decisions; this record is not authorization for deployment or publication.

| Requirement | Artifact/location | Baseline | Check and result | Remaining gap/owner |
| --- | --- | --- | --- | --- |
| Example: preserve existing API response | Approved contract and affected consumer | Existing contract test | Record actual command and output | Name untested consumers |

The upstream audit event registry, runtime state template, and worktree command schema remain reference-only: no Hermes emitter or orchestrator implements those contracts in this project.
