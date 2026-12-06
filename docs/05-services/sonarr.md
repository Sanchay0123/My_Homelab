# Sonarr

Sonarr is implemented and operational on CT 102. TV requests complete end-to-end per the operator (E1/E2). Seerr submits the request with a backend root recorded as `/data/tv`. Sonarr tracks qBittorrent and imports completed episodes for Jellyfin. Deployment image, container name, config mount, client category, and Prowlarr sync settings require inspection. Use a known completed episode to check queue history, import and Jellyfin visibility.

See [workflows](workflows.md), [service inventory](../14-reference/services.md) and [runbooks](../13-runbooks/README.md).
