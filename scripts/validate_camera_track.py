#!/usr/bin/env python3
"""Validate CameraTrack 0.1.0 against StoryScript and the Visual Bible."""
from __future__ import annotations
import json,pathlib,sys
from typing import Any
from jsonschema import Draft202012Validator
ROOT=pathlib.Path(__file__).resolve().parents[1]
SCHEMA=ROOT/"contracts/camera-track/0.1.0/schema.json";EXAMPLE=ROOT/"contracts/camera-track/0.1.0/example-camera-track.json"
STORY=ROOT/"contracts/storyscript/0.1.0/example-project.json";BIBLE=ROOT/"contracts/visual-consistency/0.1.0/example-project.json"
def validate(track:dict[str,Any],schema:dict[str,Any],story:dict[str,Any],bible:dict[str,Any])->list[str]:
 errors=[];Draft202012Validator.check_schema(schema)
 for e in sorted(Draft202012Validator(schema).iter_errors(track),key=lambda x:(list(map(str,x.absolute_path)),x.message)):
  errors.append(f"schema {'/'.join(map(str,e.absolute_path)) or '<root>'}: {e.message}")
 if errors:return errors
 if track["projectId"]!=story["project"]["id"]:errors.append("CameraTrack points to a different StoryScript project")
 if track["timebase"]["unit"]!=story["settings"]["timebase"]["unit"]:errors.append("CameraTrack timebase differs from StoryScript timebase")
 if bible["storyProjectId"]!=track["projectId"]:errors.append("CameraTrack and Visual Bible project IDs differ")
 scenes={x["id"]:x for x in story["scenes"]}; bible_shots={x["id"]:x for x in bible["shots"]}
 grouped={}
 for shot in track["shots"]:
  scene=scenes.get(shot["sceneId"])
  if scene is None:errors.append(f"shot {shot['id']} references missing scene {shot['sceneId']}");continue
  if shot["startUs"]+shot["durationUs"]>scene["durationUs"]:errors.append(f"shot {shot['id']} exceeds scene duration")
  cameras={x["id"] for x in scene["cameras"]}
  if shot["cameraId"] not in cameras:errors.append(f"shot {shot['id']} references missing camera {shot['cameraId']}")
  entities={x["id"] for x in scene["entities"]}
  for eid in shot["framing"]["targetEntityIds"]:
   if eid not in entities:errors.append(f"shot {shot['id']} references missing framing entity {eid}")
  vb=bible_shots.get(shot["visualBibleShotId"])
  if vb is None:errors.append(f"shot {shot['id']} references missing Visual Bible shot {shot['visualBibleShotId']}")
  elif vb["sceneId"]!=shot["sceneId"] or vb["startUs"]!=shot["startUs"] or vb["durationUs"]!=shot["durationUs"]:errors.append(f"shot {shot['id']} timing/scene differs from its Visual Bible shot")
  event=next((e for e in scene["events"] if e["id"]==shot["storyEventId"]),None)
  if event is None:errors.append(f"shot {shot['id']} references missing StoryScript event {shot['storyEventId']}")
  elif event["type"]!="camera.shot" or event["cameraId"]!=shot["cameraId"] or event["atUs"]!=shot["startUs"] or event.get("durationUs",0)!=shot["durationUs"] or event.get("shotSize")!=shot["shotSize"] or event.get("movement")!=shot["movement"]["type"] or event.get("lensMm")!=shot["lens"]["focalLengthMm"]:errors.append(f"shot {shot['id']} does not match its StoryScript camera event")
  frames=shot["keyframes"];end=shot["startUs"]+shot["durationUs"]
  if frames[0]["atUs"]!=shot["startUs"] or frames[-1]["atUs"]!=end:errors.append(f"shot {shot['id']} keyframes must cover exact shot start and end")
  previous=-1
  for frame in frames:
   if frame["atUs"]<=previous:errors.append(f"shot {shot['id']} keyframes must be strictly increasing")
   if frame["atUs"]<shot["startUs"] or frame["atUs"]>end:errors.append(f"shot {shot['id']} keyframe is outside shot range")
   if frame.get("targetEntityId") and frame["targetEntityId"] not in entities:errors.append(f"shot {shot['id']} keyframe targets missing entity {frame['targetEntityId']}")
   previous=frame["atUs"]
  grouped.setdefault(shot["sceneId"],[]).append(shot)
 for scene_id,shots in grouped.items():
  ordered=sorted(shots,key=lambda x:(x["startUs"],x["id"]))
  for previous,current in zip(ordered,ordered[1:]):
   if previous["startUs"]+previous["durationUs"]>current["startUs"]:errors.append(f"camera shots {previous['id']} and {current['id']} overlap in scene {scene_id}")
 return errors
def main()->int:
 load=lambda p:json.loads(p.read_text(encoding="utf-8"))
 schema,track,story,bible=map(load,(SCHEMA,EXAMPLE,STORY,BIBLE));errors=validate(track,schema,story,bible)
 if errors:
  print("CAMERA_TRACK_INVALID");[print("- "+e) for e in errors];return 1
 print(f"CAMERA_TRACK_VALID version={track['schemaVersion']} shots={len(track['shots'])} clock={track['timebase']['unit']}")
 return 0
if __name__=="__main__":sys.exit(main())
