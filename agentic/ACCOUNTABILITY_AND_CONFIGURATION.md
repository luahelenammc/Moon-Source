<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Accountability and Configuration Rollout

**Legacy compatibility snapshot.** [Moon Agentic](https://github.com/luahelenammc/Moon-Agentic/blob/main/MOON_AGENTIC.md) owns current fleet composition when both origin manifests publish `moon-agentic-composition-succession/1`. Until both markers are observed, the previous governing method remains in force. After activation, these legacy paths are offline compatibility snapshots, not competing composition authority. Source retains individual continuity, envelope/registry semantics and source-owned receipts. See [compatibility receipt](https://github.com/luahelenammc/Moon-Agentic/blob/main/docs/COMPATIBILITY_RECEIPT.md). [Current composition surface](https://github.com/luahelenammc/Moon-Agentic/blob/main/docs/ACCOUNTABILITY_AND_CONFIGURATION.md). The text below retains the prior offline reference and historical evidence.

## Accountability aggregator

An optional aggregator can summarize returns for an authorized owner. It is a reporting function, not a grant issuer, source of truth, or new work queue.

- Use an explicit recipient allowlist and minimum necessary metadata.
- Set a cutoff and idempotency key so repeat delivery does not duplicate a report.
- Link to source reports rather than copying restricted payloads into the aggregator.
- Show each agent as returned, missing, stale, blocked, paused, or unknown when observed.
- Distinguish no eligible work, no source delta, no report, and delivery failure.
- A missing report is not NO_DELTA; delivery is not acceptance.
- Keep the source workspace report, executor receipt, provider readback, and originating-root decision distinct.

No message or notification is sent by this reference method. Any actual delivery needs a real connector, recipient authority, and independent readback.

## Fleet configuration mirror and rollout

Reuse [Cross-Source Mirror Sync Protocol](../docs/CROSS_SOURCE_MIRROR_PROTOCOL.md) and the existing Agentic Continuity configuration-mirror contract. A mirror records observed configuration; it does not create hard enforcement.

For each agent, preserve its mandate, manual pause, limits, run window, recipient and unrelated settings. Apply only an authorized, minimal delta:

1. Record the verified baseline and the exact per-agent proposed diff.
2. Check applicable contract version, authority references, trigger binding and resource/grant reference at the next real authorized activation.
3. Roll out to an approved stage; never wake a paused routine to harvest capacity.
4. Read back each agent's resulting configuration and record an individual receipt.
5. Reconcile expected versus observed state; label incomplete rollout PARTIAL.
6. Roll back only the affected projection to its verified baseline when necessary, preserving unrelated concurrent changes.
7. Separate DESIGNED, DISPATCHED, PARTIAL, INSTALLED_VERIFIED, EFFECTIVENESS_UNVERIFIED, and EFFECTIVENESS_OBSERVED.

An installed configuration does not demonstrate longitudinal effectiveness, savings, or host-level enforcement. Do not claim a fleet-wide install from one agent's readback. Paused agents may carry passive inherited configuration for a future authorized run; they remain paused.

## Defragmented fleet backlog

Use stable task-unit identity and explicit priority/risk/deadline/impact, interruption reason, current route and checkpoint. Preserve the cursor until the originating root verifies a valid disposition. Do not use an iteration counter as a substitute for a stable cursor, and do not invent backlog to justify a scheduled run.

<!-- MOON-SOURCE-PUBLIC-STAMP -->

---

> 🌙 **Moon Source** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md) · [Use & attribution](https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md) · [Full source (.zip)](https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
