#!/usr/bin/env python3
"""Source-level WordNet 3.0 / OMW Spanish audit. Does not edit curation.json."""
import argparse, collections, hashlib, json, re, unicodedata
from pathlib import Path
import nltk
from nltk.corpus import wordnet as wn

SYNSET_RE=re.compile(r"\b([a-z0-9_'-]+\.[nvars]\.\d{2})\b",re.I)
REL_RE=re.compile(r"WordNet:\s*([A-Za-z]+)\s*\(([^)]+)\)")
METHODS={"Hypernym":"hypernyms","PartHolonym":"part_holonyms","MemberHolonym":"member_holonyms","SubstanceHolonym":"substance_holonyms","PartMeronym":"part_meronyms","MemberMeronym":"member_meronyms","SubstanceMeronym":"substance_meronyms"}
SOURCES={"wordnet_format":"https://wordnet.princeton.edu/documentation/wndb5wn","wordnet_license":"https://wordnet.princeton.edu/license-and-commercial-use","omw_data":"https://omwn.org/omw1.html","nltk_api":"https://www.nltk.org/api/nltk.corpus.reader.wordnet.html"}

def norm(s):
 s=unicodedata.normalize("NFD",str(s).replace("_"," ").replace("-"," ").casefold())
 return re.sub(r"\s+"," ","".join(c for c in s if unicodedata.category(c)!="Mn")).strip()
def sha(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1048576),b""): h.update(b)
 return h.hexdigest()
def parse_names(s): return SYNSET_RE.findall(str(s or ""))
def lemmas(s): return sorted(set(s.lemma_names(lang="spa")))
def hits(term,vals): return [v for v in vals if norm(v)==norm(term)]
def resolve(name,cache,fail):
 if name not in cache:
  try: cache[name]=wn.synset(name)
  except Exception as e: cache[name]=None; fail[name]=f"{type(e).__name__}: {e}"
 return cache[name]

def audit_synonyms(rows,cache,fail):
 out=[]; counts=collections.Counter()
 for row in rows:
  loc=(row.get("evidence") or {}).get("locator",""); names=parse_names(loc)
  terms=[row.get("canonical","")]+list(row.get("variants") or [])
  supports=collections.defaultdict(list); canonical_syn=[]; synrows=[]
  for name in names:
   syn=resolve(name,cache,fail)
   if syn is None: synrows.append({"synset":name,"status":"unresolved"}); continue
   es=lemmas(syn); ch=hits(terms[0],es)
   if ch: canonical_syn.append(name)
   for term in terms:
    h=hits(term,es)
    if h: supports[term].append({"synset":name,"matched_lemmas":h})
   synrows.append({"synset":name,"definition_en":syn.definition(),"english_lemmas":syn.lemma_names(),"spanish_lemmas_omw":es,"canonical_matches":ch})
  termrows=[]
  for term in terms:
   sup=supports[term]; same=[x for x in sup if x["synset"] in canonical_syn]
   status="same_synset_lemma_confirmed" if same else "found_only_in_other_referenced_synset" if sup else "not_found_in_referenced_synsets"
   counts[status]+=1; termrows.append({"term":term,"status":status,"matched_synsets":sup,"matched_in_canonical_synset":same})
  if not names: group="invalid_or_missing_synset_locator"
  elif not canonical_syn: group="canonical_not_found_in_referenced_synsets"
  elif any(t["status"]=="not_found_in_referenced_synsets" for t in termrows): group="one_or_more_terms_not_found"
  elif any(x.get("status")=="unresolved" for x in synrows): group="partial_synset_locator_resolution"
  elif any(t["status"]=="found_only_in_other_referenced_synset" for t in termrows): group="terms_span_multiple_senses_not_all_synonymous"
  else: group="all_terms_share_at_least_one_referenced_synset"
  counts["groups:"+group]+=1
  out.append({"id":row.get("id"),"canonical":terms[0],"variants":terms[1:],"locator":loc,"referenced_synset_names":names,"group_status":group,"terms":termrows,"synsets":synrows,"unresolved_synsets":[x["synset"] for x in synrows if x.get("status")=="unresolved"],"adjudication":"source_match_only_not_cultural_relevance_or_human_approval"})
 return out,dict(sorted(counts.items()))

def audit_relations(rows,cache,fail):
 out=[]; counts=collections.Counter(); types=collections.Counter()
 for row in rows:
  loc=(row.get("evidence") or {}).get("locator",""); m=REL_RE.search(loc)
  typ=m.group(1) if m else "unknown"; name=m.group(2).strip() if m else ""
  types[typ]+=1; src=resolve(name,cache,fail) if name else None
  base={"id":row.get("id"),"subject_term":row.get("subject_term"),"object_term":row.get("object_term"),"predicate":row.get("predicate"),"locator":loc,"synset":name,"wordnet_relation_type":typ}
  if src is None:
   out.append({**base,"adjudication_status":"source_synset_unresolved"}); counts["source_synset_unresolved"]+=1; continue
  srclem=lemmas(src); sh=hits(row.get("subject_term",""),srclem)
  method=METHODS.get(typ); targets=getattr(src,method)() if method else []
  object_matches=[]
  for target in targets:
   th=hits(row.get("object_term",""),lemmas(target))
   if th: object_matches.append({"target_synset":target.name(),"definition_en":target.definition(),"matched_lemmas":th})
  edge=bool(sh and object_matches)
  if typ=="Hypernym": expected="narrower_than"; direction={"subject_term":row.get("subject_term"),"predicate":"narrower_than","object_term":row.get("object_term")}
  elif typ.endswith("Holonym"): expected="part_of"; direction={"subject_term":row.get("subject_term"),"predicate":"part_of","object_term":row.get("object_term")}
  elif typ.endswith("Meronym"): expected="part_of"; direction={"subject_term":row.get("object_term"),"predicate":"part_of","object_term":row.get("subject_term")}
  else: expected=None; direction=None
  pok=row.get("predicate")==expected
  if not sh: status="subject_term_not_in_source_synset"
  elif not object_matches: status="object_term_not_found_in_direct_related_synsets"
  elif not pok: status="predicate_does_not_match_wordnet_relation_type"
  elif typ.endswith("Meronym"): status="confirmed_source_edge_but_stored_direction_reversed"
  else: status="source_edge_and_stored_direction_confirmed"
  counts[status]+=1
  out.append({**base,"source_definition_en":src.definition(),"source_spanish_lemmas_omw":srclem,"subject_term_matches":sh,"direct_related_synset_count":len(targets),"object_term_matches_in_direct_related_synsets":object_matches,"predicate_expected_from_relation_type":expected,"predicate_matches_expected":pok,"suggested_direction":direction,"source_edge_verified":edge,"adjudication_status":status,"note":"Direct WordNet edge and OMW lemma check; cultural sense still requires human adjudication."})
 return out,dict(sorted(counts.items())),dict(sorted(types.items()))

def main():
 p=argparse.ArgumentParser(); p.add_argument("--curation",type=Path,required=True); p.add_argument("--out",type=Path,required=True); a=p.parse_args()
 data=json.loads(a.curation.read_text(encoding="utf-8"))
 if not wn.synsets("fan"): raise RuntimeError("WordNet corpus unavailable")
 if not wn.synset("fan.n.01").lemma_names(lang="spa"): raise RuntimeError("OMW Spanish data unavailable (spa)")
 cache,fail={},{}
 syn,sc=audit_synonyms(data.get("synonym_groups",[]),cache,fail)
 rel,rc,rt=audit_relations(data.get("relations",[]),cache,fail)
 report={"schema_version":"1.0.0","audit_name":"WordNet 3.0 / OMW Spanish source-level adjudication",
 "source_data":{"wordnet_release":"Princeton WordNet 3.0","omw_distribution":"NLTK corpus omw-1.4; language code spa","nltk_version":nltk.__version__,"source_urls":SOURCES,"license_note":"WordNet 3.0 license must accompany redistributed WordNet-derived data; OMW component licenses vary by contributing wordnet. This report records provenance and does not relicense source data."},
 "input":{"curation_path":str(a.curation),"curation_sha256":sha(a.curation),"synonym_group_count":len(syn),"relation_count":len(rel)},
 "synonym_adjudication":{"group_count":len(syn),"term_status_counts":sc,"groups":syn},
 "relation_adjudication":{"relation_count":len(rel),"relation_type_counts":rt,"adjudication_status_counts":rc,"relations":rel},
 "unresolved_synset_names":fail,
 "technical_validation":{"all_synonym_locators_resolved":not any(g["group_status"]=="invalid_or_missing_synset_locator" or any(x.get("status")=="unresolved" for x in g["synsets"]) for g in syn),
 "all_relation_source_synsets_resolved":not any(x["adjudication_status"]=="source_synset_unresolved" for x in rel),"curation_modified":False,"semantic_validation_complete":False,"reason":"Source-level checks do not establish the intended cultural sense; independent human adjudication remains necessary."}}
 out=a.out; out.mkdir(parents=True,exist_ok=True)
 (out/"wordnet-source-adjudication.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 lines=["# WordNet / OMW — cotejo de fuente y adjudicación","",f"- SHA-256 de curation.json: {report['input']['curation_sha256']}",f"- Grupos de sinónimos: {len(syn)}",f"- Relaciones: {len(rel)}","- Fuentes: Princeton WordNet 3.0 y NLTK omw-1.4 (spa).","","## Grupos de sinónimos","","Estados por término: "+json.dumps(sc,ensure_ascii=False,sort_keys=True),"","## Relaciones","","Tipos: "+json.dumps(rt,ensure_ascii=False,sort_keys=True),"","Estados: "+json.dumps(rc,ensure_ascii=False,sort_keys=True),"","## Límites","","- Una coincidencia léxica confirma la presencia de una forma en OMW, no el sentido cultural pretendido.","- Una arista directa confirma la estructura de WordNet, no su pertinencia al diccionario cultural.","- Los casos no encontrados, no directos o no resueltos requieren revisión.","- No se modifica curation.json; las orientaciones sugeridas solo aparecen en el informe.","- No se declara completa la validación semántica ni se sustituye la revisión humana independiente.","","## Fuentes",""]
 unresolved_groups=[g for g in syn if g["unresolved_synsets"]]
 lines += ["## Localizadores de synset no resueltos",""]
 for g in unresolved_groups: lines.append(f"- {g['id']} ({g['canonical']}): "+", ".join(g["unresolved_synsets"]))
 lines += ["","## Fuentes",""]
 lines += [f"- {k}: {v}" for k,v in SOURCES.items()]
 (out/"WORDNET-OMW-SOURCE-ADJUDICATION.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
 print(json.dumps({"synonym_groups":len(syn),"synonym_term_status_counts":sc,"relations":len(rel),"relation_types":rt,"relation_status_counts":rc,"unresolved_synset_count":len(fail)},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
