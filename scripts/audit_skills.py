#!/usr/bin/env python3
"""Read-only triage of vendored Skills. Never imports or executes third-party content."""
from __future__ import annotations
import argparse, collections, hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "skills/pending-review/vendor-manifest.json"
OUT = ROOT / "artifacts/skill-audit-report.json"

DOMAINS = {
 "story_direction": r"\b(story|screenplay|script|narrative|storyboard|pre.?visual|creative direction|shot list|film pre.?prod)\b",
 "reference_analysis": r"\b(reverse.?engineer.*video|video analysis|shot detection|scene detection|transcript|ocr|contact sheet|camera motion|reference video)\b",
 "cinematography_editing": r"\b(cinematograph|camera|shotcraft|editing|editorial|cutting|pacing|transition|edl|b.?roll)\b",
 "image_design": r"\b(image|illustration|visual design|graphic design|art direction|image generation|image editing|texture|concept art)\b",
 "video_generation": r"\b(video generation|text.to.video|image.to.video|video.to.video|generative video|avatar video)\b",
 "two_d_motion": r"\b(2d|motion graphics|kinetic typography|manim|motion canvas|remotion|gsap|diagram animation|sprite)\b",
 "three_d_animation": r"\b(three.?js|threejs|webgl|webgpu|blender|unreal|unity|godot|3d|rigging|skinning|retarget|animation|motion capture|mocap|mediapipe)\b",
 "vfx_compositing": r"\b(vfx|composit|rotoscop|keying|tracking|particles|color grading|nuke|fusion)\b",
 "audio_voice": r"\b(audio|music|sound|voice|speech|tts|asr|foley|sfx|mixing|mastering|lipsync|lip.sync)\b",
 "subtitles_localization": r"\b(subtitle|caption|transcri|localization|translation|accessibility)\b",
 "render_delivery_qa": r"\b(render|encode|ffmpeg|codec|export|delivery|quality assurance|video qa|release qa|validation|playback)\b",
 "production_pipeline": r"\b(asset management|continuity|provenance|production pipeline|workflow|dailies|versioning|media rights)\b",
 "software_pipeline": r"\b(python|typescript|javascript|json|schema|testing|debugging|code review|api|architecture|pipeline|security)\b",
 "ml_model_ops": r"\b(machine learning|model training|dataset|hugging face|lora|diffusion|gpu|inference|sagemaker)\b",
}
PATTERNS = {
 "shell_or_process_execution": r"\b(subprocess|os\.system|Popen|shell\s*=\s*True|bash\s+-c|sh\s+-c|powershell|exec\s*\(|eval\s*\()",
 "privileged_or_destructive_command": r"\b(sudo|rm\s+-rf|mkfs|dd\s+if=|chmod\s+777|chown\s+-R)\b",
 "network_access": r"\b(curl|wget|requests\.|urllib|fetch\s*\(|axios)",
 "credential_handling": r"\b(os\.environ|getenv|API[_ -]?KEY|ACCESS[_ -]?TOKEN|PASSWORD|SECRET|PRIVATE[_ -]?KEY|credentials?)\b",
 "dependency_installation": r"\b(pip\s+install|npm\s+install|pnpm\s+add|yarn\s+add|apt(-get)?\s+install|brew\s+install|uv\s+add|docker\s+run)\b",
}
SPDX = ("MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause","ISC","MPL-2.0","GPL-2.0","GPL-3.0","LGPL-2.1","LGPL-3.0","AGPL-3.0","Unlicense","CC0-1.0")

def sha(data: bytes) -> str: return hashlib.sha256(data).hexdigest()
def safe_file(rel: str) -> pathlib.Path:
    p = pathlib.PurePosixPath(rel)
    if p.is_absolute() or ".." in p.parts: raise ValueError("unsafe path")
    return ROOT.joinpath(*p.parts)
def read_text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
def license_ids(text: str) -> list[str]:
    found=[]
    for name in SPDX:
        if re.search(r"(?<![A-Za-z0-9.-])"+re.escape(name)+r"(?![A-Za-z0-9.-])", text):
            found.append(name)
    return found
def classify(entry: dict, content: str) -> list[str]:
    hay=(entry.get("source_path","")+" "+entry.get("id","")+" "+content[:900]).lower()
    hits=[name for name,pat in DOMAINS.items() if re.search(pat,hay,re.I)]
    return hits or ["non_production_or_unclear"]
def compatibility(entry: dict, content: str) -> list[str]:
    h=(entry.get("source_path","")+" "+content).lower(); tags=[]
    if re.search(r"\b(api key|api_key|token required|subscription|credits|paid plan|billing|cloud api|mcp server)\b",h): tags.append("remote_or_paid_service_possible")
    if re.search(r"\b(blender|maya|3ds.?max|unreal|unity|resolve|davinci|nuke|after effects|premiere|topaz)\b",h): tags.append("desktop_or_external_dcc")
    if re.search(r"\b(three.?js|webgl|webgpu|react|remotion|browser|javascript|typescript)\b",h): tags.append("web_runtime_or_browser")
    if re.search(r"\b(ffmpeg|python|pip|npm|node|docker|cli|command line)\b",h): tags.append("local_cli_or_runtime_dependency")
    if re.search(r"\b(godot|unity|unreal|blender|maya|3ds.?max)\b",h): tags.append("engine_or_dcc_specific")
    if not tags: tags.append("runtime_not_yet_verified")
    return sorted(set(tags))
def main() -> int:
    ap=argparse.ArgumentParser(); ap.add_argument("--manifest",default=str(MANIFEST)); ap.add_argument("--output",default=str(OUT)); args=ap.parse_args()
    manifest=json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    records=[]; errors=[]; exact=collections.defaultdict(list); normalized=collections.defaultdict(list); same_name=collections.defaultdict(list)
    for e in manifest:
        if not e.get("local_path"):
            records.append({"id":e.get("id",e.get("repository")),"repository":e.get("repository"),"classification":["blocked"],"utility":"blocked","license_status":"blocked_missing_root_license","security_findings":[],"compatibility":["not_applicable"],"decision":"do_not_promote"})
            continue
        try:
            skill=safe_file(e["local_path"]); raw=skill.read_bytes(); content=raw.decode("utf-8","replace")
            actual=sha(raw); expected=e.get("sha256")
            if actual != expected: errors.append(f"{e['id']}: SKILL SHA-256 mismatch")
            exact[actual].append(e["id"])
            same_name[pathlib.PurePosixPath(e["source_path"]).parent.name.lower()].append({"id":e["id"],"repository":e["repository"],"source_path":e["source_path"]})
            norm=re.sub(r"\s+"," ",content).strip().lower().encode()
            normalized[sha(norm)].append(e["id"])
            copied=[]
            for f in e.get("copied_files",[]):
                p=safe_file(f["path"])
                if not p.is_file(): errors.append(f"{e['id']}: missing copied file {f['path']}"); continue
                if sha(p.read_bytes()) != f.get("sha256"): errors.append(f"{e['id']}: copied file SHA-256 mismatch {f['path']}")
                copied.append(f["path"])
            lic_path=safe_file(e["license_local_path"]) if e.get("license_local_path") else None
            lic_bytes=lic_path.read_bytes() if lic_path and lic_path.is_file() else b""
            lic_text=lic_bytes.decode("utf-8","replace")
            lic_ok=bool(lic_bytes) and sha(lic_bytes)==e.get("license_sha256")
            findings=[]
            for key,pat in PATTERNS.items():
                matches=list(re.finditer(pat,content,re.I))
                if matches: findings.append({"type":key,"count":len(matches),"review":"manual_context_review_required"})
            source=(e.get("repository",""),e.get("source_path",""))
            is_sensitive=bool(re.search(r"(apk-reverse|anti-revers|binary-analysis|security)", " ".join(source), re.I))
            domains=classify(e,content)
            production=[d for d in domains if d not in ("software_pipeline","ml_model_ops","non_production_or_unclear")]
            utility="high" if production else ("medium" if any(d in domains for d in ("software_pipeline","ml_model_ops")) else "low_or_adjacent")
            records.append({
             "id":e["id"],"repository":e["repository"],"source_commit":e.get("commit"),"source_path":e["source_path"],
             "skill_sha256":actual,"classification":domains,"utility":utility,
             "license_status":"root_license_present_hash_verified_but_skill_level_rights_unconfirmed" if lic_ok else "license_missing_or_hash_mismatch",
             "license_file":e.get("license_local_path"),"spdx_candidates":license_ids(lic_text),
             "copied_file_count":len(copied),"security_findings":findings,
             "elevated_security_review":is_sensitive,"compatibility":compatibility(e,content),
             "decision":"manual_review_required_do_not_promote"
            })
        except Exception as ex: errors.append(f"{e.get('id','unknown')}: {type(ex).__name__}: {ex}")
    dup_exact=[v for v in exact.values() if len(v)>1]
    dup_norm=[v for v in normalized.values() if len(v)>1]
    name_overlaps=[{"skill_name":k,"candidates":v,"recommendation":"compare scope and quality; retain one canonical operational entry unless distinct capabilities are demonstrated"} for k,v in sorted(same_name.items()) if len(v)>1]
    summary={
      "schema_version":"1.0.0","audit_mode":"read_only_static_triage","manifest_entries":len(manifest),
      "audited_skills":len([r for r in records if r["decision"]!="do_not_promote"]),
      "blocked_entries":len([r for r in records if r["decision"]=="do_not_promote"]),
      "utility_counts":dict(collections.Counter(r.get("utility","blocked") for r in records)),
      "exact_duplicate_groups":dup_exact,"normalized_duplicate_groups":dup_norm,"same_name_overlap_groups":name_overlaps,
      "security_finding_counts":dict(collections.Counter(f["type"] for r in records for f in r.get("security_findings",[]))),
      "errors":errors,"promotion_policy":"No third-party Skill is auto-approved. Human review of actual context, source license, attribution, dependencies, safety and target runtime is mandatory.",
      "limitations":["Keyword scans are triage signals, not proof of malicious behavior or safety.","A repository root license does not automatically settle rights for every nested asset, model, dependency or copied example.","Runtime compatibility is inferred from documentation text and requires execution/testing in the target environment."],
      "skills":records
    }
    out=pathlib.Path(args.output); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    print("SKILL_AUDIT_OK" if not errors else "SKILL_AUDIT_ERRORS")
    print(f"entries={len(manifest)} audited={summary['audited_skills']} blocked={summary['blocked_entries']} exact_duplicate_groups={len(dup_exact)} normalized_duplicate_groups={len(dup_norm)}")
    print("utility="+json.dumps(summary["utility_counts"],sort_keys=True))
    print("security_signals="+json.dumps(summary["security_finding_counts"],sort_keys=True))
    for error in errors: print("ERROR "+error)
    return 1 if errors else 0
if __name__=="__main__": sys.exit(main())
