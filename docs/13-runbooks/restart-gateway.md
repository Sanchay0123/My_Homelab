# Restart gateway services

Run on VM 100. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
sudo systemctl status cloudflared --no-pager
docker compose ls
```

Confirm VM 100 access and identify the actual Traefik project. Restart only the affected service during a maintenance window. `sudo systemctl restart cloudflared` interrupts active remote connections. For Traefik use `docker compose restart SERVICE` from the verified project directory. Confirm loopback HTTP, tunnel registration and both public app routes. Revert the specific configuration change if service health regresses.

[Technical context](../04-remote-access/cloudflare.md) · [Runbooks](README.md).
