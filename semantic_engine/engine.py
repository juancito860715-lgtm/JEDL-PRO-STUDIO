from __future__ import annotations
from collections import Counter, defaultdict, deque
from datetime import date
from pathlib import Path
import re, unicodedata

def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", str(text))
    text = "".join(c for c in text if not unicodedata.combining(c)).casefold()
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", text)).strip()

class SemanticEngine:
    """12-skill deterministic semantic engine; source terms are never split by commas."""
    def __init__(self, entries: list[dict], synonyms: dict | None = None, observations_path: str | Path | None = None, curated_relations: list[dict] | None = None, curated_synonym_terms: list[str] | None = None):
        self.observations_path = Path(observations_path) if observations_path is not None else None
        self.curated_relations = list(curated_relations or [])
        self.curated_synonym_terms = {normalize(term) for term in (curated_synonym_terms or []) if normalize(term)}
        self.entries = []
        for row in entries:
            n = str(row["number"]).strip().zfill(2)
            if not n.isdigit() or not 0 <= int(n) <= 99: raise ValueError(f"invalid number {n}")
            term = str(row["term"]).strip()
            if not term: raise ValueError("empty term")
            self.entries.append({**row, "number":n, "term":term, "normalized":normalize(term), "category":str(row.get("category") or "").strip()})
        self.synonyms = {}
        for canonical, variants in (synonyms or {}).items():
            key=normalize(canonical)
            for term in [canonical,*variants]:
                norm=normalize(term)
                if norm in self.synonyms and self.synonyms[norm]!=key: raise ValueError(f"ambiguous synonym: {term}")
                self.synonyms[norm]=key
        self.by_number=defaultdict(list); self.by_term=defaultdict(list)
        for e in self.entries:
            self.by_number[e["number"]].append(e); self.by_term[e["normalized"]].append(e)
        self.relations=self._relations()
        self.graph={f"{i:02d}":set() for i in range(100)}
        for edge in self.relations:
            a,b=edge["numbers"]; self.graph[a].add(b); self.graph[b].add(a)
        self.observations = self._load_observations() if self.observations_path else []

    def _load_observations(self) -> list[dict]:
        if self.observations_path is None or not self.observations_path.exists():
            return []
        import json
        try:
            data = json.loads(self.observations_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError("cannot read observations store") from exc
        if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("observations"), list):
            raise ValueError("invalid observations store contract")
        records = []
        for item in data["observations"]:
            if not isinstance(item, dict) or set(item) != {"date", "number", "note"}:
                raise ValueError("invalid observation record")
            observed_on, number, note = item["date"], item["number"], item["note"]
            if not isinstance(observed_on, str) or date.fromisoformat(observed_on).isoformat() != observed_on:
                raise ValueError("observation date must use YYYY-MM-DD")
            if not isinstance(number, str) or len(number) != 2 or not number.isdigit() or not 0 <= int(number) <= 99:
                raise ValueError("observation number must use 00-99")
            if not isinstance(note, str):
                raise ValueError("observation note must be text")
            records.append({"date": observed_on, "number": number, "note": note})
        return sorted(records, key=lambda x: (x["date"], x["number"]))

    def _save_observations(self, observations: list[dict]) -> None:
        if self.observations_path is None:
            return
        import json
        self.observations_path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.observations_path.with_name(self.observations_path.name + ".tmp")
        payload = {"schema_version": 1, "observations": observations}
        try:
            temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            temporary.replace(self.observations_path)
        finally:
            if temporary.exists():
                temporary.unlink()

    @classmethod
    def from_json(cls, path: str | Path, synonyms: dict | None = None, observations_path: str | Path | None = None, curation_path: str | Path | None = None):
        import json
        data=json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(data,dict) or not isinstance(data.get("entries"),list): raise ValueError("invalid semantic dictionary JSON contract")
        if data.get("entry_count") != len(data["entries"]): raise ValueError("entry_count does not match entries")
        entries = [dict(row) for row in data["entries"]]
        merged_synonyms = {key: list(values) for key, values in (synonyms or {}).items()}
        curated_relations = []
        curated_synonym_terms = []
        if curation_path is not None:
            curation = json.loads(Path(curation_path).read_text(encoding="utf-8"))
            from .curation import audit_curation, is_automatic_reference_candidate
            audit_curation(data, curation)
            categories_by_entry = {}
            for record in curation["categories"]:
                categories_by_entry.setdefault(record["entry_id"], []).append(record["category"])
            for row in entries:
                row["curated_categories"] = categories_by_entry.get(row.get("id"), [])
            for group in curation["synonym_groups"]:
                if is_automatic_reference_candidate(group):
                    continue
                merged_synonyms.setdefault(group["canonical"], []).extend(group["variants"])
                curated_synonym_terms.extend([group["canonical"], *group["variants"]])
            curated_relations = [
                record for record in curation["relations"]
                if not is_automatic_reference_candidate(record)
            ]
        return cls(entries, merged_synonyms, observations_path, curated_relations, curated_synonym_terms)

    @classmethod
    def from_excel(cls, path: str | Path, synonyms: dict | None = None, observations_path: str | Path | None = None):
        try: from openpyxl import load_workbook
        except ImportError as exc: raise RuntimeError("Install openpyxl==3.1.5") from exc
        wb=load_workbook(path,read_only=True,data_only=True)
        if "SIGNIFICADOS" not in wb.sheetnames: raise ValueError("worksheet SIGNIFICADOS missing")
        rows=[]
        for r in wb["SIGNIFICADOS"].iter_rows(values_only=True):
            if len(r)>=4 and r[1] is not None and r[2] is not None and r[3] is not None and str(r[1]).strip().isdigit():
                rows.append({"number":r[1],"id":str(r[2]),"term":str(r[3]),"category":r[5] if len(r)>5 else "", "relation_notes":r[6] if len(r)>6 else "", "notes":r[7] if len(r)>7 else ""})
        wb.close()
        return cls(rows,synonyms,observations_path)

    # Skill 1: dictionary
    def meanings(self, number: str) -> list[dict]:
        n=str(number).strip().zfill(2)
        if not n.isdigit() or not 0<=int(n)<=99: raise ValueError("number must be 00-99")
        return list(self.by_number[n])

    # Skill 2: extraction — workbook entries are preserved as complete source units
    def extract(self) -> list[dict]: return list(self.entries)

    # Skill 3: normalization
    def normalize_term(self, term: str) -> str: return normalize(term)

    # Skill 4: curated synonyms only
    def canonical_synonym(self, term: str) -> str | None: return self.synonyms.get(normalize(term))

    # Skill 5: exact polysemy
    def polysemy(self) -> dict[str,list[str]]:
        return {term:sorted({e["number"] for e in rows}) for term,rows in sorted(self.by_term.items()) if len({e["number"] for e in rows})>1}

    # Skill 6: curated classification only
    def classifications(self) -> dict[str,list[str]]:
        out=defaultdict(set)
        for e in self.entries:
            if e["category"]: out[e["category"]].add(e["number"])
            for category in e.get("curated_categories", []):
                if category: out[category].add(e["number"])
        return {k:sorted(v) for k,v in sorted(out.items())}

    # Skill 7: evidence-labelled relations
    def _relations(self) -> list[dict]:
        edges={}
        def add(a,b,term,kind):
            if a==b:return
            pair=sorted((a,b)); edges[(pair[0],pair[1],term,kind)]={"numbers":pair,"term":term,"type":kind,"evidence":term}
        for term,nums in self.polysemy().items():
            for i,a in enumerate(nums):
                for b in nums[i+1:]:add(a,b,term,"exact_match")
        for e in self.entries:
            key=self.canonical_synonym(e["term"])
            if key:
                for other in self.entries:
                    if other["number"]!=e["number"] and self.canonical_synonym(other["term"])==key:
                        add(e["number"],other["number"],key,"curated_synonym")
        by_id = {entry.get("id"): entry for entry in self.entries if entry.get("id")}
        for record in self.curated_relations:
            subject = by_id[record["subject_entry_id"]]
            object_entry = by_id[record["object_entry_id"]]
            numbers = sorted((subject["number"], object_entry["number"]))
            evidence = record["evidence"]
            key = ("curated", record["subject_entry_id"], record["predicate"], record["object_entry_id"])
            edges[key] = {
                "numbers": numbers,
                "term": f'{subject["term"]} {record["predicate"]} {object_entry["term"]}',
                "type": record["predicate"],
                "evidence": evidence["excerpt"],
                "source": "curated",
                "entry_ids": [record["subject_entry_id"], record["object_entry_id"]],
                "directed": True,
                "provenance": {
                    "source_name": evidence["source_name"],
                    "locator": evidence["locator"],
                    "reviewed_by": record["reviewed_by"],
                    "reviewed_at": record["reviewed_at"],
                },
            }
        return [edges[k] for k in sorted(edges)]

    # Skill 8: graph
    def neighbors(self, number: str) -> list[str]:
        n=str(number).zfill(2)
        if n not in self.graph: raise ValueError("number must be 00-99")
        return sorted(self.graph[n])

    def connected_component(self, number: str) -> list[str]:
        start=str(number).zfill(2)
        if start not in self.graph: raise ValueError("number must be 00-99")
        seen={start}; q=deque([start])
        while q:
            for nxt in self.graph[q.popleft()]:
                if nxt not in seen: seen.add(nxt); q.append(nxt)
        return sorted(seen)

    # Skill 9: literal phrase context
    def analyze_context(self, phrase: str) -> list[dict]:
        text=f" {normalize(phrase)} "
        return [{"number":e["number"],"id":e.get("id",""),"term":e["term"]} for e in self.entries if e["normalized"] and f" {e['normalized']} " in text]

    # Skill 10: dated observations, not prediction
    def add_observation(self, observed_on: str, number: str, note: str) -> None:
        parsed_date = date.fromisoformat(observed_on)
        if parsed_date.isoformat() != observed_on:
            raise ValueError("date must use YYYY-MM-DD")
        n = str(number).strip().zfill(2)
        if not n.isdigit() or len(n) != 2 or n not in self.graph:
            raise ValueError("number must be 00-99")
        record = {"date": observed_on, "number": n, "note": str(note)}
        updated = sorted([*self.observations, record], key=lambda x: (x["date"], x["number"]))
        self._save_observations(updated)
        self.observations = updated

    def observations_between(self, start: str, end: str) -> list[dict]:
        a,b=date.fromisoformat(start),date.fromisoformat(end)
        if b<a: raise ValueError("end before start")
        return [x.copy() for x in self.observations if a<=date.fromisoformat(x["date"])<=b]

    # Skill 11: descriptive narrative
    def narrative(self, number: str) -> str:
        n=str(number).zfill(2); terms=[e["term"] for e in self.meanings(n)]
        return f"El número {n} tiene estos significados registrados: "+", ".join(terms)+"." if terms else f"No hay significados registrados para {n}."

    # Skill 12: audit
    def audit(self) -> dict:
        nums={e["number"] for e in self.entries}; ids=[e.get("id","") for e in self.entries]
        return {"entry_count":len(self.entries),"number_count":len(nums),"missing_numbers":[f"{i:02d}" for i in range(100) if f"{i:02d}" not in nums],"duplicate_ids":sorted(k for k,v in Counter(ids).items() if k and v>1),"empty_categories":sum(not e["category"] and not e.get("curated_categories") for e in self.entries),"curated_category_assignments":sum(len(e.get("curated_categories", [])) for e in self.entries),"curated_synonym_terms":len(self.curated_synonym_terms),"curated_relations":len(self.curated_relations),"unique_normalized_terms":len(self.by_term),"polysemy_groups":len(self.polysemy())}

    def report(self) -> dict:
        return {"audit":self.audit(),"polysemy":self.polysemy(),"classifications":self.classifications(),"relations":self.relations,"graph":{"nodes":100,"edges":len(self.relations)},"sample_04":{"meanings":[e["term"] for e in self.meanings("04")],"neighbors":self.neighbors("04"),"narrative":self.narrative("04")}}
