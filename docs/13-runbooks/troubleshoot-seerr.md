# Troubleshoot Seerr

Run on CT 102 and a fresh browser session. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
curl -i http://10.99.0.102:5055/
docker compose ps
```

Check Authentik denial and allowed access, then test backend connectivity and root selection separately. Compare queue telemetry against a known legitimate request. Check status progression and backend history.

[Technical context](../05-services/seerr.md) · [Runbooks](README.md).
