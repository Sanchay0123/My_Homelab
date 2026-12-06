# ADR-009 — Avoid router port forwarding

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Use outbound connections under university router constraints.

## Considered alternatives

Inbound forwarding was excluded.

## Consequences, trade-offs, security and operations

The gateway relies on permitted outbound transport. Review public origins directly in the tunnel.

[Technical record](../04-remote-access/cloudflare.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
