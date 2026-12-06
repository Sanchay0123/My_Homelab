# Hardlinks and completed imports

Hardlinks give one inode multiple directory entries. A downloader can keep seeding from its original path while Jellyfin sees the same bytes in the movie library. A symlink references a pathname that can disappear or be inaccessible from another container. A copy has a separate inode and uses additional space.

Hardlinks require a common filesystem with link support. Separate mounts can reject link creation even when they refer to the same underlying device. Confirm topology in the importing process's namespace and check permissions, ownership and protected-hardlink policy. Applications may fall back to copying or report import errors depending on configuration.

E1/E2 report matching inode numbers and link count 2 for the download and movie-library copies of Project X (2012), approximately 1.39 GB. That observation applies to the inspected pair. Exact stat output and device number are unavailable.

Read-only on the importer or a host that sees both entries. Supply complete paths.

```bash
stat -c 'Device: %d | Inode: %i | Links: %h | Size: %s | %n' -- "$DOWNLOAD_FILE" "$LIBRARY_FILE"
```

See [storage boundaries](storage.md) and [historical verification](../08-troubleshooting/incidents/INC-007-hardlink-verification.md).
