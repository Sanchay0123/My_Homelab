# Proxmox host and guests

Proxmox VE 9 manages VM and LXC workloads on one host. The host supplies the private virtual bridge, forwarding and storage access. VMs have independent kernels. LXC guests share the Proxmox kernel. Docker runs within CT 102, so effective isolation depends on LXC privilege mode, nesting, mount grants and Docker privileges.

| Guest | OS or runtime | Allocation | Role |
|---|---|---|---|
| VM 100 | Debian 13 | 2 vCPU, 4 GB RAM, 40 GB NVMe | Cloudflared and Dockerized Traefik |
| VM 101 | OS undocumented | CPU, RAM and disk undocumented | qBittorrent and downloader-side storage |
| CT 102 | LXC with Docker 29.9.2 and Compose 5.6.1 reported | Limits undocumented | Media and streaming containers |

E1/E2 establish the baseline. Inspect the installed boot/storage layout, VM disk buses, CT nesting/UID mapping and resource settings before rebuilding. Avoid allocating all physical RAM to guests because the host and filesystem cache also need memory.

Read-only on the Proxmox host as root.

```bash
pveversion
qm list
pct list
qm config 100
qm config 101
pct config 102
pvesm status
```

See [addresses](../14-reference/addresses.md), [storage](../09-storage/storage.md) and [runbooks](../13-runbooks/README.md).
