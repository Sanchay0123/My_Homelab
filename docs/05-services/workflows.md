# Movie and TV automation

Movie requests go from Seerr to [Radarr](radarr.md). TV requests go from Seerr to [Sonarr](sonarr.md). Each backend searches its configured sources and passes a selected release to [qBittorrent](qbittorrent.md) on VM 101. The completed job reports a downloader-side path. The importing backend must resolve that path in its filesystem namespace, read the file, and import it into its configured library. Jellyfin then discovers the library item through a scan. [Prowlarr](prowlarr.md) is the indexer management layer, with individual sync bindings undocumented.

Radarr and Sonarr are operational. The operator confirmed the whole TV request flow and one inspected movie import used a hardlink. Track request acceptance, client completion, import history and library visibility separately. Queue telemetry can fail independently of the request API.

See [Jellyfin](jellyfin.md), [Seerr](seerr.md), [storage](../09-storage/storage.md) and the [movie and TV diagrams](../../diagrams/README.md).
