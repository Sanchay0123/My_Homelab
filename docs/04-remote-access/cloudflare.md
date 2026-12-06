# Cloudflare Tunnel and cloudflared

The `homelab` connector runs persistently under systemd on VM 100. The reported token-file path is `/etc/cloudflared/token`. Protect it with filesystem permissions appropriate to the unit's account. Public DNS names route to Cloudflare, which dispatches the requests over the established outbound connector to the local Traefik listener. Public edge TLS and the origin transport are separate legs. The origin listener is reported as HTTP on loopback.

QUIC uses UDP. Connectivity failed on university Wi-Fi and `--protocol http2` restored operation over TCP. A specific upstream filter or packet-level cause was never established. Retain HTTP/2 and separate connector health from hostname and upstream health when diagnosing an outage.

The declared public routes are Jellyfin and Authentik-protected Seerr. Retrieve the configured tunnel routes privately before changing DNS or origins. E1/E2 document the policy and E3 provides historical context.

See [Traefik](traefik.md), [incident](../08-troubleshooting/incidents/INC-001-quic-connectivity.md) and [gateway runbooks](../13-runbooks/README.md).
