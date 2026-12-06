# Radarr

Radarr is operational on CT 102. It receives movie requests from Seerr, sends downloads to qBittorrent and imports completed files into the movie library. Historical mount inspection reported `/opt/media-stack/radarr` to `/config` and `/srv/music/movies` to `/movies`. The E1/E2 integration root `/data/movies` must be reconciled with the older mount observation using a live container and backend root list. The deployed version, exact client settings and import options are undocumented. See [path boundaries](../09-storage/storage.md).

See [workflows](workflows.md), [service inventory](../14-reference/services.md) and [runbooks](../13-runbooks/README.md).
