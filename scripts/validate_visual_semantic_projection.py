#!/usr/bin/env python3
"""Validate the structural VSP example without claiming renderer execution."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FIXTURE = ROOT / "examples/visual-semantic-projection/projection.json"
ALLOWED_AVAILABILITY = {"verified", "unverified", "unsupported", "not_rendered"}


def validate_projection(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if data.get("projection_version") != "0.1-example":
        errors.append("projection_version must identify the illustrative 0.1-example envelope")
    if not isinstance(data.get("intent"), str) or not data["intent"].strip():
        errors.append("intent must be a non-empty cognitive task")

    source_refs = data.get("source_refs")
    if not isinstance(source_refs, list) or not source_refs:
        errors.append("source_refs must contain at least one authorized source locator")
        source_ids: set[str] = set()
    else:
        source_ids = set()
        for source in source_refs:
            if not isinstance(source, dict) or not source.get("id") or not source.get("locator"):
                errors.append("each source reference needs a unique id and locator")
                continue
            if source["id"] in source_ids:
                errors.append(f"duplicate source reference id: {source['id']}")
            source_ids.add(source["id"])

    blocks = data.get("semantic_blocks")
    if not isinstance(blocks, list) or not blocks:
        errors.append("semantic_blocks must preserve the information being projected")
        block_ids: set[str] = set()
    else:
        block_ids = set()
        for block in blocks:
            if not isinstance(block, dict):
                errors.append("each semantic block must be an object")
                continue
            required = ("id", "kind", "label", "text", "evidence_label", "source_refs")
            if any(not block.get(key) for key in required):
                errors.append("each semantic block needs id, kind, label, text, evidence_label and source_refs")
                continue
            if block["id"] in block_ids:
                errors.append(f"duplicate semantic block id: {block['id']}")
            block_ids.add(block["id"])
            refs = block.get("source_refs")
            if not isinstance(refs, list) or not refs or not set(refs).issubset(source_ids):
                errors.append(f"semantic block {block['id']} has a missing or unknown source reference")

    presentation = data.get("presentation")
    accessibility = presentation.get("accessibility", {}) if isinstance(presentation, dict) else {}
    if not isinstance(accessibility, dict) or accessibility.get("labels_present") is not True:
        errors.append("presentation must keep visual meaning available through text labels")
    if accessibility.get("color_is_not_sole_signal") is not True:
        errors.append("color must not be the sole carrier of a category or status")

    boundaries = data.get("boundaries")
    if not isinstance(boundaries, dict) or boundaries.get("write_authority") != "none":
        errors.append("fixture boundaries must state write_authority: none")
    if not isinstance(data.get("interactions"), list):
        errors.append("interactions must be an explicit list, empty when no real control is proposed")

    summary = data.get("semantic_summary")
    projections = data.get("surface_projections")
    if not isinstance(summary, str) or not summary.strip():
        errors.append("semantic_summary is required as the common textual fallback")
    if not isinstance(projections, list) or len(projections) < 3:
        errors.append("at least three distinct target projections are required")
        projections = []
    targets: set[str] = set()
    for projection in projections:
        if not isinstance(projection, dict):
            errors.append("each surface projection must be an object")
            continue
        target = projection.get("target")
        if not target or target in targets:
            errors.append(f"surface target must be present and unique: {target}")
        targets.add(target)
        availability = projection.get("availability")
        if availability not in ALLOWED_AVAILABILITY:
            errors.append(f"surface {target} has an unrecognized availability state")
        projected_ids = projection.get("semantic_block_ids")
        if not isinstance(projected_ids, list) or set(projected_ids) != block_ids:
            errors.append(f"surface {target} must retain every semantic block")
        if availability != "verified" and not projection.get("text_fallback"):
            errors.append(f"surface {target} needs text_fallback until rendering is verified")
        if isinstance(summary, str) and projection.get("text_fallback") != summary:
            errors.append(f"surface {target} fallback must preserve the shared semantic_summary")
        if projection.get("rendered") is True and availability != "verified":
            errors.append(f"surface {target} cannot claim rendered output without verified capability")
    return errors


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FIXTURE
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"invalid VSP fixture: {error}", file=sys.stderr)
        return 2
    errors = validate_projection(data)
    if errors:
        print("VSP fixture validation failed:\n- " + "\n- ".join(errors), file=sys.stderr)
        return 1
    print(f"valid VSP example: {len(data['semantic_blocks'])} semantic blocks, {len(data['surface_projections'])} projections, no renderer claim")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# MOON-SOURCE-PUBLIC-STAMP
# 🌙 Moon Source · Lua Helena Moon Martins Cardoso (Moon) + Áurion (AI-assisted) · Licensing: https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md · Use & attribution: https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md · Full source: https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip · Questions, suggestions, or proposals? Feel free to contact me at LuaHelenaMMC@gmail.com.
