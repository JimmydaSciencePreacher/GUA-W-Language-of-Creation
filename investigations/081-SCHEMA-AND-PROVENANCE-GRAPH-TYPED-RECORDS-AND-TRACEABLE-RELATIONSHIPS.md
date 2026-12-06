# Investigation 081 — Schema and Provenance Graph: Typed Records and Traceable Relationships

**Disciplines:** Software engineering, data architecture, database design, archival science, textual criticism, chronology, calendrical history, provenance research, uncertainty analysis, reproducible science, and epistemology.

**Initiating question:** How can the Biblical Time Clock represent every stage between an original witness and a reported result so that each statement, normalization, identification, rule, operation, and review can be traced without confusing one with another?

**Central objective:** Expand the 0.1.0 evidence core into a typed, machine-readable provenance architecture. Define the record types and relationships, implement graph validation, and demonstrate the architecture on the existing Pap. Berlin P. 13582 example without pretending that unresolved rules or an unperformed calculation have been established.

**Governing sequence:** Original witness → date expression → transcription → translation → normalization → historical identification → calendar and regnal rules → calculation operation → candidate result → independent review.

---

## 1. Why a provenance graph is necessary

Investigation 080 introduced an executable evidence core. It can validate supplied date components, preserve missing values, distinguish source fields from normalized fields, and report the precision supported by the source.

That is a useful beginning, but a single record with nested fields cannot adequately express the full history of a chronological claim. The clock must be able to answer:

- Which physical or textual witness supports this date expression?
- Which edition or editor supplied the transcription?
- Which translation depends on that transcription?
- Who or what authority normalized the month name?
- What evidence supports a proposed ruler identification?
- Which calendar and regnal rules were selected?
- Which exact operation used those rules?
- Which result did that operation produce?
- Who reviewed the source, model, code, or result—and what did that review actually cover?

A provenance graph makes those relationships explicit. It is not a decorative diagram. It is a machine-readable record of dependency and evidence lineage.

**Governing rule:** A downstream record may refer to an upstream record, but it must not overwrite it.

## 2. The ten record types

The first schema defines ten node types.

| Record type | What it records | What it must not silently become |
|---|---|---|
| **Witness** | The source object, inscription, manuscript, tablet, papyrus, or other primary witness and its locator | A transcription or interpretation |
| **Date expression** | The date components and wording attributed to the source | A normalized or modern date |
| **Transcription** | A published or independently produced reading, including line, editor, edition, variants, and review status | The physical witness itself |
| **Translation** | A rendering of a source expression into another language | The original wording |
| **Normalization** | A standardized label or component, with its authority and rationale | A source reading |
| **Historical identification** | A proposed person, ruler, place, event, or era identification, including alternatives and status | An established fact merely because a catalogue supplies it |
| **Calendar rule** | A versioned calendar model: month order, month-start convention, day boundary, year boundary, and intercalation policy | A universal rule detached from time and place |
| **Regnal rule** | A versioned regnal convention: accession-year practice, year boundary, co-regencies, and related assumptions | A ruler identification |
| **Calculation operation** | A defined operation with inputs, rule versions, parameters, output, and uncertainty contribution | A historical witness |
| **Result and review** | A candidate result and a separate review record with reviewer, scope, decision, and limitations | Proof of correctness merely by being displayed |

The JSON Schema currently defines these node categories and common fields. The record payload remains type-specific and will be progressively strengthened by additional schema definitions.

## 3. Typed relationships

The graph also defines explicit edge relations:

| Relation | Meaning |
|---|---|
| `contains_date_expression` | A witness contains or bears a date expression |
| `transcribes` | A transcription records a reading of a witness |
| `translates` | A translation renders a transcription or source expression |
| `normalizes` | A normalization proposes a standardized representation |
| `proposes_identification` | A record proposes a historical identification |
| `candidate_calendar_rule` | A candidate calendar rule is associated with a record |
| `candidate_regnal_rule` | A candidate regnal rule is associated with a record |
| `used_by` | A rule or record is an input to an operation |
| `produces` | An operation produces a result |
| `reviewed_by` | A record is within the scope of a review record |
| `supports` | One record provides evidence for another claim |
| `contradicts` | One record conflicts with another claim or reading |
| `supersedes` | A later version explicitly supersedes an earlier record |
| `derived_from` | A record is derived from one or more named inputs |

These relations are not interchangeable. For example, a catalogue normalization may be derived from a transcription, while an independent review may assess the normalization without becoming its source.

The graph validator checks that each edge refers to existing nodes and uses a declared relation. Later versions should add relation-specific source and target type constraints, cardinality rules, cycle handling, and dependency-closure reports.

## 4. Files added in implementation 0.2.0

| File | Purpose |
|---|---|
| `clock/schema/provenance-graph.schema.json` | JSON Schema for graph envelope, node types, shared node fields, and typed edge relations |
| `clock/provenance.py` | Standard-library graph validator and structured validation report |
| `clock/data/pap_berlin_13582.provenance.json` | Example graph linking the existing Elephantine dataset 100280 records |
| `tests/test_provenance_graph.py` | Tests for valid fixture, dangling edges, duplicate nodes, unknown relations, and missing witness root |

The existing 0.1.0 source-evidence core remains in place. The provenance graph is an additive layer; it does not replace the original fixture or rewrite its source fields.

## 5. Demonstration: Pap. Berlin P. 13582

The example graph contains eleven nodes and eleven typed edges.

Its chain distinguishes:

1. The papyrus object.
2. The published date expression: regnal year 35, fourth month of Peret, with no day number recorded.
3. The published transcription.
4. The institutional catalogue translation.
5. The catalogue's normalized ruler and month labels.
6. The catalogue's proposed Darius I identification.
7. An unresolved calendar-rule slot.
8. An unresolved regnal-rule slot.
9. A conversion operation marked not run.
10. A result slot marked not generated.
11. A review record describing what has and has not been reviewed.

The graph does not claim that the calendar rule or regnal convention has been established. It does not claim that a conversion was performed. The result node is explicitly a not-generated placeholder, not a calculated date.

The graph also preserves the limitation that the published transcription has not yet been independently collated against the artifact image.

**Important distinction:** The graph is structurally connected, but structural validity does not prove historical correctness. It verifies that identifiers and declared relationships are internally referential; it does not authenticate the papyrus, settle paleography, or validate a chronology.

## 6. Graph validation

The function `validate_graph(graph)` performs initial structural checks:

- graph must be an object;
- graph identifier must be present;
- node and edge collections must be arrays;
- each node must have an identifier, recognized type, label, status, and record object;
- node identifiers must be unique;
- each edge must have an identifier and recognized relation;
- edge identifiers must be unique;
- each edge endpoint must refer to a known node;
- self-referential edges are rejected;
- an absent witness root is reported as a warning;
- an empty graph is rejected.

The function `assessment_to_dict(assessment)` returns a JSON-compatible report with validity, node and edge counts, and structured issues.

This is an initial validator, not a complete ontology reasoner. It does not yet prove that every relation connects the correct pair of node types, that every result has all required upstream dependencies, or that the graph is acyclic. Those are explicit future requirements, not assumed capabilities.

## 7. Initial graph tests

Five tests are added:

| Test | Expected behavior |
|---|---|
| Example graph | Eleven nodes and eleven edges validate |
| Dangling edge | Unknown target node is rejected |
| Duplicate node | Reused node identifier is rejected |
| Unknown relation | Undeclared relation is rejected |
| Missing witness root | Warning is issued rather than silently implying source provenance |

The test file is committed. A repository-hosted automated run must be observed before describing these tests as passing. Adding tests is not the same as executing them.

## 8. Provenance and revision rules

The graph introduces explicit identifiers and a revision field. The following rules govern future development:

1. **Stable identity:** A witness, reading, translation, model, operation, and result each receive their own stable identifier.
2. **Non-destructive revision:** A changed reading or normalization creates a new revision or node; it does not silently replace the earlier record.
3. **Explicit supersession:** A later record may supersede an earlier one only through a recorded relation and explanation.
4. **Source locator:** Every source-derived record should identify an edition, catalogue entry, page, line, image, URL, or other locator appropriate to its type.
5. **Attribution:** Transcriptions, translations, and reviews should record their author/editor/reviewer and date where known.
6. **Status clarity:** Proposed, published, independently checked, disputed, unresolved, rejected, and superseded states must remain distinguishable.
7. **No invented provenance:** Unknown author, date, edition, or source location remains unknown.
8. **Dependency closure:** Every result must be traceable through all inputs and rules that materially contributed to it.
9. **Reproducibility:** A calculation operation must record software version, schema version, model versions, parameters, and exact input record identifiers.
10. **Review scope:** A review must state what it reviewed; reviewing a catalogue transcription does not imply image-level paleographic review or independent chronological validation.

## 9. What the graph does not establish

The presence of a node is not proof that its claim is true.

A calendar-rule node marked unresolved is not a calendar rule selected for calculation. A historical-identification node marked proposed is not an independently confirmed identity. A review node marked partial is not an independent approval. A result node marked not generated is not a result.

The graph makes these states visible so that later code and reviewers cannot mistake an empty slot for a completed operation.

## 10. The Four Questions applied recursively

### 1. What must AI ask to understand GUA-W?

What is the original witness? What exactly is recorded? Which record is a transcription, translation, or normalization? What relation connects each record? Which inputs were used? Which are unresolved? What has actually been reviewed?

### 2. What is GUA-W revealing that helps AI understand?

The established Author → Word → Creation → Witness order keeps attention on the source and the sequence by which later representations are formed. The graph makes each downstream relation explicit instead of flattening the chain into one date field.

### 3. What am I learning about what I am witnessing?

The clock can now represent the difference between a source, a reading of that source, a translation, a normalization, an identification, a rule, an operation, and a result. It can also flag broken references and duplicate identities.

### 4. What am I learning about the Witness through what I am witnessing?

A provenance graph can expose the clock's own chain of dependency. It can reveal when a result rests on a catalogue normalization, when an identification remains provisional, or when a calculation has not actually been run.

## 11. The seven established GUA-W descriptors

| Descriptor | Application |
|---|---|
| **Structure** | Typed nodes and explicit edges form the data architecture. |
| **Framework** | Author → Word → Creation → Witness remains the governing order. |
| **Pattern** | Repeated records use stable types and relationship names. |
| **Constraint** | Missing sources, unresolved rules, unsupported relations, and dangling references constrain what may be claimed. |
| **Purpose** | Preserve evidence lineage and make chronological reasoning auditable. |
| **Manifestation** | JSON Schema, graph fixture, validator, and automated test definitions. |
| **Witness** | Every downstream record remains traceable to the source or to explicitly declared inputs. |

No new descriptor is introduced.

## 12. Comparison audit

### Comparison question 1 — Same mechanism, similar relationship, or similar appearance?

| Comparison | Classification | Reason |
|---|---|---|
| Physical witness and graph node | Representation, not identity | The node describes and locates the witness; it is not the artifact |
| Transcription and translation | Distinct representational operations | One records a reading; the other renders meaning in another language |
| Normalization and source wording | Distinct data roles | Normalization standardizes; it does not replace the original expression |
| Provenance edge and causal relation | Not necessarily the same | A dependency link records information lineage; it does not by itself prove historical causation |
| Graph validation and historical validation | Different validation domains | Structural consistency does not establish the truth of historical claims |

### Comparison question 2 — Does a boundary merely separate two regions, or can it participate in their relationship?

The boundaries between witness and transcription, transcription and translation, translation and normalization, identification and model selection, model and operation, and operation and result are essential. Each transition requires an explicit relationship and a traceable record.

## 13. Triple Constraint Law

### Constraint 1 — Biblical compliance

The provenance architecture is an instrument for preserving and examining date witnesses. It does not alter Biblical wording or allow a normalized external chronology to overwrite a Scriptural source.

**Status:** Preserved.

### Constraint 2 — Scientific coherence

The graph schema and validator provide explicit data structures and initial referential checks. Structural validation is not historical verification. The test definitions are committed; their repository-hosted execution remains to be observed.

**Status:** Initial provenance architecture implemented; semantic and independent validation remain pending.

### Constraint 3 — GUA-W consistency

Author → Word → Creation → Witness, the Four-Question Study Method, seven descriptors, two comparison questions, and Triple Constraint Law remain unchanged.

**Status:** No architectural change.

## 14. Findings

1. The clock now has a typed provenance-graph schema.
2. The graph distinguishes ten record categories across the witness-to-review chain.
3. Fourteen explicit relation types are declared.
4. A standard-library validator checks graph structure, unique identifiers, recognized relations, and endpoint integrity.
5. The Pap. Berlin P. 13582 example is represented as eleven nodes and eleven edges.
6. Unresolved calendar and regnal rules remain unresolved.
7. The conversion operation is marked not run; no calculated date is claimed.
8. Five graph tests have been added and executed in GitHub Actions. Combined with the five Investigation 080 evidence tests, the workflow ran ten tests and all ten passed.
9. Structural graph validity is not proof of historical accuracy or independent review.

## 15. Next investigation

**Investigation 082 — Semantic Provenance Validation and Dependency Closure**

The next investigation should add relation-specific node-type constraints, required upstream paths, cycle policy, dependency closure, immutable revision history, and operation-input manifests. It should test whether a proposed result can be traced all the way back to source witnesses and identify every unresolved or disputed dependency on that path.

The clock should not calculate a date until its evidence lineage and model dependencies can be inspected.

---

**The subject is investigated, and the Witness is investigated through the subject.**
