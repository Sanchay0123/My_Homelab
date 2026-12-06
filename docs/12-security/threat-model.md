# Threat model

| Threat | Current boundary or reported policy | Residual risk and verification |
|---|---|---|
| Public internet and reverse-proxy vulnerabilities | Selected routes terminate at Cloudflare and pass through the gateway | Patch components and review route and middleware changes. Public applications remain reachable. |
| Cloudflare account compromise | Tunnel and DNS are managed upstream | Enforce account MFA and least privilege. Review administrators, certificates and route changes. |
| Connector credential leak | Token lives in a protected path on VM 100 by design | Confirm effective permissions and rotate after exposure. Track where copies or backups exist. |
| Authentication bypass or weak passwords | Authentik protects Seerr, Jellyfin has application login | Test alternate paths and unauthorized users. Confirm strong credentials and SSO MFA coverage. |
| Proxmox exposure | Management and host monitor have private access policy | Verify old tunnel routes and DNS are removed. Confirm access from an unauthorized network fails. Monitor's reported HTTP path merits management-network protection. |
| Privileged Docker/LXC and kernel sharing | Media workloads grouped in CT 102 | Review UID mapping, Docker socket mounts, capabilities and nesting. Kernel and broad mounts can extend blast radius. |
| Guest compromise and lateral movement | Guest bridge private behind NAT | Verify east–west filtering and narrow service flows. An attacker on the bridge may reach other guests. |
| Storage compromise or loss | A system tier and a bulk tier | Limit mount write scope and test independent backup recovery. A hardlink shares the same bytes and disk failure domain. |
| University network control | Outbound connector uses HTTP/2 | Upstream filtering, Wi-Fi changes and network policy can disrupt access. Follow campus acceptable-use policy. |

The effective firewall rules, Authentik MFA settings and backup policy require evidence. See [network](../03-networking/network.md), [authentication](../04-remote-access/authentik.md) and [publication policy](../../SECURITY.md).
