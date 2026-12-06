# ProxMenux Monitor

Version 1.2.9 runs directly on the Proxmox host under `proxmenux-monitor.service`. E1/E2 describe the installer at `/root/proxmenux-install.sh`, artifact download, SHA256 verification, AppImage extraction and service startup. The dashboard displays node CPU, RAM, storage and VM/LXC information. It uses normal Proxmox credentials at `http://<PVE_MONITOR_LAN_IP>:8008`, on the LAN. Transport is reported as HTTP, so use a trusted management path. Monitor stays outside public ingress. Reboot persistence remains unverified. Inspect unit enablement and verify after the next scheduled reboot.

See [workflows](workflows.md), [service inventory](../14-reference/services.md) and [runbooks](../13-runbooks/README.md).
