#!/usr/bin/env python3
"""Build cumulative v1.6 with conservative documentary/semantic validation."""
import argparse, collections, hashlib, json, re, unicodedata
from pathlib import Path

GENERIC = {"clasificación en lote", "clasificacion en lote", "pendiente", "sin evidencia"}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s):
    s=unicodedata.normalize("NFD",str(s).casefold())
    return re.sub(r"\\s+"," ","".join(c for c in s if unicodedata.category(c)!="Mn")).strip()

def build(v15p, curp, out):
    raw5=v15p.read_bytes(); rawc=curp.read_bytes()
    v5=json.loads(raw5); cur=json.loads(rawc)
    entries=v5["source_data_snapshot"]["dictionary_entries"]; rows=cur.get("categories",[])
    byid={e["id"]:e for e in entries}
    if len(entries)!=443 or len(byid)!=443 or len(rows)!=534:
        raise ValueError(f"Input contract failed: entries={len(entries)}, unique={len(byid)}, annotations={len(rows)}")
    cats=sorted({r.get("category","") for r in rows if r.get("category")})
    evidence=[]; generic=[]; other=[]; blank=[]; missing=[]; cc=collections.Counter()
    statuses=collections.Counter(); reviewers=collections.Counter(); dates=collections.Counter(); ec=collections.defaultdict(list)
    for r in rows:
        ev=r.get("evidence") or {}; excerpt=str(ev.get("excerpt","")).strip()
        q="generic_placeholder" if norm(excerpt) in GENERIC else ("blank_or_missing" if not excerpt else "non_generic_excerpt_unverified")
        x={"curation_id":r.get("id"),"entry_id":r.get("entry_id"),"category":r.get("category"),
           "status":r.get("status"),"reviewed_by":r.get("reviewed_by"),"reviewed_at":r.get("reviewed_at"),
           "evidence":{"source_type":ev.get("source_type"),"source_name":ev.get("source_name"),
                       "locator":ev.get("locator"),"excerpt":excerpt},
           "evidence_quality":q,"semantic_validation":"not_independently_demonstrated"}
        evidence.append(x)
        (generic if q=="generic_placeholder" else other if q=="non_generic_excerpt_unverified" else blank).append(x)
        if not ev.get("source_type") or not ev.get("source_name") or not ev.get("locator"): missing.append(r.get("id"))
        cc[r.get("category","")]+=1; statuses[r.get("status","")]+=1
        reviewers[r.get("reviewed_by","(missing)")]+=1; dates[r.get("reviewed_at","(missing)")]+=1
        if r.get("entry_id") in byid: ec[r["entry_id"]].append(r.get("category"))
    multi=[]
    for eid, cs in sorted(ec.items()):
        u=sorted(set(cs))
        if len(u)>1:
            e=byid[eid]; multi.append({"entry_id":eid,"number":e["number"],"term":e["term"],"categories":u,
                                      "annotation_count":len(cs),"interpretation":"requires_sense_vs_facet_review"})
    tg=collections.defaultdict(list)
    for e in entries: tg[norm(e.get("term",""))].append(e)
    repeated=[{"normalized_term":k,"entries":[{"entry_id":e["id"],"number":e["number"],"term":e["term"]} for e in g],
               "disposition":"preserve_distinct_source_entries_pending_context_review"}
              for k,g in sorted(tg.items()) if k and len(g)>1]
    mw=[]
    for e in entries:
        t=str(e.get("term","")).strip()
        if re.search(r"\\s",t):
            mw.append({"entry_id":e["id"],"number":e["number"],"term":t,
                       "contains_conjunction":bool(re.search(r"\\b(y|e|o|u)\\b",norm(t))),
                       "review_status":"needs_phrase_boundary_and_compositionality_review"})
    catalog=[{"category":c,"annotation_count":cc[c],"definition":None,"inclusion_criteria":None,
              "exclusion_criteria":None,"positive_examples":[],"negative_examples":[],
              "catalog_status":"definition_not_present_in_source"} for c in cats]
    v6=json.loads(json.dumps(v5,ensure_ascii=False)); v6["archive_version"]="1.6.0"; v6["updated_date"]="2026-12-11"
    v6["phase_14_semantic_documentary_validation"]={
      "status":"completed_conservative_audit_with_validation_gaps_open",
      "purpose":"Separar integridad documental, calidad de evidencia, clasificación curatorial y relaciones semánticas demostradas.",
      "input_provenance":{"v1_5_sha256":sha(raw5),"curation_json_sha256":sha(rawc),
                          "v1_5_archive_version":v5.get("archive_version"),"curation_schema_version":cur.get("schema_version")},
      "annotation_evidence_audit":{"record_count":len(rows),"generic_placeholder_count":len(generic),
        "non_generic_excerpt_unverified_count":len(other),"blank_or_missing_excerpt_count":len(blank),
        "missing_source_metadata_record_ids":sorted(missing),"reviewer_counts":dict(sorted(reviewers.items())),
        "review_date_counts":dict(sorted(dates.items())),"status_counts":dict(sorted(statuses.items())),
        "category_counts":dict(sorted(cc.items())),"records":evidence,
        "interpretation":"La presencia de excerpt/source_name/locator no demuestra que la fuente sea independiente, verificable o suficiente. Los excerpt no genéricos quedan sin validar hasta comprobar su fuente primaria."},
      "category_taxonomy_audit":{"category_count":len(cats),"categories":catalog,
        "finding":"La fuente aporta nombres y asignaciones, pero no definiciones operativas, criterios de inclusión/exclusión ni ejemplos contrastivos.",
        "next_requirement":"Definir cada categoría con límites explícitos y ejemplos positivos/negativos."},
      "multi_category_entry_audit":{"entry_count":len(multi),"extra_assignments":sum(x["annotation_count"]-1 for x in multi),
        "entries":multi,"interpretation":"La asignación múltiple puede representar facetas, polisemia o ambigüedad; no se decide cuál sin contexto y criterios de sentido."},
      "repeated_lexical_form_audit":{"group_count":len(repeated),"groups":repeated,
        "interpretation":"La identidad ortográfica normalizada no basta para declarar duplicados semánticos ni errores de fuente."},
      "multiword_expression_audit":{"entry_count":len(mw),"entries":mw,
        "conjunction_entry_count":sum(x["contains_conjunction"] for x in mw),
        "interpretation":"La tokenización por espacios no prueba que cada componente tenga significado independiente en la entrada compuesta."},
      "relation_evidence_register":{"documentary_relation_types":[
        {"relation":"entry_assigned_category","status":"documented_curatorial_assignment","semantic_claim":False},
        {"relation":"entry_contains_token","status":"literal_tokenization","semantic_claim":False}],
        "direct_semantic_relations_demonstrated":0,"candidate_semantic_relations":[],
        "rule":"No inferir sinonimia, hiperonimia, causalidad, asociación conceptual ni equivalencia a partir de categoría compartida, repetición léxica o coocurrencia documental."},
      "independent_review_audit":{"independent_second_reviewer_present":len([k for k in reviewers if k!="(missing)"])>1,
        "reviewer_count":len([k for k in reviewers if k!="(missing)"]),"inter_annotator_agreement":None,
        "status":"not_measurable_without_independent_blind_review",
        "required_protocol":["doble anotación independiente","mismas definiciones operativas","adjudicación de desacuerdos",
                             "reporte de acuerdo por categoría y por entrada"]},
      "historical_data_scope":{"record_count":v5.get("dataset_audit",{}).get("historical",{}).get("number_appearances"),
        "latest_source_date":"2026-04-25",
        "word_exposure_warning":"Las exposiciones de palabras se derivan al cruzar cada registro numérico con entradas del diccionario; no son apariciones de palabras observadas en textos ni evidencia semántica independiente."},
      "decision":{"further_research_required":True,"priority":[
        "Verificar las 503 evidencias genéricas contra fuentes primarias y registrar citas/localizadores verificables.",
        "Comprobar las 31 evidencias no genéricas: excerpt literal, fuente, fecha, contexto y suficiencia.",
        "Crear definiciones operativas para las 14 categorías.",
        "Resolver las entradas multicategoriales distinguiendo sentido, faceta y ambigüedad.",
        "Revisar los términos repetidos y las expresiones multipalabra sin borrar entradas originales.",
        "Ejecutar doble anotación independiente y adjudicación antes de calcular acuerdo."],
        "not_claimed":["validación semántica independiente","sinonimia demostrada","acuerdo entre anotadores","causalidad","predicción"]},
      "validation":{"dictionary_entries":len(entries),"unique_dictionary_entry_ids":len(byid),"curation_records":len(rows),
        "unique_categories":len(cats),"all_curation_entry_ids_match_dictionary":all(r.get("entry_id") in byid for r in rows),
        "evidence_counts_reconcile":len(generic)+len(other)+len(blank)==len(rows),"multi_category_entries":len(multi),
        "repeated_normalized_term_groups":len(repeated),"multiword_entries":len(mw),
        "passed":len(entries)==443 and len(rows)==534 and len(byid)==443 and all(r.get("entry_id") in byid for r in rows)
                 and len(generic)+len(other)+len(blank)==len(rows)}}}
    v6.pop("integrity",None)
    payload=(json.dumps(v6,ensure_ascii=False,indent=2)+"\\n").encode()
    ph=sha(payload)
    v6["integrity"]={"algorithm":"SHA-256","payload_sha256_excluding_integrity":ph,
      "payload_hash_definition":"SHA-256 del payload v1_6 sin clave integrity, UTF-8, indentación de dos espacios y salto final."}
    final=(json.dumps(v6,ensure_ascii=False,indent=2)+"\\n").encode(); fh=sha(final)
    out.mkdir(parents=True,exist_ok=True); (out/"v1_6.json").write_bytes(final)
    manifest={"artifact":"v1_6.json","version":"1.6.0","algorithm":"SHA-256","file_size_bytes":len(final),
      "file_sha256":fh,"payload_sha256_excluding_integrity":ph,
      "inputs":{"v1_5.json_sha256":sha(raw5),"curation.json_sha256":sha(rawc)},
      "validation_passed":v6["phase_14_semantic_documentary_validation"]["validation"]["passed"],
      "phase_14_counts":{"curation_records":len(rows),"generic_placeholder_evidence":len(generic),
        "non_generic_excerpt_unverified":len(other),"multi_category_entries":len(multi),
        "repeated_normalized_term_groups":len(repeated),"multiword_entries":len(mw)}}
    (out/"manifest-v1_6.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
    check=json.loads((out/"v1_6.json").read_text(encoding="utf-8")); stored=check.pop("integrity")
    if sha((json.dumps(check,ensure_ascii=False,indent=2)+"\\n").encode())!=stored["payload_sha256_excluding_integrity"] or sha((out/"v1_6.json").read_bytes())!=fh:
        raise RuntimeError("SHA-256 verification failed")
    print(json.dumps({"manifest":manifest,"validation":v6["phase_14_semantic_documentary_validation"]["validation"]},ensure_ascii=False,indent=2))

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--v15",type=Path,required=True); p.add_argument("--curation",type=Path,required=True); p.add_argument("--out",type=Path,required=True)
    a=p.parse_args(); build(a.v15,a.curation,a.out)
