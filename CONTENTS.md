# M1 catalogue

| Module | Contents |
|---|---|
| [Provision](CanadianLaw/Provision.lean) | Act/language identity, local text, source hashes, hierarchy, statuses and Quebec commencement qualification. |
| [Constitution1867](CanadianLaw/Constitution1867.lean) | 429 English nodes, including all 155 sections and six schedules. |
| [Constitution1982](CanadianLaw/Constitution1982.lean) | 224 nodes per language, including 65 sections and the modernization schedule. |
| [CanadaAct1982](CanadianLaw/CanadaAct1982.lean) | Six nodes per language, including all four sections. |
| [Corpus](CanadianLaw/Corpus.lean) | Complete 889-node catalogue, exact size and Act-qualified-key check. |
| [Uniqueness](CanadianLaw/Uniqueness.lean) | Kernel proof that all 889 language/key coordinates are distinct, using finite separating certificates and proved merge/permutation lemmas. |
| [Charter](CanadianLaw/Charter.lean) | Part I view, 35 sections per language and territorial commencement rule. |
| [Reference](CanadianLaw/Reference.lean) | Proof-carrying internal references and typed external mentions. |
| [References](CanadianLaw/References.lean) | 485 checked target links in generated chunks and 277 external mentions. |
| [Correspondence](CanadianLaw/Correspondence.lean) | 230-pair bijection; numbering, hierarchy and status equality; exact two-exception reference comparison. |
| [Semantics](CanadianLaw/Semantics.lean) | 40 theorems covering the specified powers, Charter, amendments, time rules and legislative arithmetic. |
| [SemanticBridge](CanadianLaw/SemanticBridge.lean) | Seven completeness/source-status bridges from semantic enumerations to the entire pinned corpus. |
| [Audit](CanadianLaw/Audit.lean) | Explicit axiom readout for every public named theorem, generated from the module declarations. |

## Source and review artefacts

| File | Purpose |
|---|---|
| [PIN-MANIFEST.md](PIN-MANIFEST.md) | Frozen scope, toolchain, normalization convention and exact count tables. |
| [sources/MANIFEST.json](sources/MANIFEST.json) | Original URLs, retrieval timestamps and byte hashes for every downloaded file. |
| [PDF-INVENTORY.md](PDF-INVENTORY.md) | Independent official PDF section extraction and HTML comparison. |
| [data/corpus.json](data/corpus.json) | Reproducible normalized provision data and status provenance. |
| [data/references.json](data/references.json) | Exact occurrence spans, resolved target metadata, typed external mentions and per-node review register. |
| [REFERENCE-REVIEW.md](REFERENCE-REVIEW.md) | Extraction grammar, manual classifications, completeness boundary and bilingual exceptions. |
| [FAULTS.md](FAULTS.md) | 21 numbered findings with provision and amendment/endnote provenance. |
| [SEMANTIC-NOTES.md](SEMANTIC-NOTES.md) | Explicit modeling assumptions and source qualifications. |
| [paper/preprint.tex](paper/preprint.tex) | Editable preprint source. |
| [paper/preprint.pdf](paper/preprint.pdf) | Compiled preprint. |
| [verification/result.json](verification/result.json) | Final clean-build, axiom, count, reproducibility and PDF evidence. |

Generators live under [tools/](tools/). All extraction uses the pinned local
sources. No external scheduled enactment is expanded into the formal corpus.
