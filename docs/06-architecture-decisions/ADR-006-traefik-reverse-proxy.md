# ADR-006 — Traefik routing

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Use one loopback origin with hostname routers and private upstreams.

## Considered alternatives

Other proxy comparisons undocumented.

## Consequences, trade-offs, security and operations

Centralized routes create one common dependency. Check origin binding and upstream reachability.

[Technical record](../04-remote-access/traefik.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
