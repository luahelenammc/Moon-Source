#!/usr/bin/env python3
"""Regression tests for the structural Visual Semantic Projection example."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from validate_visual_semantic_projection import DEFAULT_FIXTURE, validate_projection


class VisualSemanticProjectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.fixture = json.loads(DEFAULT_FIXTURE.read_text(encoding="utf-8"))

    def test_three_source_linked_projections_are_valid(self) -> None:
        self.assertEqual(validate_projection(self.fixture), [])

    def test_unverified_or_unsupported_surface_requires_fallback(self) -> None:
        candidate = json.loads(json.dumps(self.fixture))
        candidate["surface_projections"][0]["availability"] = "unsupported"
        candidate["surface_projections"][0].pop("text_fallback")
        self.assertTrue(any("needs text_fallback" in error for error in validate_projection(candidate)))

    def test_unknown_source_reference_is_rejected(self) -> None:
        candidate = json.loads(json.dumps(self.fixture))
        candidate["semantic_blocks"][0]["source_refs"] = ["not-in-the-source-list"]
        self.assertTrue(any("unknown source reference" in error for error in validate_projection(candidate)))

    def test_every_projection_keeps_all_semantic_blocks(self) -> None:
        candidate = json.loads(json.dumps(self.fixture))
        candidate["surface_projections"][1]["semantic_block_ids"].pop()
        self.assertTrue(any("must retain every semantic block" in error for error in validate_projection(candidate)))

    def test_unverified_renderer_cannot_claim_a_render(self) -> None:
        candidate = json.loads(json.dumps(self.fixture))
        candidate["surface_projections"][0]["rendered"] = True
        self.assertTrue(any("cannot claim rendered output" in error for error in validate_projection(candidate)))


if __name__ == "__main__":
    unittest.main()

# MOON-SOURCE-PUBLIC-STAMP
# 🌙 Moon Source · Lua Helena Moon Martins Cardoso (Moon) + Áurion (AI-assisted) · Licensing: https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md · Use & attribution: https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md · Full source: https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip · Questions, suggestions, or proposals? Feel free to contact me at LuaHelenaMMC@gmail.com.
