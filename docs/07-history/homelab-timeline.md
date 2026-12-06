# Homelab development timeline

The phases follow infrastructure dependencies and known before/after relationships. Exact milestone dates and ordering across independent tracks are undocumented.

1. Proxmox VE 9 was established on the 5700G host. SMART concerns on bulk storage prompted a 2 TB replacement or expansion preference.
2. Wi-Fi constraints led to a guest bridge with NAT. VM 100 took the gateway role. Tailscale and router forwarding were rejected.
3. Early tunnel work included direct Proxmox access, later superseded by private administration. QUIC connectivity trouble led to HTTP/2. Traefik routed selected apps and Authentik protected Seerr.
4. VM 101 supplied downloads for CT 102. Seerr root selections were corrected. Movie and TV automation became operational. An observed movie import demonstrated hardlinking.
5. Music apps were deployed, a webhook cleanup experiment was dropped, and ProxMenux Monitor was installed on the host. The ordering of those tracks is undocumented.
6. The local inventory updated 7 December 2026 records operational media, monitoring and remaining verification.

[Incidents](../08-troubleshooting/incident-register.md) · [Evidence](../00-overview/evidence.md) · [Diagrams](../../diagrams/README.md).
