# Movie and TV automation

Movie requests go from Seerr to [Radarr](radarr.md). TV requests go from Seerr to [Sonarr](sonarr.md). Each backend searches its configured sources and passes a selected release to [qBittorrent](qbittorrent.md) on VM 101. The completed job reports a downloader-side path. The importing backend must resolve that path in its filesystem namespace, read the file, and import it into its configured library. Jellyfin then discovers the library item through a scan. [Prowlarr](prowlarr.md) is the indexer management layer, with individual sync bindings undocumented.

Radarr and Sonarr are operational. The operator confirmed the whole TV request flow and one inspected movie import used a hardlink. Track request acceptance, client completion, import history and library visibility separately. Queue telemetry can fail independently of the request API.

See [Jellyfin](jellyfin.md), [Seerr](seerr.md), [storage](../09-storage/storage.md) and the [movie and TV diagrams](../../diagrams/README.md).

## Trace one requested episode

Use a known completed TV request. Compare the series, season and episode across these views. Each view answers a different operational question.

| Checkpoint | Evidence to look for | If progress stops here |
|---|---|---|
| Seerr to Sonarr | The requested series and episode appear in Sonarr with the intended root. | Check request approval and the root advertised by Sonarr. The root must make sense inside Sonarr. |
| Sonarr to qBittorrent | Sonarr history records a grab and the corresponding job appears on VM 101. | Inspect search results first, then the configured download client and category. |
| Completion to import | qBittorrent reports completion and Sonarr history records an episode import. | Inspect the completed path and its readability inside Sonarr, then check destination permissions and free space. |
| Import to playback | Jellyfin's TV library lists the episode and can play it. | Compare the imported file with Jellyfin's library mount, scan state and read permissions. |

Seerr's progress display polls downstream state. A stale display can coexist with a successful import. The [historical queue warning](../08-troubleshooting/incidents/INC-004-radarr-queue.md) concerned Radarr and has no verified queue-specific fix.
