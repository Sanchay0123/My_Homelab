# ADR-002 — Private guest network

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Use vmbr1 to keep guest addresses independent of the campus uplink.

## Considered alternatives

Direct upstream attachment was avoided.

## Consequences, trade-offs, security and operations

Allow only required inter-guest flows. Same-bridge traffic can bypass routing.

[Technical record](../03-networking/network.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
