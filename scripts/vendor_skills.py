#!/usr/bin/env python3
"""Vendor selected upstream SKILL.md folders into pending review.

Pins every source to an exact commit, copies only relevant Skill folders plus the
upstream root license, records SHA-256 digests, and never executes imported content.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCES = [
    ("sickn33/agentic-awesome-skills", "main"),
    ("wshobson/agents", "main"),
    ("vercel-labs/agent-skills", "main"),
    ("addyosmani/agent-skills", "main"),
    ("huggingface/skills", "main"),
    ("CloudAI-X/threejs-skills", "main"),
    ("mattpocock/skills", "main"),
    ("amElnagdy/guard-skills", "master"),
    ("VisualxIntelligence/motion-tools-and-skills", "main"),
    # Broad audiovisual production and analysis collections; all remain pending review.
    ("calesthio/generative-media-skills", "main"),
    ("lisn0/reverse-engineer-any-video", "main"),
    ("gitethanwoo/video-editing", "main"),
    ("konradre/video-production-skills", "main"),
    ("scenario-labs/skills", "main"),
]
TERMS = re.compile(
    r"(python|typescript|javascript|json|schema|testing|test-driven|debug|"
    r"code-review|security|agent|machine-learning|hugging.face|"
    r"three.?js|react-three|webgl|webgpu|wgpu|animation|video|image|audio|"
    r"music|sound|voice|speech|tts|asr|whisper|transcript|transcription|"
    r"caption|subtitle|story|script|screenplay|storyboard|preprod|production|"
    r"postprod|edit|editorial|cut|scene|shot|camera|cinema|cinematography|"
    r"lighting|color|grade|composit|vfx|visual-effects|foley|sfx|"
    r"asset|model|sculpt|retopo|uv|pbr|texture|rig|skinning|blendshape|"
    r"lipsync|lip-sync|mocap|motion|pose|hand|face|photogrammetry|depth|"
    r"nerf|splat|gaussian|render|encode|ffmpeg|remotion|hyperframes|"
    r"blender|unreal|unity|godot|comfyui|manim|motion-canvas|gsap|"
    r"touchdesigner|resolve|davinci|nuke|fusion|after-effects|premiere|"
    r"opentimeline|otio|color-management|sound-design|music-gen|"
    r"voice-over|narration|b-roll|reverse|analysis|reference|continuity|"
    r"quality|export|delivery|localization|ocr|detect|scene-detection|"
    r"shot-detection|beat|sync|mix|master|camera-control|shader|"
    r"generative|diffusion|ai-video|video-generation|audio-post|"
    r"3d|2d|frontend|backend|architecture)",
    re.I,
)
LICENSE_NAMES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING")
MAX_FILE_BYTES = 250_000
MAX_FILES_PER_SKILL = 8


def get(url: str) -> bytes:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "JEDL-PRO-STUDIO-Skill-Vendor/1.0",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def safe_path(raw: str) -> pathlib.PurePosixPath:
    path = pathlib.PurePosixPath(raw)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"unsafe upstream path: {raw}")
    return path


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


# Spread each import batch across production disciplines instead of taking the
# first alphabetic paths from a large upstream repository.
DISCOVERY_BUCKETS = [
    ("reverse-video", re.compile(r"(reverse|teardown|shot-detection|scene-detection|contact-sheet|transcript|ocr|camera-analysis|video-analysis)", re.I)),
    ("story-and-direction", re.compile(r"(story|screenplay|script|storyboard|preprod|cinematography|film-direction|shotcraft)", re.I)),
    ("audio", re.compile(r"(audio|music|sound|voice|speech|tts|asr|foley|sfx|mix|master|lipsync)", re.I)),
    ("mocap-and-character", re.compile(r"(mocap|mediapipe|pose|hand|face|retarget|rig|character-animation)", re.I)),
    ("3d-and-dcc", re.compile(r"(three.?js|threejs|blender|unreal|unity|godot|3d|modeling|sculpt|retopo|pbr|photogrammetry|gaussian|nerf)", re.I)),
    ("2d-and-motion-design", re.compile(r"(2d|motion-graphics|motion-canvas|manim|remotion|gsap|typography|infographic|diagram-animation)", re.I)),
    ("editing-and-vfx", re.compile(r"(editing|editorial|cut|composit|vfx|color-grade|color-grading|rotoscop|keying|caption|subtitle|localization)", re.I)),
    ("generative-media", re.compile(r"(generative|diffusion|comfyui|image-generation|video-generation|image-to-video|text-to-video|avatar)", re.I)),
    ("render-and-delivery-qa", re.compile(r"(render|encode|ffmpeg|export|delivery|quality|\bqa\b|validation|codec)", re.I)),
    ("software-and-pipeline", re.compile(r"(python|typescript|javascript|json|schema|testing|security|architecture|pipeline|asset-management)", re.I)),
]


def select_candidates(candidates: list[dict], limit: int) -> list[dict]:
    buckets = {name: [] for name, _ in DISCOVERY_BUCKETS}
    unclassified = []
    for item in sorted(candidates, key=lambda value: value.get("path", "")):
        path = item.get("path", "")
        category = next(
            (name for name, pattern in DISCOVERY_BUCKETS if pattern.search(path)),
            None,
        )
        if category is None:
            unclassified.append(item)
        else:
            buckets[category].append(item)

    selected = []
    while len(selected) < limit:
        progressed = False
        for name, _ in DISCOVERY_BUCKETS:
            if buckets[name]:
                selected.append(buckets[name].pop(0))
                progressed = True
                if len(selected) >= limit:
                    break
        if not progressed:
            break

    if len(selected) < limit:
        selected.extend(unclassified[: limit - len(selected)])
    return selected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-per-source", type=int, default=12)
    args = parser.parse_args()
    if not 1 <= args.max_per_source <= 40:
        parser.error("--max-per-source must be between 1 and 40")

    destination = ROOT / "skills" / "pending-review"
    destination.mkdir(parents=True, exist_ok=True)
    manifest = []

    for repository, branch in SOURCES:
        try:
            commit_data = json.loads(
                get(f"https://api.github.com/repos/{repository}/commits/{branch}")
            )
            commit = commit_data["sha"]
            tree_data = json.loads(
                get(f"https://api.github.com/repos/{repository}/git/trees/{commit}?recursive=1")
            )
            if tree_data.get("truncated"):
                print(f"WARNING {repository}: upstream tree truncated; results incomplete")

            license_bytes = None
            license_name = None
            for name in LICENSE_NAMES:
                try:
                    license_bytes = get(
                        f"https://raw.githubusercontent.com/{repository}/{commit}/{name}"
                    )
                    license_name = name
                    break
                except Exception:
                    continue
            if not license_bytes:
                manifest.append({
                    "repository": repository,
                    "commit": commit,
                    "status": "blocked-missing-root-license",
                    "note": "No recognized root license file found; no Skill content copied.",
                })
                print(f"BLOCKED {repository}: no recognized root license")
                continue

            license_slug = re.sub(r"[^a-z0-9-]+", "-", repository.lower()).strip("-")
            license_path = destination / f"{license_slug}-LICENSE-{commit[:12]}.txt"
            license_path.write_bytes(license_bytes)
            candidates = [
                item for item in tree_data.get("tree", [])
                if item.get("type") == "blob"
                and item.get("mode") == "100644"
                and item.get("path", "").endswith("SKILL.md")
                and TERMS.search(item.get("path", ""))
            ]
            copied = 0
            selected_candidates = select_candidates(candidates, args.max_per_source)
            for item in selected_candidates:
                skill_file = safe_path(item["path"])
                skill_dir = skill_file.parent
                folder_slug = re.sub(
                    r"[^a-z0-9-]+", "-",
                    f"{repository}-{skill_dir}".lower()
                ).strip("-")
                target = destination / folder_slug
                related = [
                    entry for entry in tree_data.get("tree", [])
                    if entry.get("type") == "blob"
                    and entry.get("mode") == "100644"
                    and (entry["path"] == item["path"]
                         or entry["path"].startswith(str(skill_dir) + "/"))
                ][:MAX_FILES_PER_SKILL]
                copied_files = []
                for entry in related:
                    relative = safe_path(entry["path"]).relative_to(skill_dir)
                    data = get(
                        f"https://raw.githubusercontent.com/{repository}/{commit}/{entry['path']}"
                    )
                    if len(data) > MAX_FILE_BYTES:
                        continue
                    output = target / relative
                    output.parent.mkdir(parents=True, exist_ok=True)
                    output.write_bytes(data)
                    copied_files.append({
                        "path": str(output.relative_to(ROOT)),
                        "sha256": sha256(data),
                        "source_path": entry["path"],
                        "source_blob_sha": entry.get("sha"),
                    })
                local_skill = target / "SKILL.md"
                if not local_skill.is_file():
                    continue
                manifest.append({
                    "id": folder_slug,
                    "repository": repository,
                    "branch": branch,
                    "commit": commit,
                    "source_path": item["path"],
                    "source_blob_sha": item.get("sha"),
                    "local_path": str(local_skill.relative_to(ROOT)),
                    "sha256": sha256(local_skill.read_bytes()),
                    "license": license_name,
                    "license_local_path": str(license_path.relative_to(ROOT)),
                    "license_sha256": sha256(license_bytes),
                    "copied_files": copied_files,
                    "status": "pending-license-security-and-compatibility-review",
                })
                copied += 1
            print(
                f"VENDORED {repository}: candidates={len(candidates)} "
                f"copied={copied} commit={commit[:12]} license={license_name}"
            )
        except Exception as error:
            print(f"WARNING {repository}: {type(error).__name__}: {error}")

    manifest_path = destination / "vendor-manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"VENDOR_PENDING_REVIEW total={sum(1 for x in manifest if x.get('local_path'))}; "
        f"blocked={sum(1 for x in manifest if x.get('status','').startswith('blocked'))}; "
        "nothing imported is approved or executable"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
