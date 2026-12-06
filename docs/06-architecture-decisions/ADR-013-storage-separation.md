# ADR-013 — Separate system and bulk storage

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Use a 512 GB NVMe system tier and a separate bulk tier. The old HDD raised SMART concerns.

## Considered alternatives

Critical state on the old HDD was considered unsuitable.

## Consequences, trade-offs, security and operations

Mount order matters. Independently back up critical data and confirm the 2 TB migration state.

[Technical record](../09-storage/storage.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
