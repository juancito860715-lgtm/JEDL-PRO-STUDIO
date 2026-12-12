#!/usr/bin/env python3
"""Build cumulative v1.5 descriptive audits (phases 7-13) from verified v1.4."""
import argparse, collections, hashlib, json, re, unicodedata
from pathlib import Path

EXPECTED_V14_SHA256 = "e16c2c71e0d7d133a2551fb202338f2bf7476c07b7cd5b175e0b8d21e4dd74a8"
ALPHABET = "abcdefghijklmnñopqrstuvwxyz"

def norm(value):
    s = str(value or "").casefold().replace("ñ", "\uE000")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return s.replace("\uE000", "ñ").strip()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def load_json(path):
    raw = Path(path).read_bytes()
    return json.loads(raw.decode("utf-8")), raw

def get_snapshot(archive):
    snap = archive.get("source_data_snapshot")
    if not isinstance(snap, dict):
        raise SystemExit("v1.4 missing source_data_snapshot")
    entries = snap.get("dictionary_entries")
    history = snap.get("historical_occurrences_in_original_order")
    if not isinstance(entries, list) or not isinstance(history, list):
        raise SystemExit("v1.4 missing dictionary_entries or historical history")
    return entries, history

def category_records(curation):
    for key in ("categories", "category_assignments", "classifications"):
        value = curation.get(key)
        if isinstance(value, list):
            return value, key
    return [], None

def build(v14_path, curation_path, out_path):
    archive, v14_raw = load_json(v14_path)
    if sha(v14_raw) != EXPECTED_V14_SHA256:
        raise SystemExit("v1.4 artifact SHA-256 mismatch: " + sha(v14_raw))
    curation, cur_raw = load_json(curation_path)
    entries, history = get_snapshot(archive)
    if len(entries) != 443 or len(history) != 5228:
        raise SystemExit(f"Unexpected source dimensions: entries={len(entries)}, history={len(history)}")

    entry_by_id = {str(e.get("id")): e for e in entries}
    if len(entry_by_id) != len(entries):
        raise SystemExit("Duplicate dictionary entry IDs")
    categories, category_key = category_records(curation)
    category_rows = []
    for row in categories:
        if not isinstance(row, dict):
            continue
        entry_id = str(row.get("entry_id") or row.get("source_id") or "")
        category = str(row.get("category") or "").strip()
        if entry_id and category:
            category_rows.append({**row, "_entry_id": entry_id, "_category": category})

    # Phase 7: category/term crosswalk and evidence-quality audit.
    by_entry = collections.defaultdict(list)
    by_category = collections.defaultdict(set)
    statuses = collections.Counter()
    missing_evidence = []
    unknown_entry_ids = []
    for row in category_rows:
        by_entry[row["_entry_id"]].append(row)
        by_category[row["_category"]].add(row["_entry_id"])
        status = str(row.get("status") or "unspecified")
        statuses[status] += 1
        ev = row.get("evidence")
        if not isinstance(ev, dict) or not any(str(ev.get(k) or "").strip() for k in ("source_name","locator","excerpt")):
            missing_evidence.append(str(row.get("id") or row["_entry_id"]))
        if row["_entry_id"] not in entry_by_id:
            unknown_entry_ids.append(row["_entry_id"])
    category_crosswalk = []
    for cat in sorted(by_category):
        ids = sorted(by_category[cat])
        category_crosswalk.append({
            "category": cat, "entry_count": len(ids),
            "entries": [{"entry_id": eid, "number": str(entry_by_id[eid].get("number","")).zfill(2),
                         "term": entry_by_id[eid].get("term","")} for eid in ids if eid in entry_by_id]
        })
    entry_crosswalk = []
    for e in entries:
        eid = str(e.get("id"))
        rows = by_entry.get(eid, [])
        entry_crosswalk.append({"entry_id":eid,"number":str(e.get("number","")).zfill(2),
          "term":e.get("term",""),"categories":sorted({r["_category"] for r in rows}),
          "curation_record_count":len(rows),"curation_statuses":dict(sorted(collections.Counter(str(r.get("status") or "unspecified") for r in rows).items()))})
    duplicate_assignments = []
    for eid, rows in by_entry.items():
        seen = set(); dups = []
        for r in rows:
            k = (r["_category"], str(r.get("status") or ""))
            if k in seen: dups.append({"category":k[0],"status":k[1]})
            seen.add(k)
        if dups: duplicate_assignments.append({"entry_id":eid,"duplicates":dups})
    phase7 = {
      "status":"completed_descriptive_audit",
      "curation_collection":category_key,
      "curation_record_count":len(category_rows),
      "distinct_categories":len(by_category),
      "category_entry_crosswalk":category_crosswalk,
      "entry_category_crosswalk":entry_crosswalk,
      "status_counts":dict(sorted(statuses.items())),
      "duplicate_assignments":duplicate_assignments,
      "unknown_entry_ids":sorted(set(unknown_entry_ids)),
      "records_missing_evidence":missing_evidence,
      "interpretation":"Las categorías son anotaciones documentales del corpus. No equivalen automáticamente a sinonimia ni a una relación semántica validada entre términos."
    }

    # Phase 8: evidence-labelled, bipartite graph. No speculative term-to-term edges.
    nodes = []
    edges = []
    for e in entries:
        eid = str(e.get("id")); term = str(e.get("term") or "")
        enode = "entry:" + eid
        nodes.append({"id":enode,"type":"dictionary_entry","number":str(e.get("number","")).zfill(2),"label":term})
        for token in sorted({norm(t) for t in re.findall(r"[^\W_]+",term,flags=re.UNICODE) if norm(t)}):
            wnode = "word:" + token
            nodes.append({"id":wnode,"type":"word_form","label":token})
            edges.append({"source":enode,"target":wnode,"relation":"contains_word_form","evidence":"literal_tokenization_of_source_term"})
        for cat in sorted({r["_category"] for r in by_entry.get(eid,[])}):
            cnode = "category:" + cat
            nodes.append({"id":cnode,"type":"curated_category","label":cat})
            edges.append({"source":enode,"target":cnode,"relation":"classified_as","evidence":"curation.json category assignment"})
    node_map = {n["id"]:n for n in nodes}
    graph_nodes = [node_map[k] for k in sorted(node_map)]
    edges.sort(key=lambda x:(x["source"],x["target"],x["relation"]))
    phase8 = {"status":"completed_descriptive_graph",
      "graph_type":"evidence-labelled_bipartite_multilayer_graph",
      "node_count":len(graph_nodes),"edge_count":len(edges),
      "node_type_counts":dict(sorted(collections.Counter(n["type"] for n in graph_nodes).items())),
      "edge_type_counts":dict(sorted(collections.Counter(e["relation"] for e in edges).items())),
      "nodes":graph_nodes,"edges":edges,
      "prohibited_inference":"No synonym, causal, or direct semantic relation is inferred solely from shared category membership or co-occurrence."}

    # Phase 9: historical exposure rates, explicitly descriptive.
    by_num = collections.defaultdict(list)
    for e in entries: by_num[str(e.get("number","")).zfill(2)].append(e)
    word_month = collections.defaultdict(collections.Counter)
    word_year = collections.defaultdict(collections.Counter)
    month_records = collections.Counter(); year_records = collections.Counter()
    month_term_exp = collections.Counter(); year_term_exp = collections.Counter()
    for h in history:
        y=int(h["year"]); m=int(h["month_number"]); ym=f"{y:04d}-{m:02d}"
        num=str(h["number"]).zfill(2)
        month_records[ym]+=1; year_records[y]+=1
        for e in by_num.get(num,[]):
            term=str(e.get("term") or "")
            month_term_exp[ym]+=1; year_term_exp[y]+=1
            for tok in re.findall(r"[^\W_]+",term,flags=re.UNICODE):
                w=norm(tok)
                if w:
                    word_month[ym][w]+=1; word_year[y][w]+=1
    monthly_rows=[]
    for ym in sorted(month_records):
        monthly_rows.append({"year_month":ym,"record_count":month_records[ym],
          "term_exposures":month_term_exp[ym],
          "word_exposures":sum(word_month[ym].values()),
          "word_exposure_rate_per_record":round(sum(word_month[ym].values())/month_records[ym],8) if month_records[ym] else None})
    yearly_rows=[]
    for y in sorted(year_records):
        yearly_rows.append({"year":y,"record_count":year_records[y],
          "term_exposures":year_term_exp[y],"word_exposures":sum(word_year[y].values()),
          "word_exposure_rate_per_record":round(sum(word_year[y].values())/year_records[y],8) if year_records[y] else None})
    word_rows=[]
    for w in sorted({w for c in word_year.values() for w in c}):
        word_rows.append({"word":w,"total_exposures":sum(c[w] for c in word_year.values()),
          "by_year":{str(y):c[w] for y,c in sorted(word_year.items()) if c[w]},
          "by_year_month":{ym:c[w] for ym,c in sorted(word_month.items()) if c[w]}})
    phase9={"status":"completed_descriptive_temporal_audit","monthly":monthly_rows,
      "yearly":yearly_rows,"word_exposure_series":word_rows,
      "normalization":"Counts per historical record are exposure rates, not probabilities of future events.",
      "date_policy":"Only source-provided year and month values are used; no missing dates are imputed."}

    # Phase 10: letter structures and positional/transition summaries.
    words=sorted({norm(t) for e in entries for t in re.findall(r"[^\W_]+",str(e.get("term") or ""),flags=re.UNICODE) if norm(t)})
    pos=collections.Counter(); first=collections.Counter(); last=collections.Counter()
    bigrams=collections.Counter(); trigrams=collections.Counter(); repeats=collections.Counter()
    transitions=collections.Counter(); lengths=collections.Counter()
    for w in words:
        s="".join(c for c in w if c in ALPHABET)
        if not s: continue
        lengths[len(s)]+=1; first[s[0]]+=1; last[s[-1]]+=1
        for i,c in enumerate(s,1): pos[(len(s),i,c)]+=1
        for i in range(len(s)-1): bigrams[s[i:i+2]]+=1; transitions[s[i+1]]+=1
        for i in range(len(s)-2): trigrams[s[i:i+3]]+=1
        repeats["has_repeated_letter"] += int(len(set(s))<len(s))
        repeats["all_letters_unique"] += int(len(set(s))==len(s))
    phase10={"status":"completed_descriptive_letter_audit","distinct_word_forms":len(words),
      "length_distribution":[{"length":k,"word_count":v} for k,v in sorted(lengths.items())],
      "initial_letter_counts":dict(sorted(first.items())),"final_letter_counts":dict(sorted(last.items())),
      "position_by_length":[{"length":L,"position":i,"letter":c,"count":n}
        for (L,i,c),n in sorted(pos.items())],
      "most_common_bigrams":[{"sequence":k,"count":v} for k,v in bigrams.most_common(200)],
      "most_common_trigrams":[{"sequence":k,"count":v} for k,v in trigrams.most_common(200)],
      "letter_repetition_counts":dict(repeats),
      "adjacent_letter_transition_counts":dict(sorted(bigrams.items())),
      "interpretation":"Frecuencias descriptivas del vocabulario; no se etiqueta como aleatorio ni se extrapola a resultados futuros."}

    # Phase 11: corpus quality checks.
    normalized_terms=collections.defaultdict(list)
    for e in entries: normalized_terms[norm(e.get("term",""))].append(str(e.get("id")))
    duplicate_terms=[{"normalized_term":k,"entry_ids":sorted(v)} for k,v in sorted(normalized_terms.items()) if len(v)>1]
    missing_terms=[str(e.get("id")) for e in entries if not str(e.get("term") or "").strip()]
    blank_category_rows=[str(r.get("id") or r.get("_entry_id")) for r in categories if isinstance(r,dict) and not str(r.get("category") or "").strip()]
    curation_entry_ids={r["_entry_id"] for r in category_rows}
    phase11={"status":"completed_quality_audit",
      "dictionary_entry_count":len(entries),"unique_entry_ids":len(entry_by_id),
      "duplicate_entry_ids":[],"duplicate_normalized_terms":duplicate_terms,
      "empty_terms":missing_terms,"curation_entry_coverage_count":len(curation_entry_ids & set(entry_by_id)),
      "dictionary_entries_without_category_record":sorted(set(entry_by_id)-curation_entry_ids),
      "curation_records_with_unknown_entry_id":sorted(set(unknown_entry_ids)),
      "curation_rows_with_blank_category":blank_category_rows,
      "duplicate_category_assignments":duplicate_assignments,
      "curation_records_missing_evidence":missing_evidence,
      "limitations":["La presencia de evidencia textual no garantiza que la interpretación semántica sea correcta.",
        "La normalización elimina diacríticos salvo ñ; se conserva el término original para auditoría."]}

    # Phase 12: reconcile the 443-entry source dictionary with the curation manifest.
    curation_summary={"schema_version":curation.get("schema_version"),
      "collection_key":category_key,"record_count":len(category_rows),
      "unique_entry_ids":len(curation_entry_ids),"matched_dictionary_entry_ids":len(curation_entry_ids & set(entry_by_id)),
      "unmatched_entry_ids":sorted(curation_entry_ids-set(entry_by_id)),
      "dictionary_entries_without_curation":sorted(set(entry_by_id)-curation_entry_ids),
      "category_count":len(by_category),"category_names":sorted(by_category),
      "status_counts":dict(sorted(statuses.items()))}
    phase12={"status":"completed_cross_source_reconciliation",
      "dictionary":{"entry_count":len(entries),"unique_entry_ids":len(entry_by_id),"source_numbers":len({str(e.get('number')).zfill(2) for e in entries})},
      "curation":curation_summary,
      "scope_note":"La reconciliación mide cobertura e identidad de registros. No convierte automáticamente candidatos de curación en anotaciones aprobadas ni valida su significado."}

    # Phase 13: reproducibility, checksums, and reconciliation assertions.
    checks={
      "v1_4_input_sha256_matches_expected":sha(v14_raw)==EXPECTED_V14_SHA256,
      "v1_4_json_parses":True,
      "dictionary_has_443_entries":len(entries)==443,
      "dictionary_entry_ids_unique":len(entry_by_id)==443,
      "historical_records_count_is_5228":len(history)==5228,
      "curation_json_parses":True,
      "graph_edges_reference_existing_nodes":all(e["source"] in node_map and e["target"] in node_map for e in edges),
      "graph_has_no_term_to_term_semantic_edges":all(not (e["source"].startswith("word:") and e["target"].startswith("word:")) for e in edges),
      "historical_month_record_total_reconciles":sum(month_records.values())==len(history),
      "phase_7_to_12_present":True}
    passed=all(checks.values())
    result=json.loads(json.dumps(archive,ensure_ascii=False))
    result["archive_version"]="1.5.0"
    result["updated_date"]="2026-12-11"
    result["phase_7_semantic_category_audit"]=phase7
    result["phase_8_evidence_labelled_relation_graph"]=phase8
    result["phase_9_historical_temporal_evolution"]=phase9
    result["phase_10_letter_structure_deep_audit"]=phase10
    result["phase_11_corpus_quality_audit"]=phase11
    result["phase_12_dictionary_curation_reconciliation"]=phase12
    result["phase_13_reproducibility_and_integrity_audit"]={
      "status":"completed_and_validated" if passed else "completed_with_validation_failures",
      "checks":checks,"validation_passed":passed,
      "input_hashes":{"v1_4_json_sha256":sha(v14_raw),"curation_json_sha256":sha(cur_raw)},
      "method":"SHA-256 del JSON canónico del payload excluyendo el objeto integrity; el SHA-256 exacto de los bytes del archivo final se publica en manifest-v1_5.json.",
      "determinism":"Ordenación estable de nodos, aristas, categorías, vocabulario y series temporales; serialización UTF-8 con indentación fija.",
      "scope":"Análisis descriptivo lingüístico, estructural e histórico. Sin predicción, clasificación de resultados futuros ni recomendaciones de apuestas."}
    result["integrity"]={"algorithm":"SHA-256",
      "payload_sha256_excluding_integrity":None,
      "payload_hash_definition":"SHA-256 de la serialización UTF-8 canónica del objeto JSON completo sin la clave superior integrity; ensure_ascii=False, sort_keys=True, separators=(',',':')."}
    payload_for_hash={k:v for k,v in result.items() if k!="integrity"}
    canonical=json.dumps(payload_for_hash,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
    result["integrity"]["payload_sha256_excluding_integrity"]=sha(canonical)
    out_bytes=(json.dumps(result,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
    Path(out_path).parent.mkdir(parents=True,exist_ok=True)
    Path(out_path).write_bytes(out_bytes)
    manifest={"artifact":"v1_5.json","archive_version":"1.5.0",
      "input_v1_4_sha256":sha(v14_raw),"expected_v1_4_sha256":EXPECTED_V14_SHA256,
      "curation_sha256":sha(cur_raw),"output_sha256":sha(out_bytes),
      "output_byte_count":len(out_bytes),"output_unicode_character_count":len(out_bytes.decode("utf-8")),
      "payload_sha256_excluding_integrity":result["integrity"]["payload_sha256_excluding_integrity"],
      "validation_passed":passed,"checks":checks,
      "phase_statuses":{"7":phase7["status"],"8":phase8["status"],"9":phase9["status"],"10":phase10["status"],"11":phase11["status"],"12":phase12["status"],"13":result["phase_13_reproducibility_and_integrity_audit"]["status"]}}
    Path(out_path).with_name("manifest-v1_5.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(manifest,ensure_ascii=False,indent=2))
    if not passed: raise SystemExit("v1.5 validation failed")

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--v14",required=True); ap.add_argument("--curation",required=True); ap.add_argument("--output",required=True)
    args=ap.parse_args(); build(args.v14,args.curation,args.output)
