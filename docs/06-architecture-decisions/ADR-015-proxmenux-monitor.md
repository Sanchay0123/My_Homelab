# ADR-015 — Host-level monitoring

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Run ProxMenux Monitor 1.2.9 directly under host systemd for node and guest telemetry.

## Considered alternatives

Other products undocumented.

## Consequences, trade-offs, security and operations

Monitoring works independently of CT 102. Restrict access to LAN and test persistence.

[Technical record](../05-services/proxmenux-monitor.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
