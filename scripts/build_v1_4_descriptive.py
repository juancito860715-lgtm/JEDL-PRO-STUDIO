#!/usr/bin/env python3
"""Deterministic descriptive v1.4 audit; no forecasting or candidate ranking."""
import argparse, hashlib, json, re, unicodedata
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

EXPECTED_V13_SHA256 = "af9d612c6142091cbe3c90bc536b851fd1176beafaaf722ed107a296eac8d3ab"
ALPHABET = "abcdefghijklmnñopqrstuvwxyz"

def norm(s):
    s=str(s).casefold().replace("ñ","\uE000")
    s="".join(c for c in unicodedata.normalize("NFD",s) if unicodedata.category(c)!="Mn")
    return s.replace("\uE000","ñ")

def letters(s):
    return "".join(c for c in norm(s) if c in ALPHABET)

def signature(s):
    seen={}; out=[]
    for c in s:
        if c not in seen: seen[c]=chr(65+len(seen))
        out.append(seen[c])
    return "".join(out)

def ngrams(s,n):
    return sorted({s[i:i+n] for i in range(max(0,len(s)-n+1))})

def lev2(a,b):
    if abs(len(a)-len(b))>2:return None
    if len(a)>len(b):a,b=b,a
    prev=list(range(len(a)+1))
    for i,cb in enumerate(b,1):
        cur=[i]; rowmin=i
        for j,ca in enumerate(a,1):
            v=min(cur[-1]+1,prev[j]+1,prev[j-1]+(ca!=cb))
            cur.append(v); rowmin=min(rowmin,v)
        if rowmin>2:return None
        prev=cur
    return prev[-1] if prev[-1]<=2 else None

def pos_dist(strings):
    counts=Counter(); den=Counter()
    for s in strings:
        for i,c in enumerate(s,1): counts[(len(s),i,c)]+=1; den[(len(s),i)]+=1
    return [{"length":L,"position_1based":i,"letter":c,"count":n,
             "position_denominator":den[(L,i)],"share":round(n/den[(L,i)],8)}
            for (L,i,c),n in sorted(counts.items())]

def build(src_path,out_path):
    raw=Path(src_path).read_bytes()
    source_sha=hashlib.sha256(raw).hexdigest()
    if source_sha!=EXPECTED_V13_SHA256: raise SystemExit(f"v1.3 SHA-256 mismatch: {source_sha}")
    v13=json.loads(raw.decode("utf-8")); snap=v13["source_data_snapshot"]
    entries=snap["dictionary_entries"]; history=snap["historical_occurrences_in_original_order"]
    if len(entries)!=443 or len(history)!=5228: raise SystemExit("Unexpected v1.3 source dimensions")
    by_num=defaultdict(list); term={}; word=defaultdict(lambda:{"original_forms":set(),"entry_ids":set(),"numbers":Counter(),"token_count":0})
    term_words={}
    for e in entries:
        num=str(e["number"]).zfill(2); original=str(e["term"]).strip(); n=norm(original); s=letters(original)
        if not n: raise SystemExit(f"Empty term: {e.get('id')}")
        by_num[num].append(e); term[e["id"]]={"id":e["id"],"number":num,"original":original,"normalized":n,"letters":s,"letter_length":len(s)}
        toks=[norm(t) for t in original.split() if norm(t)]; term_words[e["id"]]=toks
        for tok,orig in zip(toks,original.split()):
            x=word[tok]; x["original_forms"].add(orig); x["entry_ids"].add(e["id"]); x["numbers"][num]+=1; x["token_count"]+=1
    distinct_terms=sorted({x["normalized"] for x in term.values()}); forms=sorted(word); wletters={w:letters(w) for w in forms}
    profiles=[]
    for num in [f"{i:02d}" for i in range(100)]:
        es=by_num.get(num,[]); toks=[norm(t) for e in es for t in str(e["term"]).split() if norm(t)]
        profiles.append({"number":num,"entry_count":len(es),"terms":[e["term"] for e in es],
          "entry_ids":[e["id"] for e in es],"word_token_count":len(toks),"distinct_word_forms":sorted(set(toks))})
    annual=defaultdict(Counter); monthly=defaultdict(Counter); term_exp=Counter(); word_exp=Counter()
    word_year=defaultdict(Counter); word_month=defaultdict(Counter); hist_index=[]; temporal=defaultdict(lambda:{"record_count":0,"term_exposures":0,"word_token_exposures":0,"terms":set(),"words":set(),"ng":{"2":set(),"3":set(),"4":set()}})
    token_exp=0
    for idx,h in enumerate(history,1):
        num=str(h["number"]).zfill(2); y=int(h["year"]); m=int(h["month_number"]); key=f"{y:04d}-{m:02d}"
        rec_terms=[]; rec_words=[]; tm=temporal[key]; tm["record_count"]+=1; annual[y]["record_count"]+=1; monthly[key]["record_count"]+=1
        for e in by_num.get(num,[]):
            n=norm(e["term"]); s=letters(e["term"]); term_exp[n]+=1; annual[y]["term_exposures"]+=1; monthly[key]["term_exposures"]+=1
            rec_terms.append(n); tm["term_exposures"]+=1; tm["terms"].add(n)
            for k in (2,3,4): tm["ng"][str(k)].update(ngrams(s,k))
            for w in term_words[e["id"]]:
                word_exp[w]+=1; word_year[y][w]+=1; word_month[key][w]+=1; rec_words.append(w); token_exp+=1
                tm["word_token_exposures"]+=1; tm["words"].add(w)
        hist_index.append({"index":idx,"year":y,"month_number":m,"month":h["month"],"position_in_month":int(h["position_in_month"]),
          "number":num,"dictionary_term_count":len(rec_terms),"term_exposure_count":len(rec_terms),"word_token_exposure_count":len(rec_words)})
    term_exposures=sum(term_exp.values())
    if term_exposures!=23225: raise SystemExit(f"Term exposure mismatch: {term_exposures}")
    feats={w:{"letters":wletters[w],"length":len(wletters[w]),"signature":signature(wletters[w]),
      "ng":{str(k):set(ngrams(wletters[w],k)) for k in (2,3,4)}} for w in forms}
    pairs=[]; pair_counts=Counter()
    for a,b in combinations(forms,2):
        fa,fb=feats[a],feats[b]; shared={str(k):sorted(fa["ng"][str(k)]&fb["ng"][str(k)]) for k in (2,3,4)}
        shared={k:v for k,v in shared.items() if v}; same=fa["signature"]==fb["signature"]; dist=lev2(fa["letters"],fb["letters"]); kinds=[]
        for k in ("2","3","4"):
            if k in shared:kinds.append(f"shared_{k}gram")
        if same:kinds.append("same_repetition_signature")
        if dist is not None:kinds.append("edit_distance_le_2")
        if kinds:
            pair_counts.update(kinds); pairs.append({"word_a":a,"word_b":b,"relation_types":kinds,"shared_ngrams":shared,
              "same_repetition_signature":same,"edit_distance":dist})
    unique_pos=pos_dist(wletters[w] for w in forms)
    weighted=(wletters[w] for w,n in word_exp.items() for _ in range(n)); historical_pos=pos_dist(weighted)
    alpha={c:i for i,c in enumerate(ALPHABET)}; order=Counter(); runs=Counter()
    for w in forms:
        s=wletters[w]; ds=[alpha[b]-alpha[a] for a,b in zip(s,s[1:])]
        if len(s)<2:label="shorter_than_two_letters"
        elif all(d==1 for d in ds):label="strictly_ascending"
        elif all(d==-1 for d in ds):label="strictly_descending"
        elif all(d>=0 for d in ds):label="nondecreasing_with_repeats"
        elif all(d<=0 for d in ds):label="nonincreasing_with_repeats"
        else:label="mixed_direction"
        order[label]+=1
        for sign,name in ((1,"ascending"),(-1,"descending")):
            best=cur=0
            for d in ds: cur=cur+1 if d==sign else 0; best=max(best,cur)
            runs[(name,best+1 if best else 1)]+=1
    temporal_rows=[]
    for key,t in sorted(temporal.items()):
        temporal_rows.append({"year_month":key,"record_count":t["record_count"],"term_exposures":t["term_exposures"],
          "word_token_exposures":t["word_token_exposures"],"distinct_terms_seen":len(t["terms"]),
          "distinct_word_forms_seen":len(t["words"]),"distinct_ngram_types":{k:len(t["ng"][k]) for k in ("2","3","4")}})
    catalog=[]
    for w in forms:
        d=word[w]
        catalog.append({"normalized_form":w,"original_forms":sorted(d["original_forms"]),
          "token_occurrences_in_dictionary":d["token_count"],"entry_ids":sorted(d["entry_ids"]),
          "numbers":sorted(d["numbers"]),"historical_token_exposures":word_exp[w],
          "historical_exposures_by_year":{str(y):c[w] for y,c in sorted(word_year.items()) if c[w]},
          "historical_exposures_by_year_month":{k:c[w] for k,c in sorted(word_month.items()) if c[w]}})
    year_rows=[{"year":y,"record_count":c["record_count"],"term_exposures":c["term_exposures"]} for y,c in sorted(annual.items())]
    validation={"source_v1_3_sha256_matches_original":True,"dictionary_entries":len(entries),
      "dictionary_entry_ids_unique":len({e["id"] for e in entries})==len(entries),"number_coverage":len(by_num),
      "normalized_distinct_complete_terms":len(distinct_terms),"individual_word_token_occurrences":sum(map(len,term_words.values())),
      "distinct_individual_word_forms":len(forms),"historical_records":len(history),"historical_month_groups":len(temporal_rows),
      "historical_term_exposures":term_exposures,"historical_word_token_exposures":token_exp,
      "historical_records_reconciled":sum(t["record_count"] for t in temporal.values())==len(history),
      "temporal_groups_reconciled":len(temporal_rows)==len(temporal),"no_missing_dates_inferred":True,
      "orthographic_relations_not_semantic_claims":True,"forecasting_or_candidate_ranking_performed":False}
    if len(by_num)!=100 or len(distinct_terms)!=413 or len(forms)!=418 or sum(map(len,term_words.values()))!=528 or len(temporal_rows)!=172:
        raise SystemExit(f"Validation count mismatch: {validation}")
    v14=json.loads(json.dumps(v13,ensure_ascii=False)); v14["archive_version"]="1.4.0"; v14["updated_date"]="2026-12-11"
    v14["phase_6_descriptive_word_appearance_and_structure_audit"]={
      "status":"completed_and_validated","purpose":"Cruce descriptivo de formas de palabras, entradas y exposiciones históricas; no estima resultados futuros.",
      "methodological_controls":["Se eliminan diacríticos y se conserva ñ distinta de n.","Expresiones completas y palabras individuales permanecen en capas separadas.",
        "Cada aparición histórica se expande solo a los términos documentados para el número registrado.",
        "Coincidencia ortográfica no equivale a sinonimia ni relación semántica.","Los recuentos no implican causalidad ni capacidad predictiva.",
        "No se completan fechas ni se interpolan meses incompletos."],
      "dictionary_crosswalk":{"number_profiles_00_99":profiles,"word_form_count":len(forms),"word_form_catalog":catalog},
      "word_form_structural_relations":{"pair_count":len(pairs),"pair_relation_type_counts":dict(sorted(pair_counts.items())),"pairs":pairs,
        "interpretation":"Relaciones ortográficas descriptivas, no relaciones semánticas verificadas."},
      "letter_position_distributions":{"unique_word_forms":unique_pos,"historical_word_token_exposures":historical_pos,
        "denominator_policy":"Cada posición se divide por el número de formas/exposiciones que tienen esa longitud y posición."},
      "letter_order_patterns":{"unique_word_form_counts":dict(sorted(order.items())),
        "strict_alphabet_definition":"Cada letra consecutiva avanza exactamente +1 o retrocede exactamente -1 en el alfabeto español con ñ.",
        "longest_consecutive_step_runs":{f"{k[0]}_{k[1]}_letters":v for k,v in sorted(runs.items())},
        "randomness_labeling":"No se clasifica ninguna palabra como aleatoria; mezcla de direcciones no demuestra aleatoriedad."},
      "historical_temporal_structure":{"yearly":year_rows,"year_month":temporal_rows,"record_order_preserved":True},
      "historical_record_index":hist_index,"validation":validation,
      "interpretation_limits":["La frecuencia de exposición depende del número de términos asociados a cada número.",
        "Los términos de varias palabras aportan más exposiciones de tokens que los términos de una palabra.",
        "Las coincidencias estructurales no demuestran parentesco semántico.",
        "Los datos históricos no se usan para seleccionar ni ordenar números futuros."]}
    out=(json.dumps(v14,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
    Path(out_path).parent.mkdir(parents=True,exist_ok=True); Path(out_path).write_bytes(out)
    out_sha=hashlib.sha256(out).hexdigest()
    passed=all(validation[k] for k in ("source_v1_3_sha256_matches_original","dictionary_entry_ids_unique","historical_records_reconciled","temporal_groups_reconciled","no_missing_dates_inferred","orthographic_relations_not_semantic_claims")) and validation["forecasting_or_candidate_ranking_performed"] is False
    manifest={"artifact":"v1_4.json","archive_version":"1.4.0","input_artifact":"v1_3.json","input_sha256":source_sha,
      "expected_original_v1_3_sha256":EXPECTED_V13_SHA256,"input_sha256_matches_original":True,"output_sha256":out_sha,
      "output_byte_count":len(out),"output_unicode_character_count":len(out.decode("utf-8")),"dictionary_entries":len(entries),
      "distinct_complete_terms":len(distinct_terms),"distinct_word_forms":len(forms),"historical_records":len(history),
      "historical_term_exposures":term_exposures,"historical_word_token_exposures":token_exp,"validation_passed":passed,
      "scope":"descriptive linguistic and historical audit; no forecasting or candidate ranking"}
    Path(out_path).with_name("manifest-v1_4.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(manifest,ensure_ascii=False,indent=2))

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--input",required=True); ap.add_argument("--output",required=True); a=ap.parse_args(); build(a.input,a.output)
