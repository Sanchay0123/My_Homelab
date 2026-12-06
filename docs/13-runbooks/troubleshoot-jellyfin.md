# Troubleshoot Jellyfin

Run on CT 102 and a remote client. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
curl -i http://10.99.0.102:8096/
docker compose ps
```

Check that libraries see the imported files, then test local login and remote playback. Compare client timestamps with app and proxy logs for WebSocket warnings. Verify playback of a known file after recovery.

[Technical context](../05-services/jellyfin.md) · [Runbooks](README.md).
