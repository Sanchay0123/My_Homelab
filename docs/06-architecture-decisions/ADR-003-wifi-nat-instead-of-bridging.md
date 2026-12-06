# ADR-003 — Wi-Fi NAT

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Route and masquerade guest traffic through wlp3s0. Ordinary Wi-Fi client mode does not transparently carry guest MAC addresses.

## Considered alternatives

Wi-Fi bridging was rejected.

## Consequences, trade-offs, security and operations

Uplink failure affects guests. Inspect forwarding, NAT and firewall separately.

[Technical record](../03-networking/network.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
