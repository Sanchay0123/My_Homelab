# ADR-004 — Cloudflare Tunnel

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Use a persistent outbound connector on VM 100 for selected public services on university Wi-Fi.

## Considered alternatives

Port forwarding and Tailscale were rejected.

## Consequences, trade-offs, security and operations

Cloudflare and the connector become dependencies. Protect account and token access.

[Technical record](../04-remote-access/cloudflare.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
