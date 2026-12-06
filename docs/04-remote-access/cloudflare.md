# Cloudflare Tunnel and cloudflared

The `homelab` connector runs persistently under systemd on VM 100. The reported token-file path is `/etc/cloudflared/token`. Protect it with filesystem permissions appropriate to the unit's account. Public DNS names route to Cloudflare, which dispatches the requests over the established outbound connector to the local Traefik listener. Public edge TLS and the origin transport are separate legs. The origin listener is reported as HTTP on loopback.

QUIC uses UDP. Connectivity failed on university Wi-Fi and `--protocol http2` restored operation over TCP. A specific upstream filter or packet-level cause was never established. Retain HTTP/2 and separate connector health from hostname and upstream health when diagnosing an outage.

The declared public routes are Jellyfin and Authentik-protected Seerr. Retrieve the configured tunnel routes privately before changing DNS or origins. E1/E2 document the policy and E3 provides historical context.

See [Traefik](traefik.md), [incident](../08-troubleshooting/incidents/INC-001-quic-connectivity.md) and [gateway runbooks](../13-runbooks/README.md).

## Follow a playback request

1. The remote viewer opens the playback hostname. DNS directs the client to Cloudflare. The viewer establishes an HTTPS connection to the edge.
2. Cloudflare delivers the request over a tunnel that cloudflared on VM 100 has already opened through the Wi-Fi uplink. HTTP/2 describes the connector transport. The browser can negotiate its own protocol with the edge.
3. Cloudflared passes the request to the gateway's loopback listener. Traefik matches the playback hostname and opens a connection over the private guest network to Jellyfin.
4. Jellyfin handles the viewer's login and playback request. The response returns through Traefik, the connector and the edge. The media stream traverses the gateway even though the media file lives on the storage side of the lab.

A healthy connector establishes that VM 100 can reach the edge. If the local proxy can reach Seerr but playback fails, check the Jellyfin hostname rule and upstream independently. If both apps work from the proxy but fail remotely, check the connector and public routes. [Gateway diagnostics](../13-runbooks/troubleshoot-traefik.md)
