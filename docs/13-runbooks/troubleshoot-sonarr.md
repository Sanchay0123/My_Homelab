# Troubleshoot TV imports

Run on CT 102. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
docker inspect --format '{{json .Mounts}}' "$SONARR_CONTAINER"
docker logs --tail=100 "$SONARR_CONTAINER"
```

Set SONARR_CONTAINER to the observed name. Compare Seerr integration root with the Sonarr root list. Follow one episode from request to client job to library import and Jellyfin. Look for path, permission and episode-matching errors.

[Technical context](../05-services/sonarr.md) · [Runbooks](README.md).
