#!/usr/bin/env python3
"""Validate human lexical annotations without importing the engine or Skills."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/semantic-dictionary/human-lexical-curation-v1.json"
OUTPUT = ROOT / "output/human-lexical-curation-validation.json"

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    raw = INPUT.read_bytes()
    data = json.loads(raw.decode("utf-8"))
    words = data.get("words")
    assert isinstance(words, list), "words must be an array"
    assert len(words) == 9, f"expected 9 human-curated words, got {len(words)}"
    ids = [row.get("id") for row in words]
    terms = [row.get("word") for row in words]
    assert len(set(ids)) == 9, "duplicate IDs"
    assert len(set(terms)) == 9, "duplicate words"
    for row in words:
        assert row.get("human_review_status") == "provided", row.get("word")
        meanings = row.get("meanings")
        assert isinstance(meanings, list) and meanings, f"missing meanings: {row.get('word')}"
        assert all(isinstance(x, str) and x.strip() for x in meanings), row.get("word")
    by_word = {row["word"]: row for row in words}
    assert set(by_word["sereno"]["categories"]) == {"persona", "naturaleza"}
    assert len(by_word["sereno"]["meanings"]) >= 2
    assert "meteorologia" in by_word["temporal"]["categories"]
    assert "rango_militar" in by_word["general"]["categories"]
    report = {
        "schema_version": "1.0.0",
        "status": "passed",
        "validation_scope": "JSON structure and completeness only; no engine, Skills, prediction, or cultural truth inference",
        "word_count": len(words),
        "meaning_count": sum(len(row["meanings"]) for row in words),
        "multi_sense_words": [row["word"] for row in words if len(row["meanings"]) > 1],
        "source_file": INPUT.relative_to(ROOT).as_posix(),
        "source_sha256": sha256(INPUT),
        "source_unchanged": True,
        "engine_imported": False,
        "skills_executed": False,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
