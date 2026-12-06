# Evidence and verification

| ID | Source | Date | Use and confidence |
|---|---|---|---|
| E1 | Operator's supplied project brief | Undated | High for explicit operational and policy confirmations. Historical claims retain their original scope. |
| E2 | Local infrastructure inventory | Updated 7 December 2026 | Secondary summary. High where consistent with E1. Ambiguous paths and integrations require primary evidence. |
| E3 | Historical output excerpted in E1 | Dates unavailable | Direct evidence of individual log messages or observations as supplied, with surrounding context unavailable. |
| E4 | GitHub clone | Documentation setup | Empty remote at reconnaissance. No preceding history to audit through Git. |

Use current deployment definitions and authorized live observations first, then operator confirmations, historical outputs, conversations, older notes and technical inference. **CONFIRMED** identifies a configuration or outcome established by evidence. **HISTORICALLY CONFIRMED** identifies earlier evidence pending revalidation. **IMPLEMENTED** identifies configured components. **OPERATIONAL** identifies a working outcome. **PARTIALLY VERIFIED** identifies a workflow with incomplete test evidence. **PLANNED**, **EXPERIMENTAL**, **DEPRECATED** and **DROPPED** identify lifecycle states. **Undocumented** identifies a specific unknown.

The available workspace supplied the brief and inventory. Collect sanitized 100/101/102 guest declarations, host interfaces and firewall rules, resolved Compose service names and selected mounts, systemd unit flags, tunnel routes, SSO policy, and storage/export topology. Conversation exports and full terminal logs would establish dates, diagnostics and rejected attempts. Prioritize tunnel failures, queue tracking, WebSocket context, the disk SMART report and the historical webhook trial. Exact repository hostnames and management addresses use placeholders, while the isolated RFC 1918 guest segment is retained for operational clarity.

See the [current inventory](../14-reference/services.md) and [timeline](../07-history/homelab-timeline.md).
