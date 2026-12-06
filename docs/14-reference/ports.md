# Verified and reported ports

| Port | Environment | Classification | Evidence |
|---|---|---|---|
| 80 | VM 100 loopback | Traefik origin listener. Exact Docker publish directive undocumented. | E1/E2 |
| 8096 | CT 102 | Jellyfin upstream used by gateway. Container-side port mapping undocumented. | E1/E2 |
| 5055 | CT 102 | Seerr upstream used by gateway. Container-side port mapping undocumented. | E1/E2 |
| 8006 | Proxmox management | Private management endpoint. Earlier tunnel experiment is superseded. | E1 |
| 8008 | Proxmox monitor LAN endpoint | Host listener | E1/E2 |

The public hostname mapping is in [addresses](addresses.md). Default application ports are omitted where deployment evidence is missing. See the [source register](../00-overview/evidence.md).
