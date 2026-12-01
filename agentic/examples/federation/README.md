<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Synthetic federation example

These files are deliberately fictional and provider-free. They contain no account identifiers, credentials, private source content, real message channels, or live resource grants.

- [Registry record](synthetic-registry.json) demonstrates metadata-only agent identity and separates lifecycle state from work status.
- [Packets](synthetic-packets.json) show a READY mission with a manual trigger plus a proposed resource request. READY does not dispatch; a request does not reserve capacity.
- [Return](synthetic-return.json) shows a synthetic receipt whose acceptance remains pending the originating Control Root's postflight.

The examples exercise format and boundary expectations only. They do not demonstrate an installed registry, a real connector, a scheduler, execution, durable storage, cross-repository transport, authorization enforcement, savings, or provider behavior.

Repository-only `_moon_source_public_stamp` metadata is not part of a transported envelope or registry instance; omit it when using a fixture as a wire record. Schema-level stamps are annotations, not instance fields.

<!-- MOON-SOURCE-PUBLIC-STAMP -->

---

> 🌙 **Moon Source** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md) · [Use & attribution](https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md) · [Full source (.zip)](https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
