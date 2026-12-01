#!/usr/bin/env python3
"""Validate the JEDL AI capability catalog without installing or executing models."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "docs" / "ai-capability-catalog.json"

def fail(message: str) -> None:
    raise SystemExit(f"AI_CATALOG_INVALID: {message}")

def main() -> None:
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    if data.get("schema_version") != "1.0.0":
        fail("unsupported schema_version")
    if data.get("reviewed_on") != "2026-11-30":
        fail("review date must be updated deliberately")
    policy = data.get("policy", {})
    for key in ("no_paid_calls_without_explicit_approval", "no_uploads_of_reference_media_without_explicit_approval", "no_auto_install_or_auto_execute"):
        if policy.get(key) is not True:
            fail(f"mandatory safety policy is not true: {key}")
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        fail("entries must be a non-empty list")
    ids = [item.get("id") for item in entries]
    if any(not isinstance(value, str) or not value.strip() for value in ids):
        fail("every entry needs a non-empty id")
    if len(ids) != len(set(ids)):
        fail("duplicate entry id")
    allowed_execution = {"local_offline", "local_with_optional_cloud", "hosted_free_quota", "hosted_paid", "framework_only"}
    for item in entries:
        for field in ("kind", "capability", "model_family", "weight_status", "execution", "hardware_tier", "cost_class", "license_review", "production_role", "caveats", "sources"):
            if field not in item:
                fail(f"{item['id']} missing {field}")
        if not item["execution"] or not set(item["execution"]).issubset(allowed_execution):
            fail(f"{item['id']} has invalid execution class")
        if not item["sources"] or any(not source.startswith("https://") for source in item["sources"]):
            fail(f"{item['id']} must have HTTPS source references")
        if item.get("hosted_dependency") is True and "local_offline" in item["execution"]:
            fail(f"{item['id']} cannot claim hosted dependency and pure local_offline without an explicit mixed mode")
    approval = data.get("commercial_provider_policy", {})
    if approval.get("default") != "disabled":
        fail("commercial providers must remain disabled by default")
    required = {"provider", "exact_model_or_endpoint", "operation", "input_media_and_data_classes", "region_and_retention_review", "maximum_cost_or_credit_limit", "approval_timestamp"}
    if set(approval.get("required_approval_fields", [])) != required:
        fail("commercial approval fields do not match required governance contract")
    agents = data.get("agent_architecture", {})
    if not agents.get("roles") or not agents.get("safeguards"):
        fail("agent architecture needs roles and safeguards")
    print(f"AI_CAPABILITY_CATALOG_OK entries={len(entries)} unique_ids={len(set(ids))} paid_default=disabled auto_execute=false")

if __name__ == "__main__":
    main()
