<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Federated Agentic Continuity 1.2

**Legacy compatibility snapshot.** [Moon Agentic](https://github.com/luahelenammc/Moon-Agentic/blob/main/MOON_AGENTIC.md) owns current fleet composition when both origin manifests publish `moon-agentic-composition-succession/1`. Until both markers are observed, the previous governing method remains in force. After activation, these legacy paths are offline compatibility snapshots, not competing composition authority. Source retains individual continuity, envelope/registry semantics and source-owned receipts. See [compatibility receipt](https://github.com/luahelenammc/Moon-Agentic/blob/main/docs/COMPATIBILITY_RECEIPT.md). [Current composition surface](https://github.com/luahelenammc/Moon-Agentic/blob/main/docs/FEDERATED_CONTINUITY.md). The text below retains the prior offline reference and historical evidence.

**Canonical base:** [Agentic Continuity](../docs/AGENTIC_CONTINUITY.md) · **Shared contract:** agentic-governance/1 · **Status:** staged method and reference schemas

This is an additive fleet-level extension to Agentic Continuity 1.1. It preserves its mandate, live-source authority, bounded runs, DEFRAG, checkpoints, dual-surface mutation/readback, and optional human-facing decisions. It does not replace that contract, turn it into an AOP dependency, or introduce an autonomous runtime.

## 1. Registry and identity

Use a stable agent_id rather than a display name to prevent duplicate onboarding. A metadata-only record may point to the owner and jurisdiction, method version, host, observed capabilities, source manifest, separate operational workspace, reserved inbox/outbound channel, configuration mirror, routine state, work status, dependencies, trigger binding, checkpoint, authority references, last readback, and policy. See the [registry schema](contracts/agent-registry.schema.json) and [synthetic record](examples/federation/synthetic-registry.json).

Keep lifecycle state (active, paused, decommissioned) separate from work state. Record capability observations separately from permission. A namespace is not an access-control list. The index must not absorb thematic source content or restricted report bodies; it carries only enough metadata for an authorized Control Root to find and reconcile the proper workspace.

## 2. Routing, packet and resource boundary

A Source-owned [mission envelope](contracts/mission-envelope.schema.json) carries references rather than a corpus: mission/correlation IDs, sender/receiver roles, mandate, source revision, checkpoint, issue/expiry times, trigger binding, privacy class, optional resource reference, evidence class, and type-specific status. The envelope does not authenticate the sender.

A resource request is only a proposal. A grant reference points to the AOP-owned ledger and schema; Source has no grant writer. No message creates a trigger or widens authority. The actual transport must be manual or bound to an independently observed, already-authorized trigger. If no such transport is available, report it as unavailable and keep the packet in the existing authorized workspace.

## 3. Recoverable work and DEFRAG

For a real plural backlog, use stable work-unit keys, verified priority, and a persisted checkpoint. Preserve the cursor through interruption, rerouting, and rejected/blocked returns. A cursor advances only after a valid disposition and source/report readback. NO_SOURCE_DELTA does not erase an eligible backlog; no backlog means idle rather than manufactured demand.

When a capability change or runtime failure requires rerouting, preserve the governing source, mandate, provenance, authorship, and last verified checkpoint. The new executor must have observed capability and separate authorization. A failure in one connector does not prove another is blocked or grant permission to bypass its controls.

## 4. Trigger and fallback states

A trigger binding describes the mechanism observed for a run: manual, authorized_existing_trigger, or unavailable. A configuration file cannot create a timer, webhook, or bot event. Distinguish a scheduled task that reconstructs prior state from an imagined persistent agent identity; persistent work is verified through records, not presumed consciousness or continuous execution.

If the AOP peer is absent, stale, or contract-incompatible, the Source organ remains independently usable. Mark the federated dependency PEER_UNAVAILABLE or CONTRACT_INCOMPATIBLE; retain checkpoints, receipts, and pending packets, and block only the dependent step.

## 5. Receipt and acceptance

Return an idempotent receipt linked to the mission, source revision, checkpoint, and evidence class. Keep executor claim, provider readback, independent readback, and synthetic test evidence distinguishable. A receipt reports a state; it does not accept its own work. The originating Control Root performs postflight, compares actual source and workspace revisions, resolves the delta, and records acceptance or a precise blocker.

No silence means NO_DELTA. Missing, stale, or unverified reports have their own states and require a follow-up only when authorized and material. See [communication and return bus](COMMUNICATION_AND_RETURN_BUS.md).

<!-- MOON-SOURCE-PUBLIC-STAMP -->

---

> 🌙 **Moon Source** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md) · [Use & attribution](https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md) · [Full source (.zip)](https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
