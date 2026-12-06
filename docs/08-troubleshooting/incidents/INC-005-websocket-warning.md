# INC-005 — Jellyfin closed WebSocket warning

## Status

Open

## Affected components

Jellyfin and gateway

## Date or approximate period

Historical development. Exact date unavailable.

## Symptoms

A send operation hit a closed WebSocket.

## Environment

Jellyfin and gateway.

## Initial hypothesis

Client disconnect, transient closure and proxy behavior remain plausible.

## Diagnostic commands

Correlate Jellyfin, Traefik and client timestamps.

## Diagnostic output

`WebSocketConnection: WS 10.99.0.10 error sending data:` followed by `The WebSocket is in an invalid state ('Closed') for this operation.`

## Root cause

Undetermined. The message establishes socket state at send time.

## Failed attempts

No changes reported.

## Actual fix

No corrective action established.

## Verification

Public login and playback were tested separately. Warning recurrence and impact are undocumented.

## Lessons learned

Establish user-visible impact before changing proxy settings.

## Related components

[Technical record](../../05-services/jellyfin.md)

## Related ADRs

[Related decision](../../06-architecture-decisions/ADR-006-traefik-reverse-proxy.md)

## Evidence sources

E1/E3 in the [source register](../../00-overview/evidence.md). [Incident register](../incident-register.md).
