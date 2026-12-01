#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Offline structural checks for the synthetic federated-agentic method.

This validates local public fixtures and manifest pointers. It does not fetch
peers, authenticate roles, authorize actions, create triggers, or prove execution.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTIC = ROOT / "agentic"
CONTRACT = "agentic-governance/1"
AOP_DIGEST = "34c991a338b444ee2df3eae98dff41c41a135dbc744d8f5c5ef0aaf656b00c61"
MESSAGE_TYPES = {
    "mission_packet", "resource_request", "grant_reference",
    "execution_receipt", "configuration_receipt", "decision_notice",
}
BASE_REQUIRED = {"schema", "message_type", "message_id", "correlation_id", "sender", "receiver", "status"}
TYPE_REQUIRED = {
    "mission_packet": {"mandate_ref", "source_ref", "source_revision", "checkpoint_ref", "issued_at", "expires_at", "trigger_binding", "payload_ref", "privacy_class"},
    "resource_request": {"mandate_ref", "resource_ref", "issued_at", "expires_at"},
    "grant_reference": {"resource_ref", "issued_at", "expires_at"},
    "execution_receipt": {"mandate_ref", "checkpoint_ref", "issued_at", "evidence_class"},
    "configuration_receipt": {"mandate_ref", "issued_at", "evidence_class"},
    "decision_notice": {"mandate_ref", "issued_at"},
}
REGISTRY_REQUIRED = {
    "schema", "agent_id", "mandate_ref", "owner_ref", "jurisdiction_ref", "method_version",
    "host", "capability_observations", "source_manifest_ref", "workspace_ref", "channels",
    "configuration_mirror_ref", "routine_state", "work_status", "dependencies",
    "trigger_binding", "checkpoint_ref", "authority_refs", "last_readback", "policy_ref",
}


def read_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path.relative_to(ROOT)}: invalid JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(ROOT)}: top-level value must be an object")
    return value


def validate_envelope(message: dict) -> list[str]:
    errors = []
    missing = BASE_REQUIRED - message.keys()
    if missing:
        errors.append("missing envelope fields: " + ", ".join(sorted(missing)))
        return errors
    if message["schema"] != CONTRACT:
        errors.append("unsupported contract")
    kind = message["message_type"]
    if kind not in MESSAGE_TYPES:
        errors.append("unsupported message_type")
        return errors
    missing = TYPE_REQUIRED[kind] - message.keys()
    if missing:
        errors.append(f"{kind} missing fields: " + ", ".join(sorted(missing)))
    for key in ("message_id", "correlation_id", "sender", "receiver", "status"):
        if not isinstance(message.get(key), str) or not message[key].strip():
            errors.append(f"{key} must be a non-empty string")
    if message.get("trigger_binding") not in (None, "manual", "authorized_existing_trigger", "unavailable"):
        errors.append("invalid trigger_binding")
    if kind == "resource_request" and message.get("status") not in ("PROPOSED", "HOLD", "BLOCKED"):
        errors.append("resource_request cannot claim grant status")
    return errors


def validate_registry(record: dict) -> list[str]:
    errors = []
    missing = REGISTRY_REQUIRED - record.keys()
    if missing:
        errors.append("registry missing fields: " + ", ".join(sorted(missing)))
        return errors
    if record["schema"] != CONTRACT:
        errors.append("registry contract mismatch")
    if record["routine_state"] not in ("active", "paused", "decommissioned"):
        errors.append("invalid routine_state")
    if record["work_status"] not in ("idle", "ready", "running", "returned", "blocked", "unknown"):
        errors.append("invalid work_status")
    if record["trigger_binding"] not in ("manual", "authorized_existing_trigger", "unavailable"):
        errors.append("invalid registry trigger_binding")
    if not isinstance(record["capability_observations"], list):
        errors.append("capability_observations must be a list")
    if not isinstance(record["authority_refs"], list) or not isinstance(record["dependencies"], list):
        errors.append("authority_refs and dependencies must be lists")
    channels = record["channels"]
    if not isinstance(channels, dict) or not {"reserved_inbox_ref", "outbound_ref"}.issubset(channels):
        errors.append("channels require reserved_inbox_ref and outbound_ref")
    return errors


def validate_messages(messages: list[dict]) -> list[str]:
    errors = []
    seen = set()
    for message in messages:
        errors.extend(validate_envelope(message))
        message_id = message.get("message_id")
        if message_id in seen:
            errors.append("duplicate message_id in fixture")
        seen.add(message_id)
    return errors


def validate_local() -> list[str]:
    errors = []
    try:
        manifest = read_json(AGENTIC / "federation.json")
        envelope_schema = read_json(AGENTIC / "contracts" / "mission-envelope.schema.json")
        registry_schema = read_json(AGENTIC / "contracts" / "agent-registry.schema.json")
        registry = read_json(AGENTIC / "examples" / "federation" / "synthetic-registry.json")
        packets = read_json(AGENTIC / "examples" / "federation" / "synthetic-packets.json")
        returned = read_json(AGENTIC / "examples" / "federation" / "synthetic-return.json")
    except ValueError as exc:
        return [str(exc)]
    if manifest.get("schema_version") != "1.0.0" or manifest.get("project_id") != "federated-agentic-governance":
        errors.append("wrong manifest schema or project_id")
    if manifest.get("organ_id") != "moon-source.agentic-continuity" or manifest.get("contract_versions") != [CONTRACT]:
        errors.append("wrong organ_id or contract version")
    if (manifest.get("entrypoint") != "agentic/README.md"
            or manifest.get("canonical_source") != "https://github.com/luahelenammc/Moon-Source/blob/main/docs/AGENTIC_CONTINUITY.md"
            or manifest.get("canonical_source_path") != "docs/AGENTIC_CONTINUITY.md"):

        errors.append("wrong entrypoint")
    if manifest.get("compatibility_status") not in ("PARTIAL", "CONFIRMED", "BLOCKED"):
        errors.append("compatibility status must be explicit")
    exports = {item.get("id"): item for item in manifest.get("exports", [])}
    for ident, path in (
        ("mission-envelope", AGENTIC / "contracts" / "mission-envelope.schema.json"),
        ("agent-registry", AGENTIC / "contracts" / "agent-registry.schema.json"),
    ):
        record = exports.get(ident, {})
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if record.get("path") != path.relative_to(ROOT).as_posix() or record.get("sha256") != digest:
            errors.append(f"{ident} export path/digest mismatch")
    imports = manifest.get("imports", [])
    econ = imports[0] if imports else {}
    if (econ.get("organ_id") != "aop.agentic-orchestration"
            or econ.get("repo") != "luahelenammc/Adaptive-Orchestration-Protocol"
            or econ.get("schema_path") != "agentic/contracts/resource-grant.schema.json"
            or econ.get("version") != "1.0.0"
            or econ.get("sha256") != AOP_DIGEST
            or econ.get("authority") != "read_only_reference"):
        errors.append("AOP economic import reference mismatch")
    if manifest.get("compatibility_status") == "PARTIAL" and "not yet read back" not in manifest.get("compatibility_reason", ""):
        errors.append("PARTIAL status needs a concrete unverified-peer reason")
    if envelope_schema.get("title") != "Federated Agentic Governance mission envelope":
        errors.append("unexpected envelope schema")
    if registry_schema.get("title") != "Federated Agent Registry record":
        errors.append("unexpected registry schema")
    errors.extend(validate_registry(registry))
    messages = packets.get("messages", [])
    if not messages:
        errors.append("synthetic packet fixture is empty")
    errors.extend(validate_messages(messages))
    if messages and (messages[0].get("status") != "READY" or messages[0].get("trigger_binding") != "manual"):
        errors.append("fixture must show READY/manual without implying dispatch")
    if returned.get("acceptance") != "pending-originating-root-postflight":
        errors.append("synthetic receipt must remain unaccepted")
    errors.extend(validate_envelope(returned.get("message", {})))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="run offline structural checks")
    parser.parse_args()
    errors = validate_local()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("offline federation fixtures valid; peer compatibility remains staged")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# MOON-SOURCE-PUBLIC-STAMP
# 🌙 Moon Source · Lua Helena Moon Martins Cardoso (Moon) + Áurion (AI-assisted) · Licensing: https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md · Use & attribution: https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md · Full source: https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip · Questions, suggestions, or proposals? Feel free to contact me at LuaHelenaMMC@gmail.com.
