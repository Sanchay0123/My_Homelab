# ADR-011 — Dedicated downloader VM

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Run qBittorrent in VM 101. Separate lifecycle and kernel isolation are architectural benefits.

## Considered alternatives

Other placements undocumented.

## Consequences, trade-offs, security and operations

Cross-guest API and storage dependencies. Scope client access and verify importer paths.

[Technical record](../05-services/qbittorrent.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
