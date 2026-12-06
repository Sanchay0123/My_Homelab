# Sanitized configuration examples

These files are illustrative and contain no deployment exports. Apply through a private management session after reviewing the actual configuration, package flags and service names. Validate and retain a rollback copy before changing network or application settings.

| Example | Scope |
|---|---|
| [Private bridge](vmbr1.interfaces.example), [forwarding](forwarding.conf.example) and [NAT](guest-nat.nft.example) | Proxmox host examples. Merge with the existing firewall and host policy. A bridge or firewall reload can cut off management. Review through a local console. |
| [Cloudflared unit](cloudflared.service.example) | VM 100 template using an HTTP/2 token-file connector. Check the packaged binary and actual service account. Provision the token privately. |
| [Traefik Compose](traefik.compose.yml), [static](traefik.yml), [dynamic route](dynamic/jellyfin.yml) | VM 100 example of loopback binding and a Jellyfin route. Verify the external network exists. The Seerr route requires separately verified authentication configuration. |
| [Mount fragment](media-mounts.compose.yml) | Illustrates a proposed single tree for importer paths. Establish actual transport, permissions and filesystem first. |
| [Mount diagnostics](inspect-paths.sh) | Linux read-only helper. Run with `sh examples/inspect-paths.sh /absolute/path` in the namespace under investigation. |

Check [network architecture](../docs/03-networking/network.md), [Traefik](../docs/04-remote-access/traefik.md), [storage](../docs/09-storage/storage.md) and [runbooks](../docs/13-runbooks/README.md).
