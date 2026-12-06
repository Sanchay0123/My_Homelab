# Troubleshoot downloads and indexers

Run on VM 101 and CT 102. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
findmnt -T /srv/downloads
df -hT /srv/downloads
ss -ltn
```

Run the commands on VM 101. Check qBittorrent job status, category and completed path in its private UI. On CT 102 verify the importing container sees the matching file. In Prowlarr run application and indexer tests if configured. Verify a search reaches the expected Arr service independently of any download.

[Technical context](../05-services/qbittorrent.md) · [Runbooks](README.md).
