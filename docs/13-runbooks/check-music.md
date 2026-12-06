# Verify the music services

Run on Media Docker host and private app interfaces. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
docker compose ls
docker compose ps
docker volume ls
```

Locate each deployment first. Verify Navidrome library visibility and a known track. Check Lidarr root paths and import history, then test the downloader integration only if configured. Record the service access policy and match the on-disk persistence sources to the actual mounts.

[Technical context](../05-services/music.md) · [Runbooks](README.md).
