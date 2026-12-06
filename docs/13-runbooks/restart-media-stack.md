# Inspect and restart media containers

Run on CT 102, verified Compose directory. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
docker compose ls
docker compose ps
docker compose config --services
docker volume ls
docker network ls
```

Determine the affected service before disruption. `docker compose logs --tail=100 SERVICE` is read-only. Check health and mounts with targeted inspect formats. After confirming library mounts, use `docker compose restart SERVICE` for a targeted restart. It interrupts that service and does not recreate containers to apply configuration changes. Verify playback or the relevant request path.

[Technical context](../02-proxmox/virtualization.md) · [Runbooks](README.md).
