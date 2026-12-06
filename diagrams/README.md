# Architecture diagrams

Dotted edges mark incomplete integration or mount evidence. The management test diagram records a superseded experiment. See the [inventory](../docs/14-reference/services.md) and [index](../docs/README.md).

## Physical topology

[Mermaid source](physical-topology.mmd)

```mermaid
flowchart LR
  P[Proxmox host] --> N[512 GB NVMe]
  P --> B[Older 1 TB bulk HDD]
  P --> W[wlp3s0 Wi-Fi station]
  W --> U[University access point]
```

## Network topology

[Mermaid source](network-topology.mmd)

```mermaid
flowchart LR
  G[VM 100] --> B[vmbr1 private bridge]
  D[VM 101] --> B
  M[CT 102] --> B
  B --> R[Proxmox gateway 10.99.0.1]
  R --> N[IPv4 forwarding and masquerade]
  N --> W[wlp3s0]
```

## Remote access flow

[Mermaid source](remote-access-flow.mmd)

```mermaid
flowchart LR
  U[Remote client] --> D[Public DNS and Cloudflare edge]
  F[VM 100 cloudflared] -->|Outbound HTTP/2 connector| D
  D -->|Requests over connector| F
  F --> T[Traefik 127.0.0.1:80]
  T --> J[CT 102 Jellyfin 8096]
  T --> S[CT 102 Seerr 5055]
```

## Virtualization layout

[Mermaid source](virtualization-layout.mmd)

```mermaid
flowchart LR
  P[Proxmox VE 9] --> G[VM 100 Debian 13 gateway]
  P --> D[VM 101 downloader]
  P --> M[CT 102 LXC Docker media host]
```

## Media architecture

[Mermaid source](media-architecture.mmd)

```mermaid
flowchart LR
  S[CT 102 Seerr] --> R[CT 102 Radarr]
  S --> T[CT 102 Sonarr]
  P[CT 102 Prowlarr] -.->|Sync details undocumented| R
  P -.-> T
  R --> Q[VM 101 qBittorrent]
  T --> Q
  R --> L[Movie library]
  T --> V[TV library]
  L --> J[CT 102 Jellyfin]
  V --> J
  M[Music library] -.-> N[Navidrome]
  I[Lidarr] -.-> M
```

## Movie request flow

[Mermaid source](movie-request-flow.mmd)

```mermaid
flowchart LR
  U[User] --> S[Seerr]
  S --> R[Radarr]
  R --> Q[qBittorrent]
  Q --> D[Download storage]
  D --> I[Radarr import]
  I --> L[Movie library]
  L --> J[Jellyfin]
```

## Tv request flow

[Mermaid source](tv-request-flow.mmd)

```mermaid
flowchart LR
  U[User] --> S[Seerr]
  S --> T[Sonarr]
  T --> Q[qBittorrent]
  Q --> D[Download storage]
  D --> I[Sonarr import]
  I --> L[TV library]
  L --> J[Jellyfin]
```

## Storage topology

[Mermaid source](storage-topology.mmd)

```mermaid
flowchart LR
  D["VM 101 /srv/downloads"] -.->|Transport undocumented| C["Media stack /data/downloads"]
  H["Host-side /srv/music/downloads"] -.->|Mount chain undocumented| C
  H2["CT 102 host-side /srv/music/movies"] --> R["Historical Radarr /movies bind"]
  C --> I[Importer]
  I --> M["Movie backend API root /data/movies"]
  I --> T["TV backend API root /data/tv"]
  L[Music library] -.-> U[Music mount details undocumented]
```

## Authentication flow

[Mermaid source](authentication-flow.mmd)

```mermaid
flowchart LR
  U[Remote user] --> T[Cloudflare and Traefik]
  T --> A[Authentik policy]
  A -->|Allowed| S[Seerr]
  T --> J[Jellyfin application login]
  L[Private operator] --> P[Private management]
```

## Monitoring architecture

[Mermaid source](monitoring-architecture.mmd)

```mermaid
flowchart LR
  L[LAN operator] --> A[Proxmox credentials]
  A --> M[Proxmox host ProxMenux Monitor 8008]
  M --> H[Node CPU RAM and storage]
  M --> G[VM and LXC information]
```

## Historical management test

[Mermaid source](historical-management-test.mmd)

```mermaid
flowchart LR
  U[Remote test user] --> C[Former Cloudflare hostname]
  C --> P[Temporary direct Proxmox origin 8006]
  P --> V[Origin TLS verification was disabled]
  V --> E[Experiment superseded by private access]
```

## Hardlinked import

[Mermaid source](hardlink-import.mmd) · [Inspection and interpretation](../docs/09-storage/hardlinks.md)

```mermaid
flowchart LR
  D[Download directory entry] --> I[One inode on the bulk filesystem]
  L[Library directory entry] --> I
  I --> B[One set of file data blocks]
```
