#!/usr/bin/env python3
"""Discover and copy selected upstream SKILL.md files into pending review.

Uses GitHub's public REST API. It does not execute imported content. Imported files
remain untrusted until license/security review and explicit registry promotion.
"""
from __future__ import annotations
import argparse, json, pathlib, re, urllib.request, urllib.error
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
def get(url):
    req = urllib.request.Request(url, headers={"Accept":"application/vnd.github+json","User-Agent":"JEDL-Skill-Vendor/1.0"})
    with urllib.request.urlopen(req, timeout=30) as response: return response.read()
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-per-source", type=int, default=20)
    args = ap.parse_args()
    dest = ROOT / "skills" / "pending-review"
    dest.mkdir(parents=True, exist_ok=True)
    manifest = []
    for repo, branch in SOURCES:
        try:
            tree = json.loads(get(f"https://api.github.com/repos/{repo}/git/trees/{branch}?recursive=1"))
            candidates = [x for x in tree.get("tree",[]) if x.get("type")=="blob" and x["path"].endswith("SKILL.md") and TERMS.search(x["path"])]
            for item in candidates[:args.max_per_source]:
                raw = get(f"https://raw.githubusercontent.com/{repo}/{branch}/{item['path']}")
                slug = re.sub(r"[^a-z0-9-]+","-",f"{repo}-{pathlib.PurePosixPath(item['path']).parent}".lower()).strip("-")
                target = dest / slug
                target.mkdir(parents=True, exist_ok=True)
                (target / "SKILL.md").write_bytes(raw)
                manifest.append({"id":slug,"repository":repo,"branch":branch,"source_path":item["path"],"sha":item.get("sha"),"status":"pending-license-and-security-review","local_path":str((target/"SKILL.md").relative_to(ROOT))})
            print(f"DISCOVERED {repo}: {len(candidates)} candidates; copied {min(len(candidates),args.max_per_source)} SKILL.md files")
        except Exception as exc:
            print(f"WARNING {repo}: {type(exc).__name__}: {exc}")
    (dest / "vendor-manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    print(f"VENDOR_PENDING_REVIEW total={len(manifest)}; nothing is approved or executable")
if __name__ == "__main__": main()
