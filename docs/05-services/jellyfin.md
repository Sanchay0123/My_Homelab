# Jellyfin

Jellyfin on CT 102 serves movies and TV through separate logical libraries. The gateway reaches port 8096. Public login and playback were successfully tested (E1/E2). Library scans index imported files. Seerr manages requests and availability, while Jellyfin handles playback. The exact library mount definitions, scan schedule, transcoding and current plugins require inspection. Compare direct upstream HTTP, public sign-in, and playback when isolating a fault.

See [workflows](workflows.md), [service inventory](../14-reference/services.md) and [runbooks](../13-runbooks/README.md).
