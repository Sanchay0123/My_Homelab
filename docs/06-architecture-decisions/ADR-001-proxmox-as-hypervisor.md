# ADR-001 — Proxmox VE 9

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Use one host to manage VMs and LXC with different kernel boundaries.

## Considered alternatives

Alternative hypervisors undocumented.

## Consequences, trade-offs, security and operations

Shared administration and a shared hardware failure domain. Reserve host resources and keep administration private.

[Technical record](../02-proxmox/virtualization.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
