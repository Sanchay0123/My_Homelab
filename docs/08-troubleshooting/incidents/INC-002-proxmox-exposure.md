# INC-002 — Temporary public management route

## Status

Superseded

## Affected components

Proxmox and Cloudflare

## Date or approximate period

Historical development. Exact date unavailable.

## Symptoms

A temporary public hostname pointed to `https://<PVE_MANAGEMENT_IP>:8006`.

## Environment

Proxmox and Cloudflare.

## Initial hypothesis

The route exercised direct origin reachability.

## Diagnostic commands

Privately inspect active DNS and tunnel origin definitions.

## Diagnostic output

Origin TLS verification was disabled per the brief.

## Root cause

The test deliberately published a management origin and waived origin identity verification.

## Failed attempts

No further attempts recorded.

## Actual fix

Terminate the experiment and keep management private.

## Verification

Policy confirmed. Route removal evidence unavailable.

## Lessons learned

An outbound connector can still expose a sensitive admin interface.

## Related components

[Technical record](../../12-security/threat-model.md)

## Related ADRs

[Related decision](../../06-architecture-decisions/ADR-010-private-proxmox-management.md)

## Evidence sources

E1/E2 in the [source register](../../00-overview/evidence.md). [Incident register](../incident-register.md).
