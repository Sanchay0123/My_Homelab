# Troubleshoot Traefik

Run on VM 100. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
curl -sS -o /dev/null -w '%{http_code}\n' http://10.99.0.102:8096/
curl -sS -o /dev/null -w '%{http_code}\n' http://10.99.0.102:5055/
curl -i -H "Host: $JELLYFIN_HOST" http://127.0.0.1/
docker network inspect homelab-proxy
```

Set JELLYFIN_HOST to the deployed hostname. A connection failure to either CT endpoint points toward guest reachability or publishing. A default 404 at loopback suggests router mismatch. A gateway error after router selection calls for upstream and proxy logs. Verify Seerr policy separately.

[Technical context](../04-remote-access/traefik.md) · [Runbooks](README.md).
