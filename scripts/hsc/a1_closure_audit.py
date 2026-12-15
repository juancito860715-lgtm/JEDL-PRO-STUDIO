#!/usr/bin/env python3
"""Reproducible integrity audit for the H-SC A.1 closure register."""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path
EXPECTED_SOURCE_BLOB_SHA = "88ba6432fa90c4d3e3ed539a6ccb0cd5d1208f40"
BLOCKS = ["HSC_A1_BLOCK_00_10.md","HSC_A1_BLOCK_11_20.md","HSC_A1_BLOCK_21_30.md","HSC_A1_BLOCK_31_40.md","HSC_A1_BLOCK_41_50.md","HSC_A1_BLOCK_51_60.md","HSC_A1_BLOCK_61_70.md","HSC_A1_BLOCK_71_80.md","HSC_A1_BLOCK_81_90.md","HSC_A1_BLOCK_91_99.md"]
ROW = re.compile(r"^\|\s*(\d{2}-\d{2})\s*\|\s*(\d{2})\s*\|\s*([^|]+?)\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|$", re.M)
def git_blob_sha(content: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest()
def audit_a1(repo_root: Path) -> dict:
    source_bytes=(repo_root/"data/semantic-dictionary/source.json").read_bytes()
    source_sha=git_blob_sha(source_bytes)
    if source_sha != EXPECTED_SOURCE_BLOB_SHA: raise ValueError(f"Source blob SHA changed: {source_sha}")
    source=json.loads(source_bytes); entries=source["entries"]
    if source["entry_count"] != len(entries) or len(entries) != 443: raise ValueError("Source entry count mismatch")
    source_by_id={e["id"]:e for e in entries}
    if len(source_by_id)!=len(entries): raise ValueError("Duplicate source IDs")
    if len({e["number"] for e in entries})!=100: raise ValueError("Expected 100 represented numbers")
    register=(repo_root/"docs/research/HSC_A1_ADJUDICATION_REGISTER_v1.3.0.md").read_text(encoding="utf-8")
    rows=[m.groups() for m in ROW.finditer(register)]; by_id={r[0]:r for r in rows}
    if len(rows)!=443 or len(by_id)!=443: raise ValueError(f"Register rows/unique IDs mismatch: {len(rows)}/{len(by_id)}")
    if set(by_id)!=set(source_by_id): raise ValueError("Register IDs do not match source IDs exactly")
    for entry_id,row in by_id.items():
        _,number,term,_block,curation_status,a1_status=row; src=source_by_id[entry_id]
        if number!=src["number"] or term.strip()!=src["term"]: raise ValueError(f"Source/register mismatch for {entry_id}")
        if curation_status.strip()!="RECIBIDA" or a1_status.strip()!="CERRADA_EN_ALCANCE_A1": raise ValueError(f"Non-closed A.1 row: {entry_id}")
    for block in BLOCKS:
        if not (repo_root/"docs/research"/block).is_file(): raise ValueError(f"Missing A.1 block: {block}")
    recon=(repo_root/"docs/research/HSC_A1_EXCEPTION_RECONCILIATION_v0.1.2.md").read_text(encoding="utf-8")
    for entry_id in ("69-05","72-05","77-01","94-03","96-01"):
        if entry_id not in recon: raise ValueError(f"Missing reconciled entry: {entry_id}")
    if "tragedia" not in recon.lower(): raise ValueError("Missing popular category for 96-01")
    return {"source_entries":len(entries),"unique_source_ids":len(source_by_id),"register_rows":len(rows),"closed_rows":len(rows),"open_rows":0,"missing_ids":0,"extra_ids":0,"blocks_present":len(BLOCKS),"source_git_blob_sha":source_sha}
def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--repo-root",type=Path,default=Path.cwd()); args=parser.parse_args()
    print(json.dumps(audit_a1(args.repo_root),ensure_ascii=False,sort_keys=True))
if __name__=="__main__": main()
