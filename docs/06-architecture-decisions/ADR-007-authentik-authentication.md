# ADR-007 — Authentik for Seerr

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Apply a separate identity boundary to public requests. Jellyfin uses application login.

## Considered alternatives

Alternative identity products undocumented.

## Consequences, trade-offs, security and operations

SSO outage affects requests. Verify MFA and alternate-path restrictions.

[Technical record](../04-remote-access/authentik.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
