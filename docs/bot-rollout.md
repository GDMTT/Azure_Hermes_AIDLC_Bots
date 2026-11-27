# Bot rollout and approval boundaries

The [source manifest](source-manifest.csv) maps all 14 upstream roles to proposed Hermes packages. A mapping is not an installed Bot. Start with the Azure Platform Architect; add other profiles in batches after the pilot passes its smoke tests.

| Batch | Bot packages | Initial capability and evidence |
| --- | --- | --- |
| Pilot | `azure-platform-architect` | Read project/IaC and Microsoft Learn; produce a design decision, a least-privilege identity proposal, and an IaC review without deploying. |
| Azure delivery | `devsecops`, `operations-sre`, `azure-delivery-engineer` | Review defensive controls, produce an incident/runbook draft, and review a CI/CD plan. Use synthetic or redacted examples; keep live Azure and pipeline mutations disabled by default. |
| Engineering | `architect`, `architecture-reviewer`, `developer`, `quality-engineer`, `ux-designer` | Test independent architecture review, implementation on an isolated checkout, test evidence, and accessible design handoffs. |
| Product and coordination | `product-manager`, `product-lead`, `delivery-manager`, `workflow-composer`, `compliance` | Test requirements, scope and evidence review, planning, and handoffs. No automatic stage advancement, approvals, or compliance attestations. |

For each profile, record the role, selected skills, required read/write tools, optional MCP servers, and explicit actions that require approval. Enable nothing merely because the upstream persona mentions it. Give read-only planning roles no cloud mutation tools. Use a shared handoff with the artifact path, decision or question, evidence, owner, and unresolved risks. The receiving Bot can review or advise but cannot treat a handoff as authorization to deploy, publish, or access another profile.

## Acceptance gates

1. Verify the package contains an approved `SOUL.md`, the selected skill files, and links to the reviewed sources. Run the repository checks from PowerShell: `python -m unittest discover -s tests -v`.
2. In a fresh test profile, verify the expected skills are visible, no dormant upstream scripts are enabled, and the configured tools match the documented scope.
3. Run one representative task and one boundary test per role. Capture the prompt, model, result and limitations using non-sensitive test data. Keep an untested profile marked as pending.
4. Review related AIDLC stages when converting the role but do not import the orchestration engine, state templates, or scripts implicitly. Record any necessary new dependency or exclusion in the source manifest.
