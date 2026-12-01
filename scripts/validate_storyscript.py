#!/usr/bin/env python3
"""Validate the StoryScript JSON Schema and the checked-in example project."""
from __future__ import annotations

import json
import pathlib
import sys

from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "contracts/storyscript/0.1.0/schema.json"
EXAMPLE_PATH = ROOT / "contracts/storyscript/0.1.0/example-project.json"


def fail(message: str) -> None:
    print(f"STORYSCRIPT_INVALID: {message}")
    raise SystemExit(1)


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    project = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))

    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    errors = sorted(
        validator.iter_errors(project),
        key=lambda error: (list(map(str, error.absolute_path)), error.message),
    )
    if errors:
        for error in errors:
            location = "/".join(map(str, error.absolute_path)) or "<root>"
            print(f"- {location}: {error.message}")
        fail(f"{len(errors)} JSON Schema error(s)")

    def unique_ids(items: list[dict], label: str, seen: set[str]) -> None:
        for item in items:
            item_id = item["id"]
            if item_id in seen:
                fail(f"duplicate {label} id: {item_id}")
            seen.add(item_id)

    all_ids: set[str] = set()
    unique_ids([project["project"]], "project", all_ids)
    unique_ids(project["assets"], "asset", all_ids)
    unique_ids(project["characters"], "character", all_ids)
    unique_ids(project["scenes"], "scene", all_ids)

    assets = {item["id"]: item for item in project["assets"]}
    characters = {item["id"]: item for item in project["characters"]}

    for asset in project["assets"]:
        for dependency_id in asset.get("dependencies", []):
            if dependency_id not in assets:
                fail(f"asset {asset['id']} references missing dependency {dependency_id}")
            if dependency_id == asset["id"]:
                fail(f"asset {asset['id']} cannot depend on itself")

    dependency_state: dict[str, str] = {}

    def visit_asset(asset_id: str, stack: list[str]) -> None:
        state = dependency_state.get(asset_id)
        if state == "done":
            return
        if state == "visiting":
            fail("asset dependency cycle: " + " -> ".join([*stack, asset_id]))
        dependency_state[asset_id] = "visiting"
        for dependency_id in assets[asset_id].get("dependencies", []):
            visit_asset(dependency_id, [*stack, asset_id])
        dependency_state[asset_id] = "done"

    for asset_id in assets:
        visit_asset(asset_id, [])
    for character in project["characters"]:
        if character["assetId"] not in assets:
            fail(f"character {character['id']} references missing asset {character['assetId']}")

    for scene in project["scenes"]:
        if scene["durationUs"] <= 0:
            fail(f"scene {scene['id']} must have positive duration")
        if scene.get("environmentAssetId"):
            env = assets.get(scene["environmentAssetId"])
            if env is None:
                fail(f"scene {scene['id']} references missing environment asset")
            if env["kind"] not in {"scene3d", "model3d", "image", "video"}:
                fail(f"scene {scene['id']} environment asset has unsupported kind {env['kind']}")

        camera_ids: set[str] = set()
        entity_ids: set[str] = set()
        unique_ids(scene["cameras"], "camera", all_ids)
        camera_ids.update(camera["id"] for camera in scene["cameras"])
        unique_ids(scene["entities"], "entity", all_ids)
        entity_ids.update(entity["id"] for entity in scene["entities"])

        for entity in scene["entities"]:
            if entity["kind"] == "character":
                if entity["refId"] not in characters:
                    fail(f"entity {entity['id']} references missing character {entity['refId']}")
            elif entity["refId"] not in assets:
                fail(f"entity {entity['id']} references missing asset {entity['refId']}")

        unique_ids(scene["events"], "event", all_ids)
        for event in scene["events"]:
            start = event["atUs"]
            duration = event.get("durationUs", 0)
            if start + duration > scene["durationUs"]:
                fail(f"event {event['id']} exceeds scene {scene['id']} duration")
            if event["type"].startswith("character."):
                if event["targetId"] not in characters:
                    fail(f"event {event['id']} targets unknown character {event['targetId']}")
            elif event["type"] == "camera.shot":
                if event["cameraId"] not in camera_ids:
                    fail(f"event {event['id']} references missing camera {event['cameraId']}")
                if event.get("targetEntityId") and event["targetEntityId"] not in entity_ids:
                    fail(f"event {event['id']} references missing target entity")
            elif event["type"] == "audio.cue":
                asset = assets.get(event["assetId"])
                if asset is None or asset["kind"] != "audio":
                    fail(f"event {event['id']} references missing/non-audio asset")
                if event.get("fadeInUs", 0) + event.get("fadeOutUs", 0) > duration:
                    fail(f"event {event['id']} audio fades exceed cue duration")
            elif event["type"] == "subtitle.cue":
                if event.get("speakerId") and event["speakerId"] not in characters:
                    fail(f"event {event['id']} references missing subtitle speaker")

    for profile in project.get("outputProfiles", []):
        unique_ids([profile], "output profile", all_ids)

    print(
        "STORYSCRIPT_VALID "
        f"schema=Draft2020-12 version={project['schemaVersion']} "
        f"scenes={len(project['scenes'])} assets={len(project['assets'])} "
        f"characters={len(project['characters'])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
