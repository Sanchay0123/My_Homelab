# ADR-017 — Retire the deletion experiment

## Status and context

Retirement accepted. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Drop the historical CleanArr experiment. End-to-end destructive behavior was never proven and final rationale is undocumented.

## Considered alternatives

Further development was possible. No additional proven approach was supplied.

## Consequences, trade-offs, security and operations

Keep the experiment out of operations. Verify residual artifacts privately before cleanup.

[Technical record](../07-history/cleanarr-experiment.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
