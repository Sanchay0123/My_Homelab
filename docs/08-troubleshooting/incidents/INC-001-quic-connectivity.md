# INC-001 — Tunnel connectivity over QUIC

## Status

Resolved

## Affected components

VM 100 and university Wi-Fi

## Date or approximate period

Historical development. Exact date unavailable.

## Symptoms

The tunnel had connectivity problems with QUIC.

## Environment

VM 100 and university Wi-Fi.

## Initial hypothesis

Possible UDP filtering. Exact network behavior is undocumented.

## Diagnostic commands

On VM 100 use `journalctl -u cloudflared -n 100 --no-pager` privately.

## Diagnostic output

Original error text unavailable.

## Root cause

QUIC failed on this uplink. Its precise failure mechanism remains open.

## Failed attempts

QUIC configuration failed.

## Actual fix

Set `--protocol http2`.

## Verification

HTTP/2 restored operation per the operator.

## Lessons learned

Separate connector transport from origin and router health.

## Related components

[Technical record](../../04-remote-access/cloudflare.md)

## Related ADRs

[Related decision](../../06-architecture-decisions/ADR-005-http2-for-cloudflare-tunnel.md)

## Evidence sources

E1/E2 in the [source register](../../00-overview/evidence.md). [Incident register](../incident-register.md).
