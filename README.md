# GUA-W-Language-of-Creation

Rather than having every scientific discipline dictate its own vocabulary for describing Creation, we establish a common descriptive language and investigate whether that language adequately accounts for what science observes.

This is a new scientific research sequence beginning at Investigation 001. Scientific terminology, evidence, methods, mechanisms, uncertainty, and competing explanations remain alongside every GUA-W description.

The common language is an **investigative grammar for comparison, not a claim of identical mechanisms**. It helps identify and compare components, relationships, constraints, operations, manifestations, and witnesses across domains. Each discipline retains its own established terminology and causal account. A connection must be classified as the same mechanism, a comparable relationship, an analogy, a surface resemblance, or unresolved. The vocabulary must clarify the evidence; it must never force the evidence into predetermined categories.

## Research documents

- [Foundational Research Method](FOUNDATIONAL_RESEARCH_METHOD.md) — evidence discipline and repeatable investigation format.
- [Four-Question Study Method](FOUR-QUESTION-STUDY-METHOD.md) — recursive study questions, comparison safeguards, and reflection on the Witness.
- [Creation Language](CREATION_LANGUAGE.md) — working vocabulary and distinctions.
- [Scientific Investigation Index](SCIENTIFIC_INVESTIGATION_INDEX.md) — current investigation sequence.
- [Research Continuity](CONTINUITY.md) — repository starting point and continuity record.

AI, when working in this repository, may write research records here as research proceeds. Write permission is limited to this repository and remains subject to the project's stated scope and GUA-W distinctions. The other GUA-W research libraries remain read-only.

**The common language supports comparison. The evidence determines what may be compared. Distinct mechanisms remain distinct.**


## Biblical Time Clock implementation

- [Clock implementation notes](clock/README.md) — current executable scope and test instructions.
- [Source-preserving core](clock/gua_w_clock.py) — initial validation and precision assessment.
- [P. Berlin P. 13582 fixture](clock/data/pap_berlin_13582.json) — source wording, translation, catalogue normalization, and limitations kept separate.
- [Clock unit tests](tests/test_clock_evidence.py) — initial evidence-preservation tests.

The current implementation is an evidence-preserving core only. It does not yet perform historical calendar conversion.


## Provenance graph implementation

- [Investigation 081](investigations/081-SCHEMA-AND-PROVENANCE-GRAPH-TYPED-RECORDS-AND-TRACEABLE-RELATIONSHIPS.md) — typed records and traceable relationships.
- [Provenance graph JSON Schema](clock/schema/provenance-graph.schema.json) — graph and node/edge structure.
- [Graph validator](clock/provenance.py) — structural validation.
- [P. Berlin P. 13582 provenance fixture](clock/data/pap_berlin_13582.provenance.json) — example witness-to-review chain.
- [Graph tests](tests/test_provenance_graph.py) — structural validation test definitions.
- [Clock test workflow](.github/workflows/clock-tests.yml) — automated test workflow.

Structural validity is not historical verification. The example's calendar and regnal rules remain unresolved and no conversion has been performed.
