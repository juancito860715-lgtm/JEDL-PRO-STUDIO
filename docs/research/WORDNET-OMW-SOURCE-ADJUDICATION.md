# WordNet / OMW source adjudication — method and limits

This work compares the WordNet locators already present in curation.json with the Princeton WordNet 3.0 synset graph and Spanish lemmas supplied by the NLTK omw-1.4 corpus.

## What is checked

- Each synonym group's canonical term and variants are compared with Spanish lemmas in every cited synset.
- Each relation's subject is checked against the source synset; its object is checked against direct related synsets of the exact WordNet relation type.
- Hypernym, PartHolonym, MemberHolonym, SubstanceHolonym, PartMeronym, MemberMeronym and SubstanceMeronym are checked separately.
- Adjective-satellite locator names that cannot be resolved are explicitly reported as incomplete, not treated as verified.

## Initial run findings

The first successful GitHub Actions run verified 1,117 stored relation directions and found 322 direct WordNet meronym edges whose stored part_of endpoints are reversed. It also found five synonym terms absent from their cited synsets and six adjective-satellite locator strings that NLTK could not resolve. The follow-up script change marks groups containing unresolved locators as partially resolved.

## Interpretation boundary

A source-level match verifies a lexical mapping or a direct edge in the external WordNet resource. It does not prove that the intended cultural sense in the Cuban dictionary is the same sense. Human adjudication is still required before any change to curation.json. No source records are deleted, rewritten, or silently normalized by this audit.
