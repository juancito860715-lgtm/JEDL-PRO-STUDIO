#!/usr/bin/env python3
"""Validate the human-authored AI model/provider review against the pending manifest.

This checks inventory consistency only; it does not certify model licenses or provider safety.
"""
from __future__ import annotations
import json, pathlib, sys

ROOT=pathlib.Path(__file__).resolve().parents[1]
MANIFEST=ROOT/"skills/pending-review/vendor-manifest.json"
REVIEW=ROOT/".governance/ai-model-provider-review.json"
OUT=ROOT/"artifacts/ai-model-provider-review.json"

def main() -> int:
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
    review=json.loads(REVIEW.read_text(encoding="utf-8"))
    manifest_ids={x.get("id") for x in manifest if x.get("id")}
    reviewed=review.get("skills",[])
    ids=[x.get("id") for x in reviewed]
    errors=[]
    if len(ids)!=len(set(ids)): errors.append("duplicate skill id in AI review")
    for sid in ids:
        if sid not in manifest_ids: errors.append(f"AI review references unknown manifest skill: {sid}")
    categories=review.get("recommended_admission",{})
    category_ids=[]
    for key in ("keep_as_reference","conditional_external_only","exclude_from_default_mobile_free_pipeline"):
        values=categories.get(key,[])
        category_ids.extend(values)
        for sid in values:
            if sid not in ids: errors.append(f"{key} references unreviewed skill: {sid}")
    if len(category_ids)!=len(set(category_ids)): errors.append("a Skill appears in more than one admission category")
    for x in reviewed:
        if x.get("decision") not in {
            "retain_as_reference_only","conditional_reference_only","retain_as_framework_reference",
            "conditional_external_cloud_reference","conditional_external_hosting","conditional_external_compute",
            "exclude_from_default_mobile_pipeline","conditional_internal_tool","reject_for_default_pipeline",
            "conditional_paid_provider","retain_as_cost_governance_reference_only",
            "retain_as_workflow_reference_only","retain_as_production_method_reference",
            "retain_as_governance_reference","conditional_external_research_tool",
            "retain_for_local_reference_analysis_pending_dependency_audit"
        }:
            errors.append(f"{x.get('id')}: invalid or missing decision")
    if review.get("scope",{}).get("reviewed_skills") != len(reviewed):
        errors.append("scope.reviewed_skills does not match the reviewed list")
    if review.get("recommended_admission",{}).get("never_auto_execute") is not True:
        errors.append("never_auto_execute must remain true")
    if errors:
        for e in errors: print("ERROR "+e)
        return 1
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(review,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"AI_PROVIDER_REVIEW_OK reviewed={len(reviewed)} keep_reference={len(categories['keep_as_reference'])} conditional_external={len(categories['conditional_external_only'])} excluded_default={len(categories['exclude_from_default_mobile_free_pipeline'])}")
    print("NO_AUTO_EXECUTION_OR_PROMOTION")
    return 0
if __name__=="__main__": sys.exit(main())
