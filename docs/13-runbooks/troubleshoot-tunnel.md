# Troubleshoot tunnel connectivity

Run on VM 100. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
systemctl is-active cloudflared
sudo journalctl -u cloudflared --since '20 minutes ago' --no-pager
ss -ltn
getent ahosts cloudflare.com
```

Review logs privately. Verify HTTP/2 in the unit or connector settings without printing credential values. When the connector is healthy, compare the public DNS record, tunnel hostname and configured loopback origin. Test the edge URL from outside the LAN using the real hostname.

[Technical context](../04-remote-access/cloudflare.md) · [Runbooks](README.md).
