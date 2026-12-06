# ADR-005 — HTTP/2 tunnel transport

## Status and context

Current architecture. Date undocumented. The decision below remains the recorded policy.

## Problem, decision and reasons

Use --protocol http2 because QUIC failed on university Wi-Fi and HTTP/2 restored connectivity.

## Considered alternatives

QUIC was superseded.

## Consequences, trade-offs, security and operations

Preserve HTTP/2 through changes. Precise upstream filtering remains undocumented.

[Technical record](../04-remote-access/cloudflare.md) · [Evidence](../00-overview/evidence.md) · [ADR index](README.md)
