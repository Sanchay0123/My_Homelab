# Authentik and access policy

Seerr is protected by Authentik per E1/E2. Jellyfin uses its own sign-in for remote playback. Management surfaces retain private access. Authentik's deployment placement, outpost mode, exact middleware and user/group mappings remain undocumented. MFA and role-based access are goals pending evidence of enforcement.

If the deployment uses forward authentication, Traefik checks an authorization endpoint before forwarding a Seerr request and may pass approved identity headers. Validate using a fresh browser session. Confirm unauthenticated access reaches the intended sign-in, a permitted user reaches Seerr, and an unpermitted user is denied. Check both the public route and whether an alternate published port bypasses the intended policy.

See [Seerr](../05-services/seerr.md), [authentication diagram](../../diagrams/README.md) and [threat model](../12-security/threat-model.md).
