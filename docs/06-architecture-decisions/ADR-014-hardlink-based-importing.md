# ADR-014 — Hardlink-capable imports

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Keep completed downloads and library imports linkable where topology permits. One pair was verified.

## Considered alternatives

Copies and symlinks are technical alternatives. Historical evaluation undocumented.

## Consequences, trade-offs, security and operations

Files share bytes and a failure domain. Compare device and inode from the importer.

[Technical record](../09-storage/hardlinks.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
