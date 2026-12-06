# Troubleshoot movie imports

Run on CT 102. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
docker inspect --format '{{json .Mounts}}' "$RADARR_CONTAINER"
docker logs --tail=100 "$RADARR_CONTAINER"
```

Set RADARR_CONTAINER to the observed name. Check the private queue and import history for the relevant job. Resolve its client path inside the container and verify destination permissions and filesystem. Confirm library visibility afterward.

[Technical context](../05-services/radarr.md) · [Runbooks](README.md).
