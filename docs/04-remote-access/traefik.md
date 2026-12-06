# Traefik routing

Traefik v3.6 runs in Docker on VM 100. E1/E2 report a host-side `127.0.0.1:80` listener and external Docker network `homelab-proxy`. The configuration directory is `/opt/homelab/traefik/`, with `traefik.yml` and `dynamic/`.

Static configuration defines entry points and providers. Dynamic routers match hostnames and attach services and middleware. A service specifies the HTTP upstream. A middleware can perform policy checks before proxying. The loopback listener is reachable by the local connector. The Docker network covers local container connectivity, while Traefik uses ordinary IP routing to reach CT 102 on `10.99.0.102:8096` for Jellyfin and `10.99.0.102:5055` for Seerr.

Check direct upstream reachability before debugging hostname matching. Then send a request with the configured Host header to the loopback entry point. Inspect the route definition if the response indicates a default router or a gateway error. The container publish directive, provider settings and active middleware chain require the deployed files.

See [sanitized examples](../../examples/README.md), [ports](../14-reference/ports.md) and [Authentik](authentik.md).
