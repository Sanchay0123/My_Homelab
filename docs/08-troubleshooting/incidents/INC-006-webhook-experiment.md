# INC-006 — CleanArr webhook validation

## Status

Superseded

## Affected components

Historical CleanArr, CT 102 and Jellyfin

## Date or approximate period

Historical development. Exact date unavailable.

## Symptoms

A reachable webhook fell short of proving the planned deletion flow.

## Environment

Historical CleanArr, CT 102 and Jellyfin.

## Initial hypothesis

HTTP success might coexist with an ignored event.

## Diagnostic commands

Historical commands unavailable. Authenticated webhook requests were exercised.

## Diagnostic output

HTTP 200 observed. Synthetic `CleanArr Webhook Test` was `ignored`.

## Root cause

Complete destructive workflow lacked proof. No specific deletion fault established.

## Failed attempts

The ignored synthetic event did not exercise end-to-end destruction.

## Actual fix

The operator dropped the experiment.

## Verification

Retired under current policy. Physical cleanup unverified.

## Lessons learned

Validate payload, event state and action outcome independently.

## Related components

[Technical record](../../07-history/cleanarr-experiment.md)

## Related ADRs

[Related decision](../../06-architecture-decisions/ADR-017-abandon-cleanarr.md)

## Evidence sources

E1/E3 in the [source register](../../00-overview/evidence.md). [Incident register](../incident-register.md).
