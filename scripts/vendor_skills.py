#!/usr/bin/env python3
"""Discover and vendor selected upstream Skill folders into pending review.

Downloads only Skill folders matching engineering domains. Content is stored as
untrusted reference material; this script never executes imported instructions.
"""
from __future__ import annotations
import argparse, hashlib, json, pathlib, re, urllib.request, urllib.error
ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCES = [
 ("sickn33/agentic-awesome-skills","main"),
 ("wshobson/agents","main"),
 ("vercel-labs/agent-skills","main"),
 ("addyosmani/agent-skills","main"),
 ("huggingface/skills","main"),
 ("CloudAI-X/threejs-skills","main"),
 ("mattpocock/skills","main"),
 ("amElnagdy/guard-skills","master"),
]
TERMS = re.compile(r"(python|typescript|javascript|json|schema|testing|test-driven|debug|code-review|security|agent|machine-learning|hugging.face|three.?js|webgl|animation|video|audio|render|frontend|backend|architecture)", re.I)
MAX_FILE_BYTES = 250_000
def get(url):
    req = urllib.request.Request(url, headers={"Accept":"application/vnd.github+json","User-Agent":"JEDL-Skill-Vendor/1.0"})
    with urllib.request.urlopen(req, timeout=30) as response: return response.read()
def safe_rel(path):
    p = pathlib.PurePosixPath(path)
    if p.is_absolute() or ".." in p.parts: raise ValueError("unsafe upstream path")
    return p
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-per-source", type=int, default=20)
    args = ap.parse_args()
    dest = ROOT / "skills" / "pending-review"
    dest.mkdir(parents=True, exist_ok=True)
    manifest = []
    for repo, branch in SOURCES:
        try:
            commit = json.loads(get(f"https://api.github.com/repos/{repo}/commits/{branch}"))
            commit_sha = commit["sha"]
            tree = json.loads(get(f"https://api.github.com/repos/{repo}/git/trees/{commit_sha}?recursive=1"))
            if tree.get("truncated"): print(f"WARNING {repo}: upstream tree truncated; review coverage incomplete")
            candidates = [x for x in tree.get("tree",[]) if x.get("type")=="blob" and x["path"].endswith("SKILL.md") and TERMS.search(x["path"])]
            source_license = None
            for license_name in ("LICENSE","LICENSE.md","LICENSE.txt","LICENCE","COPYING"):
                try:
                    source_license = get(f"https://raw.githubusercontent.com/{repo}/{commit_sha}/{license_name}")
                    (dest / (re.sub(r"[^a-z0-9-]+","-",repo.lower()) + "-LICENSE.txt")).write_bytes(source_license)
                    break
                except Exception: pass
            copied = 0
            for item in candidates[:args.max_per_source]:
                skill_path = safe_rel(item["path"])
                skill_dir = skill_path.parent
                slug = re.sub(r"[^a-z0-9-]+","-",f"{repo}-{skill_dir}".lower()).strip("-")
                target = dest / slug
                target.mkdir(parents=True, exist_ok=True)
                # Copy the Skill document and small sibling/reference files only.
                related = [x for x in tree.get("tree",[]) if x.get("type")=="blob" and (x["path"]==item["path"] or x["path"].startswith(str(skill_dir)+"/"))]
                for entry in related:
                    rel = safe_rel(entry["path"]).relative_to(skill_dir)
                    url = f"https://raw.githubusercontent.com/{repo}/{commit_sha}/{entry['path']}"
                    data = get(url)
                    if len(data) > MAX_FILE_BYTES: continue
                    out = target / rel
                    out.parent.mkdir(parents=True, exist_ok=True)
                    out.write_bytes(data)
                skill_file = target / "SKILL.md"
                if not skill_file.is_file(): continue
                manifest.append({
                    "id":slug,"repository":repo,"commit":commit_sha,"source_path":item["path"],
                    "source_blob_sha":item.get("sha"),"local_path":str(skill_file.relative_to(ROOT)),
                    "sha256":hashlib.sha256(skill_file.read_bytes()).hexdigest(),
                    "license_file":str((dest/(re.sub(r"[^a-z0-9-]+","-",repo.lower())+"-LICENSE.txt")).relative_to(ROOT)) if source_license else None,
                    "status":"pending-license-security-and-compatibility-review"
                })
                copied += 1
            print(f"VENDORED {repo}: candidates={len(candidates)} copied={copied} license={'found' if source_license else 'missing'}")
        except Exception as exc:
            print(f"WARNING {repo}: {type(exc).__name__}: {exc}")
    (dest / "vendor-manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    print(f"VENDOR_PENDING_REVIEW total={len(manifest)}; no imported Skill is automatically approved")
if __name__ == "__main__": main()
