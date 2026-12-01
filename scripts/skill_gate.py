#!/usr/bin/env python3
"""Repository-local Skill preflight and CI evidence gate. Standard library only."""
from __future__ import annotations
import argparse, hashlib, json, os, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "skill-registry.json"
PREFLIGHT = ROOT / ".governance" / "preflight.json"
def load(path):
    return json.loads(path.read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def prepare(task_id: str, task: str, output_path: str | None = None):
    registry = load(REGISTRY)
    words = set(re.findall(r"[a-z0-9+#.-]+", task.lower()))
    scored = []
    for skill in registry.get("core_skills", []):
        score = len(words & set(skill.get("domains", [])))
        scored.append((score, skill))
    selected = [s for score, s in sorted(scored, key=lambda x: x[0], reverse=True)[:6]]
    record = {
        "schema_version":"1.0.0","task_id":task_id,"task":task,"status":"pending",
        "exception_reason":"","intended_changes":[],"risk_level":"medium","tests_required":[],
        "consulted_skills":[{"id":s["id"],"path":s["path"],"sha256":digest(ROOT/s["path"]),
          "applied_guidance":"","applies_to":[],"evidence_summary":""} for s in selected]
    }
    destination = pathlib.Path(output_path) if output_path else PREFLIGHT
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print("Preflight draft created. Read every listed Skill in full, then record real evidence and set status=approved.")
    for s in selected: print(f"- {s['id']}: {s['path']}")
def validate(preflight_path: str | None = None):
    errors=[]
    registry=load(REGISTRY); pre=load(pathlib.Path(preflight_path) if preflight_path else PREFLIGHT); skills=pre.get("consulted_skills",[])
    bootstrap=pre.get("status")=="bootstrap-exception"
    if bootstrap and os.environ.get("GITHUB_HEAD_REF")!="governance/bootstrap-clean-slate":
        errors.append("bootstrap exception is restricted to governance/bootstrap-clean-slate PR")
    if not bootstrap and pre.get("status")!="approved": errors.append("preflight status must be approved")
    if not bootstrap and len(skills)<registry.get("minimum_consulted_per_task",3) and not pre.get("exception_reason"):
        errors.append("consult at least three Skills or document a justified exception")
    known={s["id"]:s for s in registry.get("core_skills",[])}
    known.update({s["id"]:s for s in registry.get("imported_skills",[])})
    for item in skills:
        skill=known.get(item.get("id"))
        if not skill: errors.append(f"unregistered Skill: {item.get('id')}"); continue
        path=ROOT/skill["path"]
        if not path.is_file(): errors.append(f"missing Skill file: {skill['path']}"); continue
        if item.get("path")!=skill["path"]: errors.append(f"path mismatch for {item.get('id')}")
        actual_hash=digest(path)
        if item.get("sha256")!=actual_hash: errors.append(f"stale SHA-256 for {item.get('id')}: expected={item.get('sha256')} actual={actual_hash}")
        if not bootstrap:
            for field in ("applied_guidance","evidence_summary"):
                if not item.get(field): errors.append(f"missing {field} for {item.get('id')}")
            if not item.get("applies_to"): errors.append(f"missing applies_to for {item.get('id')}")
    for skill in registry.get("core_skills",[]):
        if not (ROOT/skill["path"]).is_file(): errors.append(f"registry points to missing core Skill: {skill['path']}")
    if errors:
        print("SKILL_GATE_FAIL")
        for e in errors: print(f"- {e}")
        return 1
    print(f"SKILL_GATE_OK task={pre.get('task_id')} consulted={len(skills)} bootstrap={bootstrap}")
    return 0
def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="command",required=True)
    q=sub.add_parser("prepare"); q.add_argument("--task-id",required=True); q.add_argument("--task",required=True); q.add_argument("--output")
    v=sub.add_parser("validate"); v.add_argument("--preflight")
    a=p.parse_args()
    if a.command=="prepare": prepare(a.task_id,a.task,a.output); return 0
    return validate(a.preflight)
if __name__=="__main__": sys.exit(main())
