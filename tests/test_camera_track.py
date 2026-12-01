#!/usr/bin/env python3
"""Positive and negative tests for deterministic CameraTrack timing and references."""
import copy,json,pathlib,sys,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"scripts"))
from validate_camera_track import validate
load=lambda p:json.loads(p.read_text())
TRACK=load(ROOT/"contracts/camera-track/0.1.0/example-camera-track.json");SCHEMA=load(ROOT/"contracts/camera-track/0.1.0/schema.json");STORY=load(ROOT/"contracts/storyscript/0.1.0/example-project.json");BIBLE=load(ROOT/"contracts/visual-consistency/0.1.0/example-project.json")
class CameraTrackTests(unittest.TestCase):
 def fresh(self):return copy.deepcopy(TRACK),copy.deepcopy(STORY),copy.deepcopy(BIBLE)
 def test_example_valid(self):
  t,s,b=self.fresh();self.assertEqual([],validate(t,SCHEMA,s,b))
 def test_missing_camera(self):
  t,s,b=self.fresh();t["shots"][0]["cameraId"]="missing";self.assertTrue(any("missing camera" in e for e in validate(t,SCHEMA,s,b)))
 def test_story_event_must_match_timing(self):
  t,s,b=self.fresh();t["shots"][0]["startUs"]=1000;self.assertTrue(any("does not match its StoryScript camera event" in e for e in validate(t,SCHEMA,s,b)))
 def test_story_event_camera_language_must_match(self):
  t,s,b=self.fresh();t["shots"][0]["lens"]["focalLengthMm"]=85;self.assertTrue(any("does not match its StoryScript camera event" in e for e in validate(t,SCHEMA,s,b)))
 def test_timebase_must_match_storyscript(self):
  t,s,b=self.fresh();t["timebase"]["unit"]="frames";self.assertTrue(validate(t,SCHEMA,s,b))
 def test_visual_bible_shot_must_match_timing(self):
  t,s,b=self.fresh();t["shots"][0]["durationUs"]=3000000;self.assertTrue(any("differs from its Visual Bible shot" in e for e in validate(t,SCHEMA,s,b)))
 def test_keyframes_cover_full_shot(self):
  t,s,b=self.fresh();t["shots"][0]["keyframes"][0]["atUs"]=1;self.assertTrue(any("cover exact shot start and end" in e for e in validate(t,SCHEMA,s,b)))
 def test_keyframes_are_strictly_increasing(self):
  t,s,b=self.fresh();t["shots"][0]["keyframes"][1]["atUs"]=0;self.assertTrue(any("strictly increasing" in e for e in validate(t,SCHEMA,s,b)))
 def test_no_overlapping_shots_in_same_scene(self):
  t,s,b=self.fresh();t["shots"][1]["startUs"]=3000000;self.assertTrue(any("overlap in scene" in e for e in validate(t,SCHEMA,s,b)))
 def test_target_entity_must_exist(self):
  t,s,b=self.fresh();t["shots"][0]["framing"]["targetEntityIds"]=["ghost"];self.assertTrue(any("missing framing entity" in e for e in validate(t,SCHEMA,s,b)))
if __name__=="__main__":unittest.main()
