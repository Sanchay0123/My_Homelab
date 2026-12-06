# Master service inventory

Statuses refer to operator-confirmed operation and documented deployment. The [evidence register](../00-overview/evidence.md) defines both.

| Service | Purpose | Location | Address | Port | Deployment | Configuration | Persistent storage | Dependencies | Authentication | Access | Status | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Proxmox VE | Virtualization | Host | Management placeholder | 8006 | Bare metal | Host config | 512 GB NVMe system disk | Hardware | Proxmox credentials | Private | IMPLEMENTED | E1/E2 |
| Cloudflare Tunnel | Public entry | Cloudflare and VM 100 | Public aliases | Undocumented | Managed service and systemd connector | Token file and dashboard settings | Token file | University uplink, Traefik | Connector token | Public edge | OPERATIONAL | E1/E2 |
| Traefik | Host routing | VM 100 | 127.0.0.1 | 80 | Docker | /opt/homelab/traefik/ | Reported config directory | Connector and CT 102 | Per route | Private listener | OPERATIONAL | E1/E2 |
| Authentik | Seerr access policy | Undocumented | Undocumented | Undocumented | Undocumented | Undocumented | Undocumented | Seerr access path | Authentik sign-in policy | Seerr boundary | IMPLEMENTED | E1/E2 |
| Jellyfin | Playback | CT 102 | 10.99.0.102 | 8096 | Docker | Undocumented | Library mounts undocumented | Movie and TV libraries | Jellyfin login | Public via gateway | OPERATIONAL | E1/E2 |
| Seerr | Requests | CT 102 | 10.99.0.102 | 5055 | Docker | Undocumented | Undocumented | Radarr and Sonarr | Authentik | Public via gateway | OPERATIONAL | E1/E2 |
| Radarr | Movie automation | CT 102 | Undocumented | Undocumented | Docker | /opt/media-stack/radarr | /config bind observed | Seerr, qBittorrent | Undocumented | Private | OPERATIONAL | E1/E2 |
| Sonarr | TV automation | CT 102 | Undocumented | Undocumented | Docker | Undocumented | Undocumented | Seerr, qBittorrent | Undocumented | Private | OPERATIONAL | E1/E2 |
| Prowlarr | Indexer management | CT 102 | Undocumented | Undocumented | Media stack | Undocumented | Undocumented | Arr integration details undocumented | Undocumented | Private policy | IMPLEMENTED | E1/E2 |
| qBittorrent | Downloads | VM 101 | Undocumented | Undocumented | VM service, packaging undocumented | Undocumented | /srv/downloads reported | Media import storage | Undocumented | Private management | OPERATIONAL | E1/E2 |
| Navidrome | Music playback | Media stack | Undocumented | Undocumented | Undocumented | Undocumented | Undocumented | Music library | Undocumented | Undocumented | IMPLEMENTED | E1/E2 |
| Lidarr | Music automation | Media stack | Undocumented | Undocumented | Undocumented | Undocumented | Undocumented | Music library | Undocumented | Private policy | IMPLEMENTED | E1/E2 |
| ProxMenux Monitor | Host monitoring | Proxmox host | Monitor LAN placeholder | 8008 | systemd | proxmenux-monitor.service | Undocumented | Proxmox host | Proxmox credentials | LAN only | OPERATIONAL | E1/E2 |

Sonarr is implemented and operational. TV requests complete end-to-end. Navidrome and Lidarr are deployed, with end-to-end music verification undocumented. Prowlarr's exact integrations remain undocumented.

See [ports](ports.md), [addresses](addresses.md) and the [documentation index](../README.md).
