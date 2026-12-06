# Storage architecture and path boundaries

Hardware separates the 512 GB NVMe system tier from bulk media storage. VM 101 writes downloads. CT 102 provides access to download and library trees for media containers. The physical device, export mechanism and Proxmox-to-LXC mount chain require direct inspection. A remote path mapping can translate a downloader-reported path into the importer's visible path. It supplies no file transport by itself.

| Namespace | Path | What the evidence establishes |
|---|---|---|
| Downloader VM 101 | `/srv/downloads` | Downloader-side storage. Per-category subdirectories undocumented. |
| CT 102 Docker-host view in mount inspection | `/srv/music/movies` | Source of observed Radarr movie bind |
| Host-side view, exact mount layer undocumented | `/srv/music/downloads` | Reported download path |
| CT 102 Docker-host view in mount inspection | `/opt/media-stack/radarr` | Source of observed Radarr settings bind |
| Radarr container in historical inspection | `/movies`, `/config` | Observed bind destinations |
| Media stack internal paths | `/data/downloads` | Reported media-side download path, per-container mount undocumented |
| Automation backend roots selected via Seerr | `/data/movies`, `/data/tv` | Reported API integration values after the fix |
| Music deployment | Undocumented | Verify native library roots, named volumes and bind paths |

Run `findmnt -T` in each relevant Linux namespace and inspect Docker mounts with `docker inspect --format '{{json .Mounts}}' NAME`. Match the Proxmox host mount to the LXC declaration, then to the Docker bind and application root. Inspect `docker volume ls` for named persistence. Avoid assuming that matching directory names establish a common filesystem. An observed `/movies` bind and later `/data/movies` API value may represent different evidence periods or mounts.

See [hardlinks](hardlinks.md), [virtualization](../02-proxmox/virtualization.md) and [storage runbook](../13-runbooks/inspect-storage.md).
