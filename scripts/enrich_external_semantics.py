#!/usr/bin/env python3
"""Build a provenance-first Spanish semantic graph from ConceptNet and WordNet/OMW.

No narrative inference is performed. Missing external evidence stays absent.
"""
from __future__ import annotations

import argparse
import json
import logging
import re
import time
import unicodedata
from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urljoin
from urllib.request import Request, urlopen

from nltk.corpus import wordnet as wn

LOG = logging.getLogger("external_semantic_enrichment")
CONCEPTNET_BASE = "https://api.conceptnet.io"
CONCEPTNET_RELATIONS = {
    "/r/IsA": "IsA",
    "/r/HasA": "HasA",
    "/r/PartOf": "PartOf",
    "/r/AtLocation": "AtLocation",
    "/r/Synonym": "Synonym",
}
TOP_LEVEL_KEYS = {
    "schema_version", "source", "sk04_synonyms", "sk07_relations",
    "sk17_18_19_narrative_chains", "sk21_semantic_density", "metadata",
}


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFC", value).casefold()
    return re.sub(r"\s+", " ", value).strip()


def conceptnet_node_label(node: dict[str, Any]) -> str:
    label = node.get("label")
    language = node.get("language")
    if not isinstance(label, str) or language != "es":
        return ""
    return label.strip()


def fetch_conceptnet_edges(term: str, *, opener=urlopen, pause: float = 0.15) -> list[dict[str, Any]]:
    """Fetch only direct Spanish ConceptNet edges for a term; retry transient errors."""
    path_term = quote(term.replace(" ", "_"), safe="")
    url = f"{CONCEPTNET_BASE}/c/es/{path_term}?limit=1000"
    edges: list[dict[str, Any]] = []
    pages = 0
    while url and pages < 3:
        request = Request(url, headers={"User-Agent": "JEDL-PRO-STUDIO-semantic-enrichment/1.0"})
        payload = None
        for attempt in range(4):
            try:
                with opener(request, timeout=25) as response:
                    payload = json.loads(response.read().decode("utf-8"))
                break
            except HTTPError as exc:
                if exc.code == 404:
                    return edges
                if exc.code not in (429, 500, 502, 503, 504) or attempt == 3:
                    LOG.warning("ConceptNet HTTP %s for %r", exc.code, term)
                    return edges
                time.sleep(min(2 ** attempt, 8))
            except (URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
                if attempt == 3:
                    LOG.warning("ConceptNet request failed for %r: %s", term, exc)
                    return edges
                time.sleep(min(2 ** attempt, 8))
        if not isinstance(payload, dict):
            break
        batch = payload.get("edges", [])
        if isinstance(batch, list):
            edges.extend(edge for edge in batch if isinstance(edge, dict))
        next_page = payload.get("view", {}).get("nextPage")
        url = urljoin(CONCEPTNET_BASE, next_page) if isinstance(next_page, str) else ""
        pages += 1
        if url:
            time.sleep(pause)
    return edges


def conceptnet_records(term: str, edges: list[dict[str, Any]]) -> tuple[list[dict[str, str]], set[str], set[str]]:
    relations: list[dict[str, str]] = []
    synonyms: set[str] = set()
    neighbors: set[str] = set()
    term_key = normalize(term)
    for edge in edges:
        rel = edge.get("rel", {}).get("@id")
        relation = CONCEPTNET_RELATIONS.get(rel)
        if not relation:
            continue
        start = conceptnet_node_label(edge.get("start", {}))
        end = conceptnet_node_label(edge.get("end", {}))
        if not start or not end or normalize(start) != term_key or normalize(end) == term_key:
            continue
        if relation == "Synonym":
            synonyms.add(end)
        else:
            relations.append({
                "source_term": term,
                "relation": relation,
                "target_term": end,
                "source": f"ConceptNet: {rel}",
            })
            neighbors.add(end)
    return relations, synonyms, neighbors


def wordnet_records(term: str) -> tuple[list[dict[str, str]], set[str], set[str], set[str]]:
    """Use WordNet 3.0 synsets exposed through OMW's Spanish lexicalizations."""
    query = term.replace(" ", "_")
    synsets = wn.synsets(query, lang="spa")
    if not synsets and query != term:
        synsets = wn.synsets(term, lang="spa")
    relations: list[dict[str, str]] = []
    synonyms: set[str] = set()
    neighbors: set[str] = set()
    synset_names: set[str] = set()
    seen_relations: set[tuple[str, str, str]] = set()

    for synset in synsets:
        synset_names.add(synset.name())
        for lemma in synset.lemma_names("spa"):
            label = lemma.replace("_", " ").strip()
            if normalize(label) != normalize(term) and label:
                synonyms.add(label)
        relation_groups = (
            ("IsA", synset.hypernyms(), "Hypernym"),
            ("HasA", synset.part_meronyms(), "PartMeronym"),
            ("HasA", synset.member_meronyms(), "MemberMeronym"),
            ("HasA", synset.substance_meronyms(), "SubstanceMeronym"),
            ("PartOf", synset.part_holonyms(), "PartHolonym"),
            ("PartOf", synset.member_holonyms(), "MemberHolonym"),
            ("PartOf", synset.substance_holonyms(), "SubstanceHolonym"),
        )
        for relation, related_synsets, relation_name in relation_groups:
            for related in related_synsets:
                for lemma in related.lemma_names("spa"):
                    target = lemma.replace("_", " ").strip()
                    key = (relation, normalize(target), relation_name)
                    if not target or normalize(target) == normalize(term) or key in seen_relations:
                        continue
                    seen_relations.add(key)
                    relations.append({
                        "source_term": term,
                        "relation": relation,
                        "target_term": target,
                        "source": f"WordNet: {relation_name} ({synset.name()})",
                    })
                    neighbors.add(target)
    return relations, synonyms, neighbors, synset_names


def build_document(source: dict[str, Any], *, edge_fetcher=fetch_conceptnet_edges) -> dict[str, Any]:
    entries = source.get("entries")
    if not isinstance(entries, list):
        raise ValueError("source.json must contain an entries array")
    if len(entries) != 443:
        raise ValueError(f"Expected 443 source entries; found {len(entries)}")

    # Query each distinct normalized term once, but account for every source entry.
    unique_terms: dict[str, str] = {}
    for entry in entries:
        term = entry.get("term")
        if not isinstance(term, str) or not term.strip():
            raise ValueError(f"Invalid source term in entry {entry.get('id')!r}")
        unique_terms.setdefault(normalize(term), term.strip())

    relation_rows: dict[tuple[str, str, str, str], dict[str, str]] = {}
    synonym_rows: list[dict[str, Any]] = []
    adjacency: dict[str, set[str]] = defaultdict(set)
    graph_nodes: set[str] = set(unique_terms.values())
    queried = 0
    conceptnet_edge_count = 0
    wordnet_synset_count = 0

    for key, term in unique_terms.items():
        edges = edge_fetcher(term)
        queried += 1
        conceptnet_edge_count += len(edges)
        cn_relations, cn_synonyms, cn_neighbors = conceptnet_records(term, edges)
        wn_relations, wn_synonyms, wn_neighbors, synset_names = wordnet_records(term)
        wordnet_synset_count += len(synset_names)

        for row in cn_relations + wn_relations:
            identity = (row["source_term"], row["relation"], row["target_term"], row["source"])
            relation_rows[identity] = row
            a, b = row["source_term"], row["target_term"]
            adjacency[a].add(b)
            adjacency[b].add(a)
            graph_nodes.update((a, b))

        all_synonyms = sorted(
            {normalize(s): s for s in (cn_synonyms | wn_synonyms) if normalize(s)}.values(),
            key=normalize,
        )
        if all_synonyms:
            sources = []
            if cn_synonyms:
                sources.append("ConceptNet: /r/Synonym")
            if wn_synonyms:
                names = ",".join(sorted(synset_names))
                sources.append(f"WordNet 3.0: OMW Spanish lemmas ({names})")
            synonym_rows.append({
                "term": term,
                "synonyms": all_synonyms,
                "frame": "",
                "source": "; ".join(sources),
            })

    # Degree centrality is normalized over the actual extracted graph, not a guessed score.
    denominator = max(len(graph_nodes) - 1, 1)
    density_rows = []
    for term in sorted(unique_terms.values(), key=normalize):
        connected = sorted(adjacency.get(term, set()), key=normalize)
        density_rows.append({
            "term": term,
            "degree_centrality": round(len(connected) / denominator, 8),
            "connected_concepts": connected,
        })

    document = {
        "schema_version": "2.0.0",
        "source": "ConceptNet_MIT_WordNet_Princeton",
        "sk04_synonyms": sorted(synonym_rows, key=lambda row: normalize(row["term"])),
        "sk07_relations": sorted(
            relation_rows.values(),
            key=lambda row: (normalize(row["source_term"]), row["relation"],
                             normalize(row["target_term"]), row["source"]),
        ),
        # Deliberately empty: no narrative chains are asserted or inferred.
        "sk17_18_19_narrative_chains": [],
        "sk21_semantic_density": density_rows,
        "metadata": {
            "total_terms_processed": len(entries),
            "database_sources": [
                "ConceptNet 5.8",
                "WordNet 3.0",
                "Open Multilingual WordNet (Spanish/OMW)",
            ],
            "inference_used": False,
        },
    }
    validate_document(document, expected_terms=len(unique_terms))
    LOG.info(
        "Processed %d source entries (%d unique terms); ConceptNet edges fetched=%d; "
        "WordNet synsets matched=%d; synonym groups=%d; relations=%d",
        len(entries), queried, conceptnet_edge_count, wordnet_synset_count,
        len(synonym_rows), len(relation_rows),
    )
    return document


def validate_document(document: dict[str, Any], *, expected_terms: int | None = None) -> None:
    if set(document) != TOP_LEVEL_KEYS:
        raise ValueError(f"Unexpected top-level keys: {sorted(set(document) ^ TOP_LEVEL_KEYS)}")
    if document["schema_version"] != "2.0.0":
        raise ValueError("Unsupported schema_version")
    if document["source"] != "ConceptNet_MIT_WordNet_Princeton":
        raise ValueError("Unexpected source label")
    metadata = document["metadata"]
    if metadata.get("inference_used") is not False:
        raise ValueError("inference_used must remain false")
    if metadata.get("total_terms_processed") != 443:
        raise ValueError("total_terms_processed must equal 443")
    for row in document["sk04_synonyms"]:
        if set(row) != {"term", "synonyms", "frame", "source"} or not row["synonyms"] or not row["source"]:
            raise ValueError("Invalid synonym row or missing provenance")
    for row in document["sk07_relations"]:
        if set(row) != {"source_term", "relation", "target_term", "source"} or not row["source"]:
            raise ValueError("Invalid relation row or missing provenance")
        if row["relation"] not in {"IsA", "HasA", "PartOf", "AtLocation"}:
            raise ValueError(f"Unsupported relation type: {row['relation']}")
    if document["sk17_18_19_narrative_chains"]:
        raise ValueError("Narrative chains must remain empty unless separately documented")
    if expected_terms is not None and len(document["sk21_semantic_density"]) != expected_terms:
        raise ValueError("Semantic density must contain one row per unique corpus term")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="data/semantic-dictionary/source.json")
    parser.add_argument("--output", default="data/semantic-dictionary/external-relations-v2.json")
    parser.add_argument("--pause", type=float, default=0.15)
    parser.add_argument("--log-level", default="INFO")
    args = parser.parse_args()
    logging.basicConfig(level=getattr(logging, args.log_level.upper(), logging.INFO),
                        format="%(asctime)s %(levelname)s %(message)s")
    source_path, output_path = Path(args.source), Path(args.output)
    source = json.loads(source_path.read_text(encoding="utf-8"))
    document = build_document(source, edge_fetcher=lambda term: fetch_conceptnet_edges(term, pause=args.pause))
    validate_document(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    LOG.info("JSON written: %s (%d bytes)", output_path, output_path.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
