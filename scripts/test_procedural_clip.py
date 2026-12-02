#!/usr/bin/env python3
"""Standard-library tests for the procedural clip contract and deterministic frames."""
from __future__ import annotations
import copy, hashlib, json, tempfile, unittest
from pathlib import Path
from render_procedural_clip import ROOT, load_and_validate, render_frame_rgb
SCRIPT=ROOT/"examples/procedural-clip/shots.json"

class ProceduralClipTests(unittest.TestCase):
    def setUp(self): self.data=json.loads(SCRIPT.read_text(encoding="utf-8"))
    def write_script(self,data):
        temp=tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup); path=Path(temp.name)/"shots.json"
        path.write_text(json.dumps(data),encoding="utf-8")
        (Path(temp.name)/"shots.schema.json").write_text((SCRIPT.parent/"shots.schema.json").read_text(encoding="utf-8"),encoding="utf-8")
        return path
    def test_valid_json(self): self.assertEqual(load_and_validate(SCRIPT)["duration_frames"],72)
    def test_unknown_field_rejected(self):
        bad=copy.deepcopy(self.data); bad["unexpected"]=True
        with self.assertRaises(ValueError): load_and_validate(self.write_script(bad))
    def test_fractional_frame_time_rejected(self):
        bad=copy.deepcopy(self.data); bad["shots"][0]["start_frame"]=0.5
        with self.assertRaises(ValueError): load_and_validate(self.write_script(bad))
    def test_frame_out_of_range_rejected(self):
        script=load_and_validate(SCRIPT)
        with self.assertRaises(IndexError): render_frame_rgb(72,script)
        with self.assertRaises(IndexError): render_frame_rgb(-1,script)
    def test_hash_stable_across_executions_and_reverse_order(self):
        script=load_and_validate(SCRIPT); indices=[0,7,15,23,31,36,44,53,62,71]
        forward={i:hashlib.sha256(render_frame_rgb(i,script)).hexdigest() for i in indices}
        reverse={i:hashlib.sha256(render_frame_rgb(i,script)).hexdigest() for i in reversed(indices)}
        repeated={i:hashlib.sha256(render_frame_rgb(i,script)).hexdigest() for i in indices}
        self.assertEqual(forward,reverse); self.assertEqual(forward,repeated)

if __name__=="__main__": unittest.main(verbosity=2)
