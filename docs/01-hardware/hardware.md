# Hardware and storage health

The E1/E2 baseline lists a Gigabyte B550M DS3H AC R2, Ryzen 7 5700G and 16 GB DDR4. The 512 GB NVMe carries system storage and VM 100's disk. The 5700G offers CPU capacity for mixed guest workloads on one machine. Actual purchase rationale, DIMM layout, NVMe model and iGPU passthrough are undocumented.

An older 1 TB HDD carried bulk storage. Its reported high reallocated-sector raw value and roughly 13,535 power-on hours prompted concern. Reallocation indicates sectors were replaced with spares. The raw encoding is vendor dependent, while the trend and related pending/uncorrectable attributes help assess deterioration. The preferred expansion is 2 TB. Installation and migration are unverified. Keep critical configuration and databases on reliable storage and establish an independent backup.

See [storage](../09-storage/storage.md), [disk incident](../08-troubleshooting/incidents/INC-008-storage-reliability.md) and [maintenance](../11-maintenance/maintenance.md).
