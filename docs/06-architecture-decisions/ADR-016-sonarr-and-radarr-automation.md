# ADR-016 — Separate movie and TV automation

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Use Radarr for movies and Sonarr for episodes, with Seerr dispatching requests.

## Considered alternatives

Alternative media platforms undocumented.

## Consequences, trade-offs, security and operations

Distinct roots and histories aid diagnosis. Protect management surfaces and verify each backend root.

[Technical record](../05-services/workflows.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
