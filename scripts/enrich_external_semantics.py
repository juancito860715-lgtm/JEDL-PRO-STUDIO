#!/usr/bin/env python3
"""Build a provenance-first Spanish semantic graph using ConceptNet and local WordNet."""
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import re
import time
import unicodedata
from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

import nltk
from nltk.corpus import wordnet as wn

LOG = logging.getLogger("external_semantic_enrichment")
CONCEPTNET_BASE = "https://api.conceptnet.io"
CONCEPTNET_RELATIONS = {
    "/r/IsA": "IsA", "/r/HasA": "HasA", "/r/PartOf": "PartOf",
    "/r/AtLocation": "AtLocation", "/r/Synonym": "Synonym",
}
TOP_LEVEL_KEYS = {
    "schema_version", "source", "sk04_synonyms", "sk07_relations",
    "sk17_18_19_narrative_chains", "sk21_semantic_density", "metadata",
}


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFC", value).casefold()
    return re.sub(r"\\s+", " ", value).strip()


def conceptnet_node_label(node: dict[str, Any]) -> str:
    label = node.get("label")
    return label.strip() if isinstance(label, str) and node.get("language") == "es" else ""


def fetch_conceptnet_edges(term: str, *, timeout: int = 10,
                           opener=urlopen) -> list[dict[str, Any]]:
    """One bounded ConceptNet request. A failed term returns no edges; caller continues."""
    path_term = quote(term.replace(" ", "_"), safe="")
    url = f"{CONCEPTNET_BASE}/c/es/{path_term}?limit=1000"
    request = Request(url, headers={"User-Agent": "JEDL-PRO-STUDIO-semantic-enrichment/2.0"})
    try:
        with opener(request, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8"))
        edges = payload.get("edges", []) if isinstance(payload, dict) else []
        return [edge for edge in edges if isinstance(edge, dict)] if isinstance(edges, list) else []
    except HTTPError as exc:
        LOG.warning("ConceptNet HTTP %s para %r; se continúa con el siguiente término", exc.code, term)
    except (URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
        LOG.warning("ConceptNet no respondió para %r: %s; se continúa", term, exc)
    except Exception:
        LOG.exception("Error inesperado consultando ConceptNet para %r; se continúa", term)
    return []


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
                "source_term": term, "relation": relation, "target_term": end,
                "source": f"ConceptNet: {rel}",
            })
            neighbors.add(end)
    return relations, synonyms, neighbors


def wordnet_records(term: str) -> tuple[list[dict[str, str]], set[str], set[str], set[str]]:
    """Query Princeton WordNet/OMW from NLTK's already-downloaded local corpus."""
    query = term.replace(" ", "_")
    synsets = wn.synsets(query, lang="spa")
    if not synsets and query != term:
        synsets = wn.synsets(term, lang="spa")
    relations: list[dict[str, str]] = []
    synonyms: set[str] = set()
    neighbors: set[str] = set()
    synset_names: set[str] = set()
    seen: set[tuple[str, str, str]] = set()
    for synset in synsets:
        synset_names.add(synset.name())
        for lemma in synset.lemma_names("spa"):
            label = lemma.replace("_", " ").strip()
            if label and normalize(label) != normalize(term):
                synonyms.add(label)
        groups = (
            ("IsA", synset.hypernyms(), "Hypernym"),
            ("HasA", synset.part_meronyms(), "PartMeronym"),
            ("HasA", synset.member_meronyms(), "MemberMeronym"),
            ("HasA", synset.substance_meronyms(), "SubstanceMeronym"),
            ("PartOf", synset.part_holonyms(), "PartHolonym"),
            ("PartOf", synset.member_holonyms(), "MemberHolonym"),
            ("PartOf", synset.substance_holonyms(), "SubstanceHolonym"),
        )
        for relation, related_synsets, relation_name in groups:
            for related in related_synsets:
                for lemma in related.lemma_names("spa"):
                    target = lemma.replace("_", " ").strip()
                    key = (relation, normalize(target), relation_name)
                    if not target or normalize(target) == normalize(term) or key in seen:
                        continue
                    seen.add(key)
                    relations.append({
                        "source_term": term, "relation": relation, "target_term": target,
                        "source": f"WordNet: {relation_name} ({synset.name()})",
                    })
                    neighbors.add(target)
    return relations, synonyms, neighbors, synset_names


def _source_fingerprint(source: dict[str, Any]) -> str:
    raw = json.dumps(source, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _save_checkpoint(path: Path, fingerprint: str, processed: int,
                     term_data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps({
        "checkpoint_version": 1,
        "source_sha256": fingerprint,
        "processed_entries": processed,
        "term_data": term_data,
    }, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    temp.replace(path)
    LOG.info("CHECKPOINT guardado: %d/443 entradas en %s", processed, path)


def build_document(source: dict[str, Any], *, edge_fetcher=fetch_conceptnet_edges,
                   checkpoint_path: str | Path | None = None, pause: float = 0.0,
                   timeout: int = 10) -> dict[str, Any]:
    entries = source.get("entries")
    if not isinstance(entries, list) or len(entries) != 443:
        raise ValueError(f"source.json debe contener exactamente 443 entradas; encontrado: {len(entries) if isinstance(entries, list) else 'inválido'}")

    fingerprint = _source_fingerprint(source)
    checkpoint = Path(checkpoint_path) if checkpoint_path else None
    term_data: dict[str, Any] = {}
    processed_entries = 0
    if checkpoint and checkpoint.exists():
        saved = json.loads(checkpoint.read_text(encoding="utf-8"))
        if saved.get("source_sha256") != fingerprint:
            raise ValueError("checkpoint.json pertenece a otro source.json; no se reutiliza")
        term_data = saved.get("term_data", {})
        processed_entries = int(saved.get("processed_entries", 0))
        if not isinstance(term_data, dict) or not 0 <= processed_entries <= 443:
            raise ValueError("checkpoint.json inválido")
        LOG.info("Reanudando desde checkpoint: %d/443 entradas", processed_entries)

    for index, entry in enumerate(entries):
        term = entry.get("term")
        if not isinstance(term, str) or not term.strip():
            raise ValueError(f"Término inválido en entrada {entry.get('id')!r}")
    for index in range(processed_entries, 443):
        term = entries[index]["term"].strip()
        key = normalize(term)
        LOG.info("Procesando término %d de 443: %s", index + 1, term)
        if key not in term_data:
            try:
                edges = edge_fetcher(term) if edge_fetcher is not fetch_conceptnet_edges else edge_fetcher(term, timeout=timeout)
            except Exception as exc:
                LOG.exception("Fallo ConceptNet en %r: %s; se continúa", term, exc)
                edges = []
            try:
                cn_rel, cn_syn, cn_neighbors = conceptnet_records(term, edges)
            except Exception:
                LOG.exception("No se pudieron interpretar datos ConceptNet para %r", term)
                cn_rel, cn_syn, cn_neighbors = [], set(), set()
            try:
                wn_rel, wn_syn, wn_neighbors, synset_names = wordnet_records(term)
            except Exception as exc:
                LOG.exception("WordNet local falló para %r: %s; se continúa", term, exc)
                wn_rel, wn_syn, wn_neighbors, synset_names = [], set(), set(), set()
            term_data[key] = {
                "term": term, "relations": cn_rel + wn_rel,
                "synonyms": sorted(cn_syn | wn_syn, key=normalize),
                "synonym_sources": (["ConceptNet: /r/Synonym"] if cn_syn else []) +
                    ([f"WordNet 3.0: OMW Spanish lemmas ({','.join(sorted(synset_names))})"] if wn_syn else []),
                "neighbors": sorted(cn_neighbors | wn_neighbors, key=normalize),
                "conceptnet_edges": len(edges), "wordnet_synsets": len(synset_names),
            }
            if pause > 0 and index < 442:
                time.sleep(pause)
        if checkpoint and (index + 1) % 20 == 0:
            _save_checkpoint(checkpoint, fingerprint, index + 1, term_data)

    if checkpoint:
        _save_checkpoint(checkpoint, fingerprint, 443, term_data)

    relation_rows: dict[tuple[str, str, str, str], dict[str, str]] = {}
    synonym_rows = []
    adjacency: dict[str, set[str]] = defaultdict(set)
    graph_nodes = {row["term"] for row in term_data.values()}
    conceptnet_edge_count = sum(row["conceptnet_edges"] for row in term_data.values())
    wordnet_synset_count = sum(row["wordnet_synsets"] for row in term_data.values())
    for data in term_data.values():
        for row in data["relations"]:
            identity = (row["source_term"], row["relation"], row["target_term"], row["source"])
            relation_rows[identity] = row
            a, b = row["source_term"], row["target_term"]
            adjacency[a].add(b)
            adjacency[b].add(a)
            graph_nodes.update((a, b))
        if data["synonyms"]:
            synonym_rows.append({
                "term": data["term"], "synonyms": data["synonyms"], "frame": "",
                "source": "; ".join(data["synonym_sources"]),
            })

    denominator = max(len(graph_nodes) - 1, 1)
    density_rows = []
    for term in sorted({row["term"] for row in term_data.values()}, key=normalize):
        connected = sorted(adjacency.get(term, set()), key=normalize)
        density_rows.append({
            "term": term, "degree_centrality": round(len(connected) / denominator, 8),
            "connected_concepts": connected,
        })
    document = {
        "schema_version": "2.0.0",
        "source": "ConceptNet_MIT_WordNet_Princeton",
        "sk04_synonyms": sorted(synonym_rows, key=lambda row: normalize(row["term"])),
        "sk07_relations": sorted(relation_rows.values(), key=lambda row: (
            normalize(row["source_term"]), row["relation"], normalize(row["target_term"]), row["source"])),
        "sk17_18_19_narrative_chains": [],
        "sk21_semantic_density": density_rows,
        "metadata": {
            "total_terms_processed": len(entries),
            "database_sources": ["ConceptNet 5.8", "WordNet 3.0", "Open Multilingual WordNet (Spanish/OMW)"],
            "inference_used": False,
            "unique_terms_queried": len(term_data),
            "conceptnet_edges_fetched": conceptnet_edge_count,
            "wordnet_synsets_matched": wordnet_synset_count,
        },
    }
    validate_document(document, expected_terms=len(term_data))
    LOG.info("Finalizado: 443 entradas; %d términos únicos; ConceptNet edges=%d; WordNet synsets=%d; sinónimos=%d; relaciones=%d",
             len(term_data), conceptnet_edge_count, wordnet_synset_count, len(synonym_rows), len(relation_rows))
    return document


def validate_document(document: dict[str, Any], *, expected_terms: int | None = None) -> None:
    if set(document) != TOP_LEVEL_KEYS:
        raise ValueError(f"Claves superiores inesperadas: {sorted(set(document) ^ TOP_LEVEL_KEYS)}")
    if document["schema_version"] != "2.0.0" or document["source"] != "ConceptNet_MIT_WordNet_Princeton":
        raise ValueError("Contrato de versión/origen incorrecto")
    metadata = document["metadata"]
    if metadata.get("inference_used") is not False or metadata.get("total_terms_processed") != 443:
        raise ValueError("Metadatos inválidos: se requieren 443 entradas e inference_used=false")
    for row in document["sk04_synonyms"]:
        if set(row) != {"term", "synonyms", "frame", "source"} or not row["synonyms"] or not row["source"]:
            raise ValueError("Fila de sinónimos inválida o sin procedencia")
    for row in document["sk07_relations"]:
        if set(row) != {"source_term", "relation", "target_term", "source"} or not row["source"]:
            raise ValueError("Relación inválida o sin procedencia")
        if row["relation"] not in {"IsA", "HasA", "PartOf", "AtLocation"}:
            raise ValueError(f"Relación no admitida: {row['relation']}")
    if document["sk17_18_19_narrative_chains"]:
        raise ValueError("No se permiten cadenas narrativas inferidas")
    if expected_terms is not None and len(document["sk21_semantic_density"]) != expected_terms:
        raise ValueError("Densidad semántica debe tener una fila por término único")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="data/semantic-dictionary/source.json")
    parser.add_argument("--output", default="data/semantic-dictionary/external-relations-v2.json")
    parser.add_argument("--checkpoint", default="checkpoint.json")
    parser.add_argument("--pause", type=float, default=1.5)
    parser.add_argument("--timeout", type=int, default=10)
    parser.add_argument("--log-level", default="INFO")
    args = parser.parse_args()
    logging.basicConfig(level=getattr(logging, args.log_level.upper(), logging.INFO),
                        format="%(asctime)s %(levelname)s %(message)s")
    source_path, output_path = Path(args.source), Path(args.output)
    source = json.loads(source_path.read_text(encoding="utf-8"))
    document = build_document(source, checkpoint_path=args.checkpoint,
                              pause=args.pause, timeout=args.timeout)
    validate_document(document)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    LOG.info("JSON escrito: %s (%d bytes)", output_path, output_path.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
