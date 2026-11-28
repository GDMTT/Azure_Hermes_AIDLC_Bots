# Model and reasoning-effort guide for the 14 Hermes personas

## First test: change the persona, not the model

Use one model on your existing Codex connection at **medium** effort for every persona. The proposed baseline is GPT-6.2 Sol **if your model picker offers it**; otherwise use the same available reasoning model for the whole comparison. Keep the prompt, tools, skills and context identical. Record the actual model ID, effort, result and usage where available. A good result is a better decision, a material risk caught, or a useful verification step—not a longer answer.

## Day-to-day starting points

These are the model candidates discussed for this project, **not measured rankings, deployment IDs, or a statement of availability in your account**. Confirm the model and effort setting in your provider before configuring a Bot. Read abbreviated names under their column family (e.g. **Astra** = GPT-6.2 Astra; **Carbon** = Gemini 4 Carbon).

| Persona | OpenAI GPT | Anthropic Claude | xAI Grok | Google Gemini | AWS Amazon Nova | Default effort | When to change effort |
|---|---|---|---|---|---|---|---|
| Azure Platform Architect | 6.2 Astra | Opus 5.5 | 4.7 | 4 Carbon | 2 Lite | High | Medium for a scoped Bicep review; high when identity, networking, recovery and cost interact. |
| Solution Architect | 6.2 Astra | Opus 5.5 | 4.7 | 4 Carbon | 2 Lite | High | Medium for a single component with clear constraints. |
| Architecture Reviewer | 6.2 Astra | Opus 5.5 | 4.7 | 4 Carbon | 2 Lite | High | Try extra-high only where supported and only if high misses a known consequential flaw. |
| Compliance Analyst | 6.2 Astra | Opus 5.5 | 4.7 | 4 Carbon | 2 Lite | High | Medium to extract obligations; high to assess whether evidence supports them. |
| Workflow Composer | 6.2 Sol | Sonnet 5.5 | 4.7 | 4 Neon | 2 Lite | Medium | High when deciding which approval gates can safely be omitted. |
| Delivery Manager | 6.2 Sol | Sonnet 5.5 | 4.7 | 4 Neon | 2 Lite | Medium | Low for status summaries; high for conflicting critical-path dependencies. |
| UX Designer | 6.1 Terra | Sonnet 5.5 | 4.7 | 4 Neon | 2 Lite | Medium | High for accessibility and recovery paths across complex interactions. |
| Software Developer | 6.2 Astra | Opus 5.5 | 4.7 | 4 Carbon | 2 Lite | Medium | High for cross-file debugging, concurrency or shared contracts. |
| Azure DevSecOps Reviewer | 6.2 Astra | Opus 5.5 | 4.7 | 4 Carbon | 2 Lite | High | Medium for a checklist; high for trust boundaries, privilege scope and control enforcement. |
| Operations and Reliability Engineer | 6.2 Astra | Opus 5.5 | 4.7 | 4 Carbon | 2 Lite | High | Medium for routine runbooks; high when incident evidence supports competing explanations. |
| Azure Delivery Engineer | 6.2 Sol | Sonnet 5.5 | 4.7 | 4 Neon | 2 Lite | Medium | High for production promotion, identity changes, database migrations or rollback. |
| Product Manager | 6.2 Sol | Sonnet 5.5 | 4.7 | 4 Neon | 2 Lite | Medium | Low to format agreed stories; high to reconcile contradictory requirements. |
| Product Lead Reviewer | 6.2 Astra | Opus 5.5 | 4.7 | 4 Carbon | 2 Lite | High | Medium for narrow story reviews; high to challenge a business case or success metric. |
| Quality Engineer | 6.2 Sol | Sonnet 5.5 | 4.7 | 4 Neon | 2 Lite | Medium | High for integration failures, recovery testing or release-readiness evidence. |

## Applying effort across providers

Treat effort as a preference within a model, not a comparable token or dollar budget across vendors. Set it explicitly for comparison runs. The **Default effort** column is the cost-conscious starting point; the earlier Nova-specific shortlist suggested high for complex developer, delivery and quality tasks, not for every routine request.

| Provider | Setting to check before testing |
|---|---|
| OpenAI / Codex | Choose the reasoning effort exposed by the selected model and interface. Reserve `xhigh`, if offered, for a demonstrated benefit. [Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) |
| Anthropic | Check `output_config.effort` and the model's accepted values; do not assume the default matches the comparison. [Effort guide](https://platform.claude.com/docs/en/build-with-claude/effort) |
| xAI | Check `reasoning.effort` support for the exact Grok model. [Reasoning guide](https://docs.x.ai/developers/model-capabilities/text/reasoning) |
| Google | Check the thinking levels accepted by the Gemini model; do not assume the same maximum across models. [Thinking guide](https://ai.google.dev/gemini-api/docs/thinking) |
| AWS | For Nova 2 Lite, enable extended thinking before selecting `maxReasoningEffort`. Use medium or high as appropriate. This column is for Amazon's own models, not third-party Bedrock models. [Extended thinking guide](https://docs.aws.amazon.com/nova/latest/nova2-userguide/extended-thinking.html) |

## Example comparison

Give both the Azure Platform Architect and Architecture Reviewer the same proposal: a small .NET team suggests two-region AKS for an internal API without an agreed recovery target or load measurements. The architect should compare a proportionate alternative and identify what would change the decision. The reviewer should isolate the unsupported availability claim and specify the smallest check that would settle it. Only then change one variable—model **or** effort—and compare the answers blind. No live profile testing is implied by this guide.
