#!/usr/bin/env python3
"""Create the final Blender CI report from literal per-step evidence."""
from __future__ import annotations
import json
import os
import pathlib
import re
import sys

def read_text(path: pathlib.Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        return f"LOG_READ_FAILED: {type(exc).__name__}: {exc}"

def main() -> int:
    evidence = pathlib.Path(os.environ.get("EVIDENCE_DIR", "evidence"))
    results = {
        "phase_0_governance": os.environ.get("PHASE0", "unknown"),
        "phase_1_characters_glb": os.environ.get("CHARACTERS", "unknown"),
        "phase_2_cycles_cpu": os.environ.get("CYCLES", "unknown"),
        "phase_2_eevee_software": os.environ.get("EEVEE", "unknown"),
    }
    passed = all(value == "success" for value in results.values())
    logs = []
    if evidence.exists():
        for path in sorted(evidence.rglob("*.log")):
            content = read_text(path)
            logs.append({
                "path": path.as_posix(),
                "literal_output": content[-30000:],
                "truncated": len(content) > 30000,
            })

    runner_log_path = evidence / "github-actions-run.log"
    runner_log = read_text(runner_log_path) if runner_log_path.exists() else ""
    runner_errors = [
        line for line in runner_log.splitlines()
        if "##[error]" in line or "Error:" in line and "##[error]" in line
    ]
    # Include nearby step-group context so a runner-level timeout is not misreported
    # as an error emitted by Blender or by the character generator.
    runner_error_context = []
    if runner_log:
        lines = runner_log.splitlines()
        for index, line in enumerate(lines):
            if "##[error]" in line:
                start = max(0, index - 8)
                end = min(len(lines), index + 4)
                runner_error_context.append("\n".join(lines[start:end]))

    def first_text(pattern: str) -> str | None:
        for path in sorted(evidence.rglob("*")):
            if path.is_file() and path.name == pattern:
                value = read_text(path).strip()
                if value:
                    return value
        return None

    duration_text = first_text("install-duration-seconds.txt")
    size_text = first_text("blender-archive-size.txt")
    sha_text = first_text("blender-sha256.txt")
    blender_version = first_text("blender-version.txt")
    ffmpeg_version = first_text("ffmpeg-version.txt")
    license_classification = first_text("ffmpeg-license-classification.txt")
    buildconf = first_text("ffmpeg-buildconf.txt")

    installations = []
    if evidence.exists():
        for duration_path in sorted(evidence.rglob("install-duration-seconds.txt")):
            folder = duration_path.parent
            def sibling(name: str) -> str | None:
                candidate = folder / name
                value = read_text(candidate).strip() if candidate.exists() else ""
                return value or None
            duration_value = sibling("install-duration-seconds.txt")
            installations.append({
                "evidence_directory": folder.as_posix(),
                "blender_version": sibling("blender-version.txt"),
                "ffmpeg_version": sibling("ffmpeg-version.txt"),
                "duration_seconds": int(duration_value) if duration_value and duration_value.isdigit() else None,
                "tarball_sha256_calculated": sibling("blender-sha256.txt"),
                "tarball_sha256_published": sibling("blender-official-sha256.txt"),
                "tarball_size": sibling("blender-archive-size.txt"),
            })

    report = {
        "schema_version": "1.0.0",
        "overall_status": "passed" if passed else "failed",
        "criteria": results,
        "commit_sha": os.environ.get("COMMIT_SHA", ""),
        "github_run_id": os.environ.get("RUN_ID", ""),
        "workflow_run_url": f'{os.environ.get("SERVER_URL", "https://github.com")}/{os.environ.get("REPOSITORY", "")}/actions/runs/{os.environ.get("RUN_ID", "")}',
        "commit_url": f'{os.environ.get("SERVER_URL", "https://github.com")}/{os.environ.get("REPOSITORY", "")}/commit/{os.environ.get("COMMIT_SHA", "")}',
        "blender": {
            "version": blender_version,
            "official_tarball_sha256_calculated": sha_text,
            "official_tarball_sha256_published": first_text("blender-official-sha256.txt"),
            "archive_size": size_text,
            "install_duration_seconds": int(duration_text) if duration_text and duration_text.isdigit() else None,
            "version_command": "blender --version",
            "installations_by_job": installations,
        },
        "ffmpeg": {
            "version": ffmpeg_version,
            "build_configuration": buildconf,
            "libx264_classification": license_classification,
            "distribution": "test-artifact-not-distributable",
            "reason": "Ubuntu FFmpeg package is treated as a GPL build; CI media artifacts are not approved for distribution.",
        },
        "step_logs": logs,
        "runner_error_lines": runner_errors,
        "runner_error_context": runner_error_context,
        "failure_evidence": None if passed else {
            "literal_step_logs": logs,
            "literal_github_runner_errors": runner_error_context,
            "note": "A skipped step has no execution log; the report preserves its skipped conclusion and does not infer a cause.",
        },
        "limitations": [
            "No external GLB/models/images/videos",
            "No audio",
            "No Redmi device test",
            "CI render is a test artifact, not a production character library",
            "Ubuntu FFmpeg GPL/libx264 build: generated media is a non-distributable test artifact",
        ],
    }
    destination = pathlib.Path("reports/blender-ci-report.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if passed else 1

if __name__ == "__main__":
    raise SystemExit(main())
