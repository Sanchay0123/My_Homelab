# ADR-012 — Docker in CT 102

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Group services that share media libraries on one Docker host.

## Considered alternatives

Evaluation of Docker in a VM undocumented.

## Consequences, trade-offs, security and operations

Shared Proxmox kernel and common mounts increase coupling. Inspect privileges and nesting.

[Technical record](../02-proxmox/virtualization.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
