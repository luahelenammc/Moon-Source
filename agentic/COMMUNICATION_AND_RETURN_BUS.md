<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Communication and Return Bus

**Legacy compatibility snapshot.** [Moon Agentic](https://github.com/luahelenammc/Moon-Agentic/blob/main/MOON_AGENTIC.md) owns current fleet composition when both origin manifests publish `moon-agentic-composition-succession/1`. Until both markers are observed, the previous governing method remains in force. After activation, these legacy paths are offline compatibility snapshots, not competing composition authority. Source retains individual continuity, envelope/registry semantics and source-owned receipts. See [compatibility receipt](https://github.com/luahelenammc/Moon-Agentic/blob/main/docs/COMPATIBILITY_RECEIPT.md). [Current composition surface](https://github.com/luahelenammc/Moon-Agentic/blob/main/docs/COMMUNICATION_AND_RETURN_BUS.md). The text below retains the prior offline reference and historical evidence.

**Envelope owner:** Moon Source · **Economic request/grant owner:** AOP · **Contract:** agentic-governance/1

## Packet lifecycle

A packet may use these optional states, which must remain distinct:

| State | Meaning |
|---|---|
| READY | Prepared for an authorized receiver; no dispatch occurred. |
| HOLD | Paused pending a named authority, capability, version, or source condition. |
| DISPATCHED | A transport action was observed; this alone is not receiver acknowledgement. |
| ACK | Receiver acknowledged receipt; no execution is implied. |
| RUNNING | The receiver reports active work; not independent evidence of completion. |
| RETURNED | A result/receipt is available for the originating root; acceptance is pending. |
| ACCEPTED / CLOSED | The originating Control Root has independently verified and accepted or closed the mission. |
| BLOCKED | A concrete dependency prevents the next authorized action. |
| CANCELLED | Cancellation was observed; do not infer physical stop unless the host confirms it. |
| EXPIRED | The time bound elapsed; in-flight obligations still need reconciliation. |

Assign an idempotent message_id and correlation_id. Replays of the same IDs do not repeat side effects. A material change gets a new ID and may reference the prior message in supersedes_message_id. Do not infer that a duplicate grant was consumed twice or that a duplicate receipt means a second run.

## Minimal exchange

1. The Source owner chooses an authorized mission and supplies the smallest required context references.
2. Source validates envelope version, receiver jurisdiction, source revision, expiry, privacy class and trigger binding. Structural validation is not authentication.
3. AOP may evaluate a resource request under its sovereign economic policy and, if authorized, issue a grant in its own ledger. Source stores only a reference/readback.
4. An authorized executor runs through an actually available trigger and returns evidence-linked status.
5. The originating Control Root pulls the result from the authorized workspace/channel, checks source and report revisions, verifies the disposition, and accepts, rejects, or holds it.
6. Any resource liability is reconciled by the AOP ledger owner against evidence. Source receipt does not discharge it.

No fan-out or polling is implied. Use a reserved receiver channel and a selective pull. An event trigger or schedule is a separate binding that must already exist and be authorized; READY is not a trigger.

## Failure and reroute

If connector A fails, the mission and checkpoint remain owned by their source. A route change to connector/runtime B requires observed capability and authorization, plus a new route/receipt reference; it does not transfer credentials or silently retry an external side effect. If access is denied, stop that route and preserve evidence. Use a legitimate alternative only when it is authorized.

Keep payloads at the minimum necessary. Use opaque source/workspace references in the bus, not copied restricted corpora. A schema-valid packet never grants permission or establishes a secure channel.

<!-- MOON-SOURCE-PUBLIC-STAMP -->

---

> 🌙 **Moon Source** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md) · [Use & attribution](https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md) · [Full source (.zip)](https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
