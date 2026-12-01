#!/usr/bin/env python3
"""Positive and negative tests for StylePackage contract and cross references."""
import copy,json,pathlib,sys,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"scripts"))
from validate_style_package import validate
load=lambda p:json.loads(p.read_text())
PACKAGE=load(ROOT/"contracts/style-package/0.1.0/example-style-package.json");SCHEMA=load(ROOT/"contracts/style-package/0.1.0/schema.json");CATALOG=load(ROOT/"contracts/style-package/0.1.0/catalog-plan.json");STORY=load(ROOT/"contracts/storyscript/0.1.0/example-project.json");BIBLE=load(ROOT/"contracts/visual-consistency/0.1.0/example-project.json")
class StylePackageTests(unittest.TestCase):
 def fresh(self):return copy.deepcopy(PACKAGE),copy.deepcopy(STORY),copy.deepcopy(BIBLE),copy.deepcopy(CATALOG)
 def test_example_valid(self):
  p,s,b,c=self.fresh();self.assertEqual([],validate(p,SCHEMA,s,b,c))
 def test_missing_style_anchor(self):
  p,s,b,c=self.fresh();p["visualBibleAnchorId"]="missing";self.assertTrue(any("missing Visual Bible anchor" in e for e in validate(p,SCHEMA,s,b,c)))
 def test_wrong_anchor_type(self):
  p,s,b,c=self.fresh();p["visualBibleAnchorId"]="ochun-identity";self.assertTrue(any("must be a style anchor" in e for e in validate(p,SCHEMA,s,b,c)))
 def test_reference_image_must_exist(self):
  p,s,b,c=self.fresh();p["referenceImageIds"].append("not-a-reference");self.assertTrue(any("missing Visual Bible image" in e for e in validate(p,SCHEMA,s,b,c)))
 def test_renderer_verified_requires_image_evidence(self):
  p,s,b,c=self.fresh();p["status"]="renderer-verified";p["renderEvidence"]={"representativeFrameAssetIds":["char-ochun-glb"],"reviewedAt":"2026-11-30T12:00:00Z","reviewer":"reviewer","notes":"checked"};self.assertTrue(any("must reference an image asset" in e for e in validate(p,SCHEMA,s,b,c)))
 def test_22_family_target_is_preserved(self):
  p,s,b,c=self.fresh();c["targetFamilyCount"]=7;self.assertTrue(any("target must remain 22" in e for e in validate(p,SCHEMA,s,b,c)))
 def test_unknown_family_rejected(self):
  p,s,b,c=self.fresh();p["familyId"]="not-defined";self.assertTrue(any("not in the initial defined family set" in e for e in validate(p,SCHEMA,s,b,c)))
if __name__=="__main__":unittest.main()
