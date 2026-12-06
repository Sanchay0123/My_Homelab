# My Homelab

A Proxmox VE 9 lab for learning virtualization, Linux networking and media automation on restrictive university Wi-Fi. A Ryzen 7 5700G with 16 GB DDR4 runs a gateway VM, a downloader VM and an LXC Docker host. A 512 GB NVMe serves system workloads and an older HDD was used for bulk media.

```mermaid
flowchart LR
  U[Remote user] --> C[Cloudflare edge]
  C --> F[VM 100 cloudflared over HTTP/2]
  F --> T[Traefik loopback listener]
  T --> J[CT 102 Jellyfin]
  T -->|Authentik policy| S[CT 102 Seerr]
  S --> A[Radarr and Sonarr]
  A --> Q[VM 101 qBittorrent]
  M[LAN operator] --> P[Proxmox host and local monitor]
```

Jellyfin remote playback, Seerr requests, Radarr movie automation, Sonarr end-to-end TV requests and host monitoring are operational per the operator. Seerr uses Authentik. Proxmox administration stays private. The private guest bridge uses host NAT for outbound traffic, while the gateway establishes the outbound tunnel for selected apps.

The engineering history includes replacing QUIC with HTTP/2, correcting API root folders and verifying one hardlinked import. Start with the [documentation index](docs/README.md), [service inventory](docs/14-reference/services.md), [incident register](docs/08-troubleshooting/incident-register.md), [security policy](SECURITY.md) or [roadmap](ROADMAP.md).

## Explore the design

| Start with a question | Follow the evidence |
|---|---|
| How does a remote viewer reach Jellyfin through university Wi-Fi? | [Follow a playback request](docs/04-remote-access/cloudflare.md), then compare it with [guest outbound NAT](docs/03-networking/network.md). |
| How can a TV request succeed while its progress display is stale? | [Trace the episode through four checkpoints](docs/05-services/workflows.md). |
| Does importing a download consume disk space twice? | [See how two filenames can share one inode](docs/09-storage/hardlinks.md). |
| Which interfaces should a remote user reach? | [Review the public routes and verify the management boundary](SECURITY.md). |
