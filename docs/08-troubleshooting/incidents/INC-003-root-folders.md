# INC-003 — Seerr API root-folder mismatch

## Status

Resolved

## Affected components

Seerr, Radarr and Sonarr

## Date or approximate period

Historical development. Exact date unavailable.

## Symptoms

Requests had integration trouble with `/movies` and `/tv`.

## Environment

Seerr, Radarr and Sonarr.

## Initial hypothesis

The selected paths disagreed with backend roots.

## Diagnostic commands

Compare Seerr choices to each backend's root folders.

## Diagnostic output

Reported corrected paths were `/data/movies` and `/data/tv`.

## Root cause

Application API roots and other mount namespaces were conflated.

## Failed attempts

The original selections were unsuitable.

## Actual fix

Choose the backend-visible roots in Seerr.

## Verification

Requests went through. TV completes end-to-end.

## Lessons learned

Trace API values independently of bind destinations.

## Related components

[Technical record](../../05-services/seerr.md)

## Related ADRs

[Related decision](../../06-architecture-decisions/ADR-016-sonarr-and-radarr-automation.md)

## Evidence sources

E1/E2 in the [source register](../../00-overview/evidence.md). [Incident register](../incident-register.md).
