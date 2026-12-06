# Security and public repository policy

Public application routes are limited to Jellyfin and Authentik-protected Seerr under the stated policy. Proxmox administration and its monitoring dashboard stay on private access paths. Use the GitHub private vulnerability reporting feature if enabled or notify the operator privately. Keep credentials and live exports out of public issues.

Before committing, review staged files, history and examples. Use placeholders for public DNS names and management addresses. Protect credential files, private keys, databases and configuration backups with restricted access and encryption as appropriate. [Threat model](docs/12-security/threat-model.md) and [contribution guide](CONTRIBUTING.md).

## Verify the public access policy

The table describes expected behavior and checks an operator can perform after a route or proxy change. The available evidence does not include a recent external audit.

| Surface | Private configuration review | Signed-out check from outside the LAN |
|---|---|---|
| Jellyfin | The playback hostname points through the tunnel to the Jellyfin router. | The intended login page is reachable. A protected library item requires authorization. |
| Seerr | The request hostname uses the Authentik policy. Review every router pointing to the Seerr upstream. | A fresh browser session encounters the expected sign-in before it can view private requests or submit one. |
| Proxmox and ProxMenux Monitor | Inspect tunnel hostname routes, wildcard rules and Traefik destinations for unintended management origins. Include the former test hostname. | The former hostname cannot reach the management login or dashboard. Cross-check the route configuration even if DNS lookup fails. |

If a management interface is reachable publicly, disable the unintended public route from a trusted management session, preserve relevant access logs privately, then repeat the external check. Record the date, expected result and observed result. Keep live hostnames, account details, cookies and raw screenshots out of public reports.
