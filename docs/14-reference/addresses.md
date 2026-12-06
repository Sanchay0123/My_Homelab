# Address inventory

| Surface | Address | Evidence and access |
|---|---|---|
| Proxmox management | `<PVE_MANAGEMENT_IP>` | Operator-supplied, private |
| Monitor | `<PVE_MONITOR_LAN_IP>` | Operator-supplied, LAN only. Relationship to management interface undocumented. |
| Wi-Fi uplink | `wlp3s0` | E1/E2. Dynamic versus static address undocumented. |
| Private subnet and bridge | `10.99.0.0/24` on `vmbr1` | E1/E2 |
| Guest gateway | `10.99.0.1` | E1/E2 |
| Gateway VM 100 | `10.99.0.10` | E1/E2 |
| Downloader VM 101 | Private address undocumented | E1/E2 |
| Media CT 102 | `10.99.0.102` | E1/E2 |
| Public DNS aliases | `watch.example.com`, `request.example.com` | Documentation placeholders for Jellyfin and Seerr |

See [network](../03-networking/network.md) and [ports](ports.md).
