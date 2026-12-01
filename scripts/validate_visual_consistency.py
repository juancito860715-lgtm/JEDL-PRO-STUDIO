#!/usr/bin/env python3
"""Validate the engine-neutral visual bible and StoryScript cross-references."""
from __future__ import annotations
import argparse,json,pathlib,sys
from typing import Any
from jsonschema import Draft202012Validator
ROOT=pathlib.Path(__file__).resolve().parents[1]
SCHEMA=ROOT/"contracts/visual-consistency/0.1.0/schema.json"; BIBLE=ROOT/"contracts/visual-consistency/0.1.0/example-project.json"; STORY=ROOT/"contracts/storyscript/0.1.0/example-project.json"
def validate(story:dict[str,Any],bible:dict[str,Any],schema:dict[str,Any])->list[str]:
 errors=[]; Draft202012Validator.check_schema(schema)
 for e in sorted(Draft202012Validator(schema).iter_errors(bible),key=lambda x:(list(map(str,x.absolute_path)),x.message)): errors.append(f"schema {'/'.join(map(str,e.absolute_path)) or '<root>'}: {e.message}")
 if errors:return errors
 if bible["storyProjectId"]!=story["project"]["id"]:errors.append("visual bible points to a different StoryScript project")
 assets={x["id"]:x for x in story["assets"]}; chars={x["id"]:x for x in story["characters"]}; scenes={x["id"]:x for x in story["scenes"]}; refs={x["id"]:x for x in bible["referenceImages"]}; anchors={x["id"]:x for x in bible["anchors"]}
 def unique(items,label):
  ids=[x["id"] for x in items]
  if len(ids)!=len(set(ids)):errors.append(f"duplicate {label} id")
 for key,label in [("referenceImages","reference image"),("anchors","anchor"),("shots","shot")]:unique(bible[key],label)
 for r in bible["referenceImages"]:
  a=assets.get(r["assetId"])
  if not a:errors.append(f"reference image {r['id']} points to missing asset {r['assetId']}");continue
  if a["kind"]!="image":errors.append(f"reference image {r['id']} asset is not an image")
  if a.get("rights",{}).get("status")=="restricted":errors.append(f"reference image {r['id']} has restricted rights")
  if r["targetKind"]=="character" and r["targetRef"] not in chars:errors.append(f"reference image {r['id']} points to unknown character")
  if r["targetKind"]=="asset" and r["targetRef"] not in assets:errors.append(f"reference image {r['id']} points to unknown asset")
  if r["targetKind"]=="project" and r["targetRef"]!=story["project"]["id"]:errors.append(f"reference image {r['id']} points to unknown project")
 for a in bible["anchors"]:
  if a["subjectKind"]=="character" and a["subjectRef"] not in chars:errors.append(f"anchor {a['id']} points to unknown character")
  if a["subjectKind"]=="asset" and a["subjectRef"] not in assets:errors.append(f"anchor {a['id']} points to unknown asset")
  if a["subjectKind"]=="project" and a["subjectRef"]!=story["project"]["id"]:errors.append(f"anchor {a['id']} points to unknown project")
  if a.get("assetRef") and a["assetRef"] not in assets:errors.append(f"anchor {a['id']} points to missing render asset")
  if a["requiresRenderableAsset"] and not a.get("assetRef"):errors.append(f"anchor {a['id']} requires a renderable asset but has none")
  for rid in a["referenceImageIds"]:
   r=refs.get(rid)
   if not r:errors.append(f"anchor {a['id']} references missing image {rid}")
   elif r["targetRef"]!=a["subjectRef"] and r["targetKind"]!="project":errors.append(f"anchor {a['id']} uses image {rid} for a different subject")
 global_ids=set(bible["visualRules"]["globalAnchorIds"])
 for aid in global_ids:
  if aid not in anchors:errors.append(f"global visual rule references missing anchor {aid}")
 if bible["visualRules"]["requireStyleAnchor"] and not any(anchors.get(aid,{}).get("type")=="style" for aid in global_ids):errors.append("global visual rules must include a style anchor")
 if bible["sourceMode"] in {"reference-images","hybrid"} and not bible["referenceImages"]:errors.append("reference mode requires reference images")
 if bible["sourceMode"] in {"code","hybrid"} and not bible.get("codePlan"):errors.append("code mode requires declarative codePlan")
 for shot in bible["shots"]:
  scene=scenes.get(shot["sceneId"])
  if not scene:errors.append(f"shot {shot['id']} references missing scene");continue
  if shot["startUs"]+shot["durationUs"]>scene["durationUs"]:errors.append(f"shot {shot['id']} exceeds scene duration")
  sids=set(shot["anchorIds"])
  for aid in sids:
   if aid not in anchors:errors.append(f"shot {shot['id']} references missing anchor {aid}")
  missing=global_ids-sids
  if missing:errors.append(f"shot {shot['id']} does not inherit global anchors: {', '.join(sorted(missing))}")
  for sid in shot["subjectRefs"]:
   if sid not in chars:errors.append(f"shot {shot['id']} references unknown character {sid}")
   elif not any(a["type"]=="character" and a["subjectKind"]=="character" and a["subjectRef"]==sid and a["id"] in sids for a in bible["anchors"]):errors.append(f"shot {shot['id']} has no identity anchor for character {sid}")
  env=scene.get("environmentAssetId")
  if env and not any(a["type"]=="environment" and a["subjectKind"]=="asset" and a["subjectRef"]==env and a["id"] in sids for a in bible["anchors"]):errors.append(f"shot {shot['id']} has no environment anchor for {env}")
  for o in shot["overrides"]:
   a=anchors.get(o["anchorId"])
   if not a:errors.append(f"shot {shot['id']} override references missing anchor {o['anchorId']}")
   elif a["lock"]=="locked" and o["approval"]!="approved":errors.append(f"shot {shot['id']} changes locked anchor {a['id']} without approval")
   elif not bible["visualRules"]["allowUnapprovedOverrides"] and o["approval"]!="approved":errors.append(f"shot {shot['id']} has unapproved visual override")
 return errors
def main()->int:
 p=argparse.ArgumentParser();p.add_argument("--story",type=pathlib.Path,default=STORY);p.add_argument("--bible",type=pathlib.Path,default=BIBLE);p.add_argument("--schema",type=pathlib.Path,default=SCHEMA);a=p.parse_args()
 s=json.loads(a.story.read_text());b=json.loads(a.bible.read_text());sc=json.loads(a.schema.read_text());errors=validate(s,b,sc)
 if errors:
  print("VISUAL_CONSISTENCY_INVALID")
  for e in errors:print("- "+e)
  return 1
 print(f"VISUAL_CONSISTENCY_VALID schema={b['schemaVersion']} anchors={len(b['anchors'])} references={len(b['referenceImages'])} shots={len(b['shots'])}");return 0
if __name__=="__main__":sys.exit(main())
