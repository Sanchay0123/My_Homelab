# CleanArr experiment

**DROPPED.** The trial explored coordinating removal of app records, torrents and source files through Jellyfin webhook events. Historical runtime on CT 102 used `/opt/cleanarr`, container `deploy-cleanarr-1`, port 8089, volume `cleanarr-config:/config` and database `/config/cleanarr.db`. It ran with `DRY_RUN=true`.

The liveness endpoint was `/health/live` and the webhook endpoint `/webhook/jellyfin`. Jellyfin Webhook 22.0.0.0 was observed, with configuration at `/config/plugins/configurations/Jellyfin.Plugin.Webhook.xml`. Authenticated test requests returned HTTP 200. The synthetic event `CleanArr Webhook Test` was marked `ignored`. The trial explored Radarr and Seerr deletion, torrent cleanup, scope validation and verification of source-file deletion. The complete destructive flow remained unproven. Physical cleanup of residual containers, volumes, files and webhooks is unverified.

[Incident](../08-troubleshooting/incidents/INC-006-webhook-experiment.md) · [Retirement ADR](../06-architecture-decisions/ADR-017-abandon-cleanarr.md).
