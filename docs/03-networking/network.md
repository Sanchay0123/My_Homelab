# University Wi-Fi and private guest networking

E1/E2 describe an uplink on `wlp3s0` and a bridge `vmbr1` at `10.99.0.1/24`. Guests use that address as their next hop. The bridge switches Ethernet frames within the private guest segment. The host routes traffic off-subnet and masquerades eligible guest traffic on the Wi-Fi interface. Return traffic follows connection tracking. Same-subnet guest traffic can stay on the bridge, so NAT provides no east–west segmentation.

Ordinary Wi-Fi client mode generally cannot transparently bridge multiple guest MAC addresses unless the AP and station support compatible four-address operation. The university controls the uplink and router policy. Private addressing and NAT keep guest addressing independent of that network. An outbound tunnel handles selected inbound application traffic without public router rules.

Read-only on Proxmox. Inspect the ruleset privately and redact its contents before sharing.

```bash
ip -br address
ip route
bridge link
sysctl net.ipv4.ip_forward
sudo nft list ruleset
```

Check guest next hop, then external IP reachability and finally DNS resolution. Use `getent ahosts example.com` on the affected guest to test its resolver. The DHCP/static configuration, resolvers and effective host/guest firewall policies remain undocumented. Restrict management access separately and authorize only required inter-guest service flows.

See [addresses](../14-reference/addresses.md), [remote access](../04-remote-access/cloudflare.md) and [threat model](../12-security/threat-model.md).
