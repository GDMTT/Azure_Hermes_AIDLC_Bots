---
name: work-session-replay
description: Use when the user requests a factual recap or timeline of work in a session.
version: 0.1.0
metadata:
  hermes:
    tags: [Session, Recap, Audit, Reporting]
---

# Work Session Replay

Create a readable, evidence-based narrative of work already performed. Use the current conversation or records the user explicitly provides; this skill does not assume access to an AIDLC audit log or hidden workflow state.

## When to use

- The user asks what happened, why decisions were made, or requests a session recap for a teammate.
- The user needs a technical or executive timeline based on available records.

## Procedure

1. Set the time and scope. State whether the source is the current conversation, a transcript, a repository history, or another file.
2. Extract events in chronological order from the available source. Separate user decisions, agent actions, command results, and unresolved follow-ups.
3. Cite concrete evidence for changes and results: commit IDs, file paths, command outputs, and links where available.
4. Summarize key decisions, alternatives, validation, risks, and next steps. Keep counts only when a reliable source provides them.
5. Do not infer hidden events, approvals, durations, stage counts, token usage, or causes from incomplete logs.
6. Render in chat by default. Write a report file only when the user asks for one and identifies or approves its location.

## Output shape

- Scope and source material
- Timeline
- Decisions and rationale
- Changes and verification
- Open questions and next steps

## Privacy

Remove or mask secrets, access tokens, customer data, and unnecessary personal details. Do not upload or forward a transcript unless the user explicitly authorizes the destination.

## Verification

Make sure every timeline claim is grounded in the source material. Label gaps and ambiguity rather than filling them with plausible detail.
