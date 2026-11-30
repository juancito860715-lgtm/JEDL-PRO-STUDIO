#!/usr/bin/env python3
"""Repository-local Skill preflight and CI evidence gate. Standard library only."""
from __future__ import annotations
import argparse, hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "skill-registry.json"
PREFLIGHT = ROOT / ".governance" / "preflight.json"
def load(path):
    return json.loads(path.read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def prepare(task_id: str, task: str):
    registry = load(REGISTRY)
    words = set(re.findall(r"[a-z0-9+#.-]+", task.lower()))
    scored = []
    for skill in registry.get("core_skills", []):
        domains = set(skill.get("domains", []))
        score = len(words & domains)
        scored.append((score, skill))
    selected = [s for score, s in sorted(scored, key=lambda x: x[0], reverse=True)[:6]]
    record = {
        "schema_version": "1.0.0", "task_id": task_id, "task": task,
        "status": "pending", "exception_reason": "",
        "intended_changes": [], "risk_level": "medium", "tests_required": [],
        "consulted_skills": [
            {"id": s["id"], "path": s["path"], "sha256": digest(ROOT / s["path"]),
             "applied_guidance": "", "applies_to": [], "evidence_summary": ""}
            for s in selected
        ]
    }
    PREFLIGHT.parent.mkdir(parents=True, exist_ok=True)
    PREFLIGHT.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print("Preflight draft created. Read each listed SKILL.md in full, then fill applied_guidance, applies_to, evidence_summary and set status=approved.")
    for s in selected: print(f"- {s['id']}: {s['path']}")
def validate():
    errors = []
    registry = load(REGISTRY)
    pre = load(PREFLIGHT)
    skills = pre.get("consulted_skills", [])
    bootstrap = pre.get("status") == "bootstrap-exception"
    if not bootstrap and pre.get("status") != "approved": errors.append("preflight status must be approved")
    if not bootstrap and len(skills) < registry.get("minimum_consulted_per_task", 3) and not pre.get("exception_reason"):
        errors.append("consult at least three Skills or document a justified exception")
    known = {s["id"]: s for s in registry.get("core_skills", [])}
    known.update({s["id"]: s for s in registry.get("imported_skills", [])})
    for item in skills:
        skill = known.get(item.get("id"))
        if not skill: errors.append(f"unregistered Skill: {item.get('id')}"); continue
        path = ROOT / skill["path"]
        if not path.is_file(): errors.append(f"missing Skill file: {skill['path']}"); continue
        if item.get("path") != skill["path"]: errors.append(f"path mismatch for {item.get('id')}")
        actual = digest(path)
        if item.get("sha256") != actual: errors.append(f"stale SHA-256 for {item.get('id')}")
        if not bootstrap and not item.get("applied_guidance"): errors.append(f"missing applied_guidance for {item.get('id')}")
        if not bootstrap and not item.get("applies_to"): errors.append(f"missing applies_to for {item.get('id')}")
        if not bootstrap and not item.get("evidence_summary"): errors.append(f"missing evidence_summary for {item.get('id')}")
    for skill in registry.get("core_skills", []):
        path = ROOT / skill["path"]
        if not path.is_file(): errors.append(f"registry points to missing core Skill: {skill['path']}")
    if errors:
        print("SKILL_GATE_FAIL")
        for error in errors: print(f"- {error}")
        return 1
    print(f"SKILL_GATE_OK task={pre.get('task_id')} consulted={len(skills)} bootstrap={bootstrap}")
    return 0
def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prepare"); p.add_argument("--task-id", required=True); p.add_argument("--task", required=True)
    sub.add_parser("validate")
    args = parser.parse_args()
    if args.command == "prepare": prepare(args.task_id, args.task); return 0
    return validate()
if __name__ == "__main__": sys.exit(main())
