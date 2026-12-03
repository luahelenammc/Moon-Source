<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Federated Agentic Governance

**Composition succession.** [Moon Agentic](https://github.com/luahelenammc/Moon-Agentic/blob/main/MOON_AGENTIC.md) owns current fleet composition when both origin manifests publish `moon-agentic-composition-succession/1`. Until both markers are observed, the previous governing method remains in force. After activation, these legacy paths are offline compatibility snapshots, not competing composition authority. Source retains individual continuity, envelope/registry semantics and source-owned receipts. See [compatibility receipt](https://github.com/luahelenammc/Moon-Agentic/blob/main/docs/COMPATIBILITY_RECEIPT.md).

**Shared project ID:** federated-agentic-governance · **Contract:** agentic-governance/1 · **Status:** published; observed release pair confirmed

Federated Agentic Governance is a bounded public method for coordinating recoverable work across agents and execution runtimes. It joins two independent organs: **AOP / Agentic Orchestration** owns routing and economic admission; **Moon Source / Agentic Continuity** owns mandate-preserving state, the transport envelope, registry metadata, and return circulation. Neither organ becomes the other's dependency or authority.

This is a documented protocol and reference architecture. It does not create an agent, hosted service, scheduler, connector, cross-repository write path, or durable transport. A message object does not create a trigger. An installed capability is not an authorization grant, and a registry observation is not an ACL.

## Start here

- [Federated Agentic Continuity 1.2](FEDERATED_AGENTIC_CONTINUITY.md) extends the existing [Agentic Continuity 1.1 contract](../docs/AGENTIC_CONTINUITY.md).
- [Communication and return bus](COMMUNICATION_AND_RETURN_BUS.md) defines packet, lifecycle, idempotency, and return boundaries.
- [Accountability and configuration rollout](ACCOUNTABILITY_AND_CONFIGURATION.md) defines aggregation, mirror, rollout, and rollback.
- [Federation bootstrap](FEDERATION_BOOTSTRAP.md) offers a small first-use route for an existing fleet.
- [Synthetic examples](examples/federation/README.md) and [transport schema](contracts/mission-envelope.schema.json) are provider-free.
- [Source registry](https://github.com/luahelenammc/Moon-Source/blob/main/registry/public-capabilities.json) remains the discovery authority for Moon Source capabilities.
- [AOP organ](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/tree/main/agentic) is the independent execution and economic authority.

## Responsibilities

| Moon Source · Agentic Continuity | AOP · Agentic Orchestration |
|---|---|
| Preserve mandate, jurisdiction, source/workspace separation, checkpoints, registry metadata, transport envelope, receipts, return bus, and mirror provenance. | Select route and executor, govern applicable resource admission, own resource-grant schema and rules, and reconcile economic ledger commitments. |
| Keep an agent's source of truth and authorized return destination visible. | Decide whether a resource grant is permissible under its own authority and current evidence. |
| Never mint economic grants or infer permission from a manifest. | Never overwrite source authority or convert a packet into permission. |

## Activation and fallback

Use Agentic Continuity when a continuing task needs recoverable state, recurring coverage, or accountable source/workspace return. Use the federated extension only when two or more authorized agentic organs genuinely need to coordinate. A one-off task, single agent, or standalone organ keeps its existing path without new required fields.

The public machine-readable [federation manifest](federation.json) describes this organ and its peer contract. The offline declaration remains PARTIAL (fail closed); the [published compatibility receipt](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/main/agentic/COMPATIBILITY_RECEIPT.md) records the confirmed release pair. This is a dated observation, not a guarantee of current compatibility. Until a pinned peer release and digest are read back, work can continue in standalone mode while a dependent federation step reports PEER_UNAVAILABLE or CONTRACT_INCOMPATIBLE. Offline checks never download or execute peer code.

- [Validation matrix](VALIDATION_MATRIX.md) records the bounded local checks and untested host-dependent cases.

## What counts as evidence

A valid JSON object proves only structural conformity. READY is not dispatch; ACK is not completion; RETURNED is not acceptance; a configuration receipt is not proof of effectiveness. The originating Control Root independently reads the result, reconciles the source revision, accepts or rejects the delta, and closes the mission. Missing reports remain missing or stale, never NO_DELTA by silence.

The federation uses the existing [Cross-Source Mirror Sync Protocol](../docs/CROSS_SOURCE_MIRROR_PROTOCOL.md), not a second mirror doctrine. Links and manifests enable discovery; they do not provide authorization, automatic synchronization, or a live runtime.

## Optional deliberation and collective continuity

When PRISMA deliberation proposes investigation or action, retain its receipt as candidate evidence at the governing workspace, with an opaque reference, round/work correlation, source revision, decision status and unresolved claims. Do not duplicate private corpus in a receipt or extend the sovereign envelope or registry schema. The domain or authorized human owns the decision; the originating root separately resolves mandate, scope, authorization, acceptance and permitted source references. Only then use the existing mission envelope and an observed authorized transport.

Moon Agentic may compose actual contextual teams; AOP selects the real execution topology, resource admission and convergence. A simulated role does not fill a required real execution slot. Preserve the last accepted checkpoint, idempotency, supersession, pause/retirement and independent readback. Return observed outcomes and remaining disagreement to the deliberative consumer only under existing authority. Reopen the affected claims rather than resetting accepted context. No delta, no eligible mission, blocked, missing evidence and unverified execution remain distinct.

Use the [PRISMA canonical method](https://github.com/luahelenammc/PRISMA/blob/main/PRISMA.md), [Moon Agentic canonical method](https://github.com/luahelenammc/Moon-Agentic/blob/main/MOON_AGENTIC.md) and [AOP core](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/main/ADAPTIVE_ORCHESTRATION_PROTOCOL.md). Optional bridge candidates are under review ([PRISMA #5](https://github.com/luahelenammc/PRISMA/pull/5), [Moon Agentic #1](https://github.com/luahelenammc/Moon-Agentic/pull/1), [AOP #12](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/pull/12)); verify accepted peer versions, contract and authority before dependent use. A missing/incompatible peer holds only that dependency. Existing public compatibility packages remain pinned snapshots until accepted upstream readback and a separate verified projection update. No changes to agentic-governance/1 or its sovereign schemas, no live transport and no deployment claim.

<!-- MOON-SOURCE-PUBLIC-STAMP -->

---

> 🌙 **Moon Source** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md) · [Use & attribution](https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md) · [Full source (.zip)](https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
