#!/usr/bin/env python3
"""Positive and negative tests for Visual Bible continuity rules."""
import copy,json,pathlib,sys,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"scripts"))
from validate_visual_consistency import validate
STORY=json.loads((ROOT/"contracts/storyscript/0.1.0/example-project.json").read_text());BIBLE=json.loads((ROOT/"contracts/visual-consistency/0.1.0/example-project.json").read_text());SCHEMA=json.loads((ROOT/"contracts/visual-consistency/0.1.0/schema.json").read_text())
class VisualBibleTests(unittest.TestCase):
 def fresh(self):return copy.deepcopy(STORY),copy.deepcopy(BIBLE)
 def test_example_valid(self):
  s,b=self.fresh();self.assertEqual([],validate(s,b,SCHEMA))
 def test_missing_reference_asset(self):
  s,b=self.fresh();s["assets"]=[a for a in s["assets"] if a["id"]!="reference-ochun-front"];self.assertTrue(any("missing asset reference-ochun-front" in e for e in validate(s,b,SCHEMA)))
 def test_global_style_inherited(self):
  s,b=self.fresh();b["shots"][0]["anchorIds"].remove("style-master");self.assertTrue(any("does not inherit global anchors" in e for e in validate(s,b,SCHEMA)))
 def test_character_identity_anchor_required(self):
  s,b=self.fresh();b["shots"][0]["anchorIds"].remove("ochun-identity");self.assertTrue(any("no identity anchor for character ochun" in e for e in validate(s,b,SCHEMA)))
 def test_locked_change_requires_approval(self):
  s,b=self.fresh();b["shots"][0]["overrides"].append({"anchorId":"ochun-identity","field":"wardrobe","reason":"intentional story change","approval":"pending"});self.assertTrue(any("without approval" in e for e in validate(s,b,SCHEMA)))
 def test_shot_time_in_scene(self):
  s,b=self.fresh();b["shots"][0]["durationUs"]=99000000;self.assertTrue(any("exceeds scene duration" in e for e in validate(s,b,SCHEMA)))
 def test_restricted_reference_rights(self):
  s,b=self.fresh();next(a for a in s["assets"] if a["id"]=="reference-ochun-front")["rights"]["status"]="restricted";self.assertTrue(any("restricted rights" in e for e in validate(s,b,SCHEMA)))
if __name__=="__main__":unittest.main()
