#!/usr/bin/env python3
"""Verify pinned, curated imported Skills without executing their contents."""
from __future__ import annotations
import hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "skill-registry.json"
ALLOWED = {"SKILL.md", "README.md", "LICENSE", "SOURCE-MANIFEST.json"}

def digest(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def safe_path(value: str) -> pathlib.Path:
    rel = pathlib.PurePosixPath(value)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError(f"unsafe path: {value}")
    return ROOT.joinpath(*rel.parts)

def main() -> int:
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    errors, checked = [], 0
    for entry in registry.get("imported_skills", []):
        if not entry.get("source_manifest_path"):
            continue  # Older curated entries predate source-manifest enforcement.
        checked += 1
        try:
            skill = safe_path(entry["path"])
            license_file = safe_path(entry["license_path"])
            manifest_file = safe_path(entry["source_manifest_path"])
            for path in (skill, license_file, manifest_file):
                if not path.is_file():
                    errors.append(f"{entry.get('id')}: missing {path.relative_to(ROOT)}")
            if errors and any(not p.is_file() for p in (skill, license_file, manifest_file)):
                continue
            if digest(skill) != entry.get("sha256"):
                errors.append(f"{entry['id']}: Skill SHA-256 mismatch")
            if digest(license_file) != entry.get("license_sha256"):
                errors.append(f"{entry['id']}: license SHA-256 mismatch")
            if digest(manifest_file) != entry.get("source_manifest_sha256"):
                errors.append(f"{entry['id']}: source manifest SHA-256 mismatch")
            manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
            if manifest.get("repository") != entry.get("source_repository"):
                errors.append(f"{entry['id']}: source repository mismatch")
            if manifest.get("commit") != entry.get("source_commit"):
                errors.append(f"{entry['id']}: source commit mismatch")
            if manifest.get("license") != entry.get("license"):
                errors.append(f"{entry['id']}: license identifier mismatch")
            if manifest.get("license_file", {}).get("sha256") != entry.get("upstream_license_sha256"):
                errors.append(f"{entry['id']}: upstream license evidence mismatch")
            folder = skill.parent
            for path in folder.rglob("*"):
                if path.is_file() and path.name not in ALLOWED:
                    errors.append(f"{entry['id']}: unexpected imported file {path.relative_to(ROOT)}")
            if not re.fullmatch(r"[0-9a-f]{40}", entry.get("source_commit", "")):
                errors.append(f"{entry['id']}: upstream commit is not pinned to a full SHA")
        except Exception as exc:
            errors.append(f"{entry.get('id', '<unknown>')}: {exc}")
    if not checked:
        errors.append("no imported Skills with source-manifest enforcement were found")
    if errors:
        print("IMPORTED_SKILLS_FAIL")
        for error in errors:
            print("- " + error)
        return 1
    print(f"IMPORTED_SKILLS_OK verified={checked}; content is data only and is never executed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
