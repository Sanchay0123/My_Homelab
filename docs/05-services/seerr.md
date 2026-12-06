# Seerr

Seerr on CT 102 accepts movie and TV requests on the public route protected by Authentik. It dispatches movies to Radarr and series to Sonarr, and tracks downloads and availability. E1/E2 report that selecting the API-visible roots `/data/movies` and `/data/tv` corrected request submission. Select the roots returned by the corresponding automation backend. Check its queue independently when requests enqueue successfully but progress is stale.

Read [root-folder mismatch](../08-troubleshooting/incidents/INC-003-root-folders.md) and [queue warning](../08-troubleshooting/incidents/INC-004-radarr-queue.md).

See [workflows](workflows.md), [service inventory](../14-reference/services.md) and [runbooks](../13-runbooks/README.md).
