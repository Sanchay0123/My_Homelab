# Hardlinks and completed imports

Hardlinks give one inode multiple directory entries. A downloader can keep seeding from its original path while Jellyfin sees the same bytes in the movie library. A symlink references a pathname that can disappear or be inaccessible from another container. A copy has a separate inode and uses additional space.

Hardlinks require a common filesystem with link support. Separate mounts can reject link creation even when they refer to the same underlying device. Confirm topology in the importing process's namespace and check permissions, ownership and protected-hardlink policy. Applications may fall back to copying or report import errors depending on configuration.

E1/E2 report matching inode numbers and link count 2 for the download and movie-library copies of Project X (2012), approximately 1.39 GB. That observation applies to the inspected pair. Exact stat output and device number are unavailable.

Read-only on the importer or a host that sees both entries. Supply complete paths.

```bash
stat -c 'Device: %d | Inode: %i | Links: %h | Size: %s | %n' -- "$DOWNLOAD_FILE" "$LIBRARY_FILE"
```

See [storage boundaries](storage.md) and [historical verification](../08-troubleshooting/incidents/INC-007-hardlink-verification.md).

## Read the two directory entries

```mermaid
flowchart LR
  D[Download directory entry] --> I[One inode on the bulk filesystem]
  L[Library directory entry] --> I
  I --> B[One set of file data blocks]
```

For an illustrative result, suppose both lines from the stat command report device 42, inode 1201 and link count 2. The two names refer to the same file. Removing one name leaves the other usable. Editing the contents through either name changes the bytes visible through both. This explains how seeding and library playback can use different names without doubling storage, and why a second hardlink offers no protection from disk failure.

Equal sizes alone tell you little. Different devices with the same inode number can identify different files. Compare both fields in one namespace before interpreting the result. The numbers here are illustrative. The recorded movie observation is described above.
