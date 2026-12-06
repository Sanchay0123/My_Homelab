# INC-008 — Older 1 TB HDD reliability concern

## Status

Open

## Affected components

Bulk storage

## Date or approximate period

Historical development. Exact date unavailable.

## Symptoms

High reported reallocated-sector raw value raised concern.

## Environment

Bulk storage.

## Initial hypothesis

Possible media degradation. Vendor encoding and trend matter.

## Diagnostic commands

Read SMART with `smartctl -a` after identifying the physical device.

## Diagnostic output

High raw reallocation value and approximately 13,535 power-on hours reported.

## Root cause

Exact disk condition and progression remain undocumented.

## Failed attempts

No additional diagnostics supplied.

## Actual fix

Prefer 2 TB expansion and protect critical state.

## Verification

Replacement installation and migration remain unverified.

## Lessons learned

Record dated SMART trends and back up critical state.

## Related components

[Technical record](../../01-hardware/hardware.md)

## Related ADRs

[Related decision](../../06-architecture-decisions/ADR-013-storage-separation.md)

## Evidence sources

E1/E2 in the [source register](../../00-overview/evidence.md). [Incident register](../incident-register.md).
