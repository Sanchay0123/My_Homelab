# Security and public repository policy

Public application routes are limited to Jellyfin and Authentik-protected Seerr under the stated policy. Proxmox administration and its monitoring dashboard stay on private access paths. Use the GitHub private vulnerability reporting feature if enabled or notify the operator privately. Keep credentials and live exports out of public issues.

Before committing, review staged files, history and examples. Use placeholders for public DNS names and management addresses. Protect credential files, private keys, databases and configuration backups with restricted access and encryption as appropriate. [Threat model](docs/12-security/threat-model.md) and [contribution guide](CONTRIBUTING.md).
