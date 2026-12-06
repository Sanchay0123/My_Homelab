# Maintenance, backup and recovery

For planned updates, capture current guest and app versions, mount state and a known healthy playback/request baseline. Confirm independent access to host administration. Update one layer at a time and validate dependent workflows before continuing. Pause when storage, networking or authentication fails. Recover using the prior reviewed configuration or a separately verified backup.

Backup and restore implementation remains undocumented. The proposed scope includes Proxmox guest definitions and network/firewall settings, gateway routes and service definitions, app databases and persistent volumes, and bulk media according to recovery needs. Capture application-consistent state using supported exports or quiescing. Encrypt copies containing credentials and restrict access. Store at least one recoverable copy outside the host failure domain.

Exercise restore on an isolated target. Restore mount and network dependencies before starting applications. Avoid connecting a staging gateway to production with live credentials. Check the application configuration, indexes and library visibility, then verify an authorized request and playback. Record recovery time and data-loss window. For HDD replacement, identify source and target by stable IDs, verify backups, migrate with services quiesced as needed, compare representative files and relink tests, then document the new mount topology.

[Runbooks](../13-runbooks/README.md) · [Hardware](../01-hardware/hardware.md) · [Roadmap](../../ROADMAP.md).
