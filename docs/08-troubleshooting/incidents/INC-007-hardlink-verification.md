# INC-007 — Movie import inode verification

## Status

Resolved

## Affected components

Radarr and media storage

## Date or approximate period

Historical development. Exact date unavailable.

## Symptoms

The operator investigated whether import created a second copy.

## Environment

Radarr and media storage.

## Initial hypothesis

Two entries might share an inode.

## Diagnostic commands

Use `stat -c '%d %i %h %s %n'` on the complete download and library paths.

## Diagnostic output

Project X (2012) had matching inode, link count 2 and size about 1.39 GB.

## Root cause

The inspected pair was a hardlink per the reported inspection.

## Failed attempts

No failed attempt recorded.

## Actual fix

Verified the import. No config change documented.

## Verification

The observation applies to one pair.

## Lessons learned

Check both device and inode for each layout under test.

## Related components

[Technical record](../../09-storage/hardlinks.md)

## Related ADRs

[Related decision](../../06-architecture-decisions/ADR-014-hardlink-based-importing.md)

## Evidence sources

E1/E2 in the [source register](../../00-overview/evidence.md). [Incident register](../incident-register.md).
