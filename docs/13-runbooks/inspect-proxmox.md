# Inspect Proxmox and monitoring

Run on Proxmox host as root. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
qm status 100
qm status 101
pct status 102
pvesm status
ip -br address
bridge link
systemctl is-active proxmenux-monitor
systemctl is-enabled proxmenux-monitor
```

Check monitor status and recent journal events, then authenticate to its dashboard from the LAN and compare guest status. Record a post-reboot test at the next scheduled reboot. An enabled unit alone does not prove healthy startup.

[Technical context](../05-services/proxmenux-monitor.md) · [Runbooks](README.md).
