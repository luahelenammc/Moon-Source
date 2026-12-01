#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Regression checks for the provider-free federated continuity fixtures."""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_agentic_federation import (  # noqa: E402
    AGENTIC, read_json, validate_envelope, validate_local, validate_registry, validate_messages,
)


class FederationFixtureTests(unittest.TestCase):
    def test_public_fixtures_are_consistent(self):
        self.assertEqual(validate_local(), [])

    def test_ready_packet_requires_trigger_binding_and_source_scope(self):
        fixture = read_json(AGENTIC / "examples/federation/synthetic-packets.json")
        packet = copy.deepcopy(fixture["messages"][0])
        packet.pop("trigger_binding")
        self.assertTrue(any("trigger_binding" in error for error in validate_envelope(packet)))

    def test_resource_request_cannot_claim_grant(self):
        fixture = read_json(AGENTIC / "examples/federation/synthetic-packets.json")
        request = copy.deepcopy(fixture["messages"][1])
        request["status"] = "GRANTED"
        self.assertIn("resource_request cannot claim grant status", validate_envelope(request))

    def test_registry_keeps_lifecycle_and_work_status_separate(self):
        record = read_json(AGENTIC / "examples/federation/synthetic-registry.json")
        record["routine_state"] = "running"
        self.assertIn("invalid routine_state", validate_registry(record))
        record["routine_state"] = "paused"
        record["work_status"] = "paused"
        self.assertIn("invalid work_status", validate_registry(record))

    def test_replay_is_detected_without_repeating_a_side_effect(self):
        fixture = read_json(AGENTIC / "examples/federation/synthetic-packets.json")
        messages = copy.deepcopy(fixture["messages"])
        messages.append(copy.deepcopy(messages[0]))
        self.assertIn("duplicate message_id in fixture", validate_messages(messages))


if __name__ == "__main__":
    unittest.main()

# MOON-SOURCE-PUBLIC-STAMP
# 🌙 Moon Source · Lua Helena Moon Martins Cardoso (Moon) + Áurion (AI-assisted) · Licensing: https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md · Use & attribution: https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md · Full source: https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip · Questions, suggestions, or proposals? Feel free to contact me at LuaHelenaMMC@gmail.com.
