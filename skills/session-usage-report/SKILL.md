---
name: session-usage-report
description: Use when asked to report actual model usage or session cost from available telemetry.
version: 0.1.0
metadata:
  hermes:
    tags: [Usage, Cost, Session, Reporting]
---

# Session Usage Report

Report usage or cost only from actual, attributable usage data available in the current Hermes session, an official provider report, or a user-supplied export. This skill does not estimate tokens from file sizes, message counts, or elapsed time.

## When to use

- The user requests actual token use, model usage, provider cost, or a session usage report.
- A verified session export or usage API is available for the specific period and profile.

## Procedure

1. Identify the profile, session, provider, model, and time range the user wants. Do not mix different profiles or sessions.
2. Check which trustworthy usage fields are actually available. Record the source and whether costs are billed, estimated, cached, or missing.
3. Report only observed values. If pricing is needed, use the provider's current pricing source and state assumptions; do not present a calculation as a bill.
4. When a field is unavailable, say “not available from the data I can access.” Do not reconstruct token counts or costs from transcript size.
5. If writing an artifact, include the data source, range, model/provider, units, and limitations. Avoid exposing credentials or private account identifiers.

## Pitfalls

- Elapsed time is not token usage.
- File size is not a defensible token estimate.
- A model's public price does not prove the user's billed price; contracts, discounts, routing, caching, and retries can differ.
- Never claim provider billing totals without a billing statement or authoritative usage report.

## Verification

Trace each reported number to a specific data source and preserve its units and time window. If the source is incomplete, disclose the gap.
