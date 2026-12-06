# qBittorrent

VM 101 runs the operational downloader. Radarr and Sonarr communicate with it to submit jobs and track completion. E1/E2 report downloader-side `/srv/downloads` and CT 102 access to download data. Storage transport, VM address, service packaging, UI port and client categories are undocumented. Check the exact path returned by the download client and verify read access from the importing container. Review [storage layers](../09-storage/storage.md).

See [workflows](workflows.md), [service inventory](../14-reference/services.md) and [runbooks](../13-runbooks/README.md).
