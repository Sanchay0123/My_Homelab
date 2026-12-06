# ADR-010 — Keep Proxmox private

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Retire direct public management following the temporary tunnel test.

## Considered alternatives

Public management was tried with origin TLS verification disabled.

## Consequences, trade-offs, security and operations

Reduced exposure requires a private admin path. Verify old DNS and route removal.

[Technical record](../12-security/threat-model.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
