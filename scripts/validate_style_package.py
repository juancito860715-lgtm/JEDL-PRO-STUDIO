#!/usr/bin/env python3
"""Validate StylePackage 0.1.0 against StoryScript and the Visual Bible."""
from __future__ import annotations
import json, pathlib, sys
from typing import Any
from jsonschema import Draft202012Validator
ROOT=pathlib.Path(__file__).resolve().parents[1]
SCHEMA=ROOT/"contracts/style-package/0.1.0/schema.json"
EXAMPLE=ROOT/"contracts/style-package/0.1.0/example-style-package.json"
CATALOG=ROOT/"contracts/style-package/0.1.0/catalog-plan.json"
STORY=ROOT/"contracts/storyscript/0.1.0/example-project.json"
BIBLE=ROOT/"contracts/visual-consistency/0.1.0/example-project.json"
def validate(package:dict[str,Any],schema:dict[str,Any],story:dict[str,Any],bible:dict[str,Any],catalog:dict[str,Any])->list[str]:
 errors=[]; Draft202012Validator.check_schema(schema)
 for e in sorted(Draft202012Validator(schema).iter_errors(package),key=lambda x:(list(map(str,x.absolute_path)),x.message)):
  errors.append(f"schema {'/'.join(map(str,e.absolute_path)) or '<root>'}: {e.message}")
 if errors:return errors
 if package["storyProjectId"]!=story["project"]["id"]:errors.append("StylePackage points to a different StoryScript project")
 if bible["storyProjectId"]!=package["storyProjectId"]:errors.append("Visual Bible and StylePackage project IDs differ")
 anchors={x["id"]:x for x in bible["anchors"]}; anchor=anchors.get(package["visualBibleAnchorId"])
 if anchor is None:errors.append("StylePackage references a missing Visual Bible anchor")
 elif anchor["type"]!="style":errors.append("StylePackage anchor must be a style anchor")
 refs={x["id"] for x in bible["referenceImages"]}
 for rid in package.get("referenceImageIds",[]):
  if rid not in refs:errors.append(f"StylePackage references missing Visual Bible image {rid}")
 assets={x["id"]:x for x in story["assets"]}
 for aid in package.get("assetRefs",[]):
  if aid not in assets:errors.append(f"StylePackage references missing asset {aid}")
 if package["scope"]["kind"]=="project" and package["scope"]["targetRef"]!=story["project"]["id"]:errors.append("project scope target does not match StoryScript project")
 elif package["scope"]["kind"]=="character" and package["scope"]["targetRef"] not in {x["id"] for x in story["characters"]}:errors.append("character scope target is missing")
 elif package["scope"]["kind"] in {"environment","prop"} and package["scope"]["targetRef"] not in assets:errors.append("asset scope target is missing")
 elif package["scope"]["kind"]=="shot" and package["scope"]["targetRef"] not in {x["id"] for x in bible["shots"]}:errors.append("shot scope target is missing")
 if package["status"] in {"asset-bound","approved-asset"} and not package.get("assetRefs"):errors.append("asset-bound StylePackage requires at least one bound asset")
 if package["status"]=="renderer-verified":
  evidence=package.get("renderEvidence",{}); frame_ids=evidence.get("representativeFrameAssetIds",[])
  if not frame_ids:errors.append("renderer-verified StylePackage requires representative frame evidence")
  for fid in frame_ids:
   if fid not in assets or assets[fid]["kind"]!="image":errors.append(f"render evidence {fid} must reference an image asset")
 defined={x["id"] for x in catalog.get("definedFamilies",[])}
 if package["familyId"] not in defined:errors.append(f"style family {package['familyId']} is not in the initial defined family set")
 if catalog.get("targetFamilyCount")!=22:errors.append("style catalog target must remain 22 families")
 if len(defined)+catalog.get("remainingFamiliesToCurate",-1)!=catalog.get("targetFamilyCount"):errors.append("style catalog defined and remaining family counts do not add up to target")
 return errors
def main()->int:
 load=lambda p:json.loads(p.read_text(encoding="utf-8"))
 schema,package,catalog,story,bible=map(load,(SCHEMA,EXAMPLE,CATALOG,STORY,BIBLE))
 errors=validate(package,schema,story,bible,catalog)
 if errors:
  print("STYLE_PACKAGE_INVALID");[print("- "+e) for e in errors];return 1
 print(f"STYLE_PACKAGE_VALID version={package['schemaVersion']} family={package['familyId']} catalog={len(catalog['definedFamilies'])}/{catalog['targetFamilyCount']}")
 return 0
if __name__=="__main__":sys.exit(main())
