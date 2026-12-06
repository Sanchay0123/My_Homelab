# Inspect storage and hardlinks

Run on Proxmox, VM 101 or the relevant CT namespace. These initial checks are read-only. Use the service account permissions or sudo where required. Inspect logs and configuration privately.

```bash
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
df -hT
df -i
findmnt -T "$CHECK_PATH"
stat -c '%d %i %h %s %n' -- "$DOWNLOAD_FILE" "$LIBRARY_FILE"
```

Set paths in the relevant namespace. Compare device and inode for the two entries in one view. As root on Proxmox use `smartctl -a "$DISK_DEVICE"` after identifying the actual disk. Check local health reports before starting migration work.

[Technical context](../09-storage/storage.md) · [Runbooks](README.md).
