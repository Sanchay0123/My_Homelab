# INC-004 — Seerr could not retrieve Radarr queue

## Status

Partially Resolved

## Affected components

Seerr and Radarr

## Date or approximate period

Historical development. Exact date unavailable.

## Symptoms

The download tracker logged a retrieval failure.

## Environment

Seerr and Radarr.

## Initial hypothesis

Possible connectivity, authentication or backend response problems.

## Diagnostic commands

Compare Seerr and Radarr logs around the same timestamp and verify queue access independently.

## Diagnostic output

`[error][Download Tracker]: Unable to get queue from Radarr server: Radarr`

## Root cause

Undetermined. Root-folder correction does not establish a queue failure cause.

## Failed attempts

No diagnosis history supplied.

## Actual fix

No queue-specific remediation established.

## Verification

Requests later went through. Queue recovery remains undocumented.

## Lessons learned

Validate submission and tracking separately.

## Related components

[Technical record](../../05-services/seerr.md)

## Related ADRs

[Related decision](../../06-architecture-decisions/ADR-016-sonarr-and-radarr-automation.md)

## Evidence sources

E1/E3 in the [source register](../../00-overview/evidence.md). [Incident register](../incident-register.md).
