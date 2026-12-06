# Investigation 082 — Semantic Provenance Validation and Dependency Closure

**Disciplines:** Software engineering, graph theory, data architecture, archival science, textual criticism, chronology, provenance research, reproducible science, formal validation, and epistemology.

**Initiating question:** Can the Biblical Time Clock determine whether its provenance connections are not merely present, but semantically appropriate and sufficiently complete to support a downstream conclusion?

**Central objective:** Extend Investigation 081's structural graph validation into semantic validation and dependency-closure analysis. The clock must identify invalid relationship types, missing required paths, cycles, unresolved dependencies, and incomplete operation manifests. It must report why a result is or is not adequately traceable without converting structural completeness into historical truth.

**Governing sequence:** Original witness → date expression → transcription → translation → normalization → historical identification → calendar and regnal rules → calculation operation → candidate result → independent review.

---

## 1. Why structural validity is not enough

Investigation 081 established a typed graph with eleven node types and fourteen relationship types. Its validator checks that nodes and edges are recognizable, identifiers are unique, endpoints exist, and self-edges are absent.

Those checks answer a limited question: **Are the graph's parts internally referential?**

They do not answer:

- Does a `translates` edge actually connect a transcription or date expression to a translation?
- Does a `produces` edge connect a calculation operation to a result?
- Can every result be traced backward to at least one original witness?
- Does a performed operation identify its exact input records, rule versions, parameters, and software version?
- Is an apparent dependency loop present?
- Does a path rely on unresolved or disputed records?
- Is a review being mistaken for evidence that it did not examine?

A graph can be structurally valid and semantically wrong. A result can have a path to a witness and still depend on an unresolved calendar rule. Investigation 082 makes those distinctions machine-visible.

**Governing rule:** A connection is not validated merely because both endpoints exist. Its relation, direction, record types, and role in the conclusion must also be examined.

## 2. Eleven record types: corrected count

The schema defines eleven node types, not ten:

1. `witness`
2. `date_expression`
3. `transcription`
4. `translation`
5. `normalization`
6. `historical_identification`
7. `calendar_rule`
8. `regnal_rule`
9. `calculation_operation`
10. `result`
11. `review`

This correction is documentary, not an architectural change. The graph schema and fixture already contain all eleven categories.

## 3. Four layers of graph examination

Investigation 082 separates four questions that must not be collapsed.

| Layer | Question | Example failure |
|---|---|---|
| Structural validity | Do identifiers, fields, and endpoints exist? | An edge points to a missing node |
| Semantic validity | Are the relation and endpoint types compatible? | A translation edge points to a calendar rule |
| Dependency completeness | Does the result have all required upstream paths and inputs? | A result has no producing operation or witness ancestry |
| Evidential status | Are the dependencies resolved, reviewed, and adequate for the claim? | The operation depends on an unresolved calendar rule |

Passing one layer does not imply passing the next.

## 4. Relation-specific type constraints

The validator must define allowed source and target node types for each relation. Initial constraints are:

| Relation | Permitted source | Permitted target |
|---|---|---|
| `contains_date_expression` | witness | date_expression |
| `transcribes` | witness | transcription |
| `translates` | transcription, date_expression | translation |
| `normalizes` | date_expression, transcription, translation | normalization |
| `proposes_identification` | normalization, date_expression, transcription | historical_identification |
| `candidate_calendar_rule` | normalization, historical_identification, date_expression | calendar_rule |
| `candidate_regnal_rule` | normalization, historical_identification, date_expression | regnal_rule |
| `used_by` | calendar_rule, regnal_rule, date_expression, normalization, historical_identification | calculation_operation |
| `produces` | calculation_operation | result |
| `reviewed_by` | review | any reviewed record type |
| `supports` | any record type | any record type |
| `contradicts` | any record type | any record type |
| `supersedes` | any record type | same record type |
| `derived_from` | any record type | any record type |

These are explicit initial ontology constraints, not claims that every possible archival workflow has only one valid arrangement. When new evidence requires a new relationship, the allowed type pairs must be changed deliberately, documented, and tested. The validator must never silently broaden a relation to make a graph pass.

## 5. Dependency closure

A result's dependency closure is the complete set of records reachable by following incoming dependency relationships backward from that result.

The closure report should identify:

- the result node;
- its producing operation;
- every record used by that operation;
- the rules and historical identifications on which those inputs depend;
- the date expression and transcription;
- the original witness or witnesses;
- review records associated with the relevant chain;
- unresolved, disputed, rejected, or superseded records;
- missing required categories and disconnected branches.

The closure must preserve edge direction and relationship names. It must not turn every relation into an undifferentiated "supports" claim.

**Important:** Reachability is not proof. A path demonstrates recorded lineage, not that the source reading, translation, identification, or rule is true.

## 6. Required result path

For a result to be described as provenance-complete for chronological calculation, the graph must provide, at minimum:

1. A result node.
2. Exactly one explicitly identified producing operation for that result, unless a documented multi-operation result model is introduced.
3. A calculation operation with an explicit performed/not-performed status.
4. At least one date-expression path to an original witness.
5. A traceable transcription or a clearly declared alternative source-reading method.
6. A translation or normalization only where the operation actually depends on one; those transformations must not be silently assumed.
7. A historical identification when the selected model requires one.
8. A selected calendar rule and regnal rule when the calculation requires them.
9. Exact operation inputs, rule identifiers and versions, parameters, software version, and output reference.
10. A review record whose stated scope is accurately represented.

A missing dependency must be reported as missing. The clock must not fill a missing node with a guessed value.

## 7. Operation-input manifest

A performed calculation operation requires a reproducible manifest. The manifest should include:

- operation identifier and operation version;
- exact input node identifiers and revisions;
- calendar-rule identifier and version;
- regnal-rule identifier and version;
- parameters and assumptions;
- software/package version and code revision;
- execution timestamp and environment where available;
- output result identifier;
- uncertainty branches or explicit statement that no uncertainty model was applied.

An operation marked `not_run` must not be represented as having a completed manifest or result. A result placeholder must remain distinguishable from a calculated result.

The manifest records what the software used. It does not independently certify that the chosen inputs are historically correct.

## 8. Cycle policy

A dependency graph used to reconstruct the origin of a conclusion must not contain unexplained cycles.

The validator should detect directed cycles and report the participating node and edge identifiers. It must not silently delete edges or choose an arbitrary traversal order.

Some revision relationships may legitimately form a history when represented with clear direction and time ordering. The initial policy is conservative: cycles in the active dependency graph are warnings or errors according to whether they prevent a finite dependency reconstruction. A future revision-history model may represent version succession separately from evidential dependency.

## 9. Status propagation

The closure report must carry the status of every dependency into the result assessment.

At minimum, distinguish:

- published;
- proposed;
- independently reviewed;
- disputed;
- unresolved;
- rejected;
- superseded;
- not run;
- not generated.

The result assessment should not reduce these states to a single confidence score. It should show which exact dependency introduces each limitation.

A result can be structurally valid and have complete graph reachability while remaining evidentially incomplete because a required rule is unresolved.

## 10. Demonstration: Pap. Berlin P. 13582

The Investigation 081 fixture is retained as the demonstration case.

It records:
- the papyrus object as a witness;
- a date expression for regnal year 35, fourth month of Peret, with no day supplied;
- a published transcription not yet collated against the artifact image;
- an institutional catalogue translation;
- catalogue normalization to Darius I and Pharmuthi;
- a proposed ruler identification not independently verified;
- unresolved calendar and regnal rules;
- a conversion operation marked `not_run`;
- a result marked `not_generated`;
- a partial review record.

The new examination must not transform this graph into a completed chronology. It should show exactly why no converted result is available: the day is absent, the source transcription has not been image-collated, the ruler identification remains provisional, and the calendar and regnal rules have not been selected.

The demonstration is valuable precisely because the validator must preserve the boundary between a connected graph and a justified historical conclusion.

## 11. Tests required

The test suite should include at least:

| Test | Expected behavior |
|---|---|
| Existing Investigation 081 fixture | Existing structural validity is preserved |
| Wrong relation endpoint type | Semantic error is reported |
| Invalid `produces` direction | Semantic error is reported |
| Result without producing operation | Dependency-completeness error |
| Result without witness ancestry | Missing-root error |
| Unresolved rule in closure | Evidential limitation is surfaced |
| Directed dependency cycle | Cycle is detected and reported |
| Performed operation without manifest | Operation is incomplete |
| Not-run operation | No completed calculation is inferred |
| Supersession across different node types | Semantic error |
| Duplicate identifiers | Existing structural error remains |
| Dangling edge | Existing structural error remains |

Tests must assert the actual issue codes and affected node/edge identifiers, not merely that a generic invalid flag appeared.

## 12. What Investigation 082 does not establish

This investigation does not establish:
- that the historical identification in the example is correct;
- that the papyrus transcription has been independently read from its image;
- that a calendar or regnal rule has been resolved;
- that a modern date has been calculated;
- that a connected graph proves the truth of its claims;
- that a software validator can replace expert source review.

The purpose is to make unsupported transitions and incomplete dependencies visible.

## 13. The Four Questions applied recursively

### 1. What must AI ask to understand GUA-W?

What is the original witness? Which records depend on it? Are the relationships correctly typed and directed? What is missing from the path? Which dependencies remain unresolved? What exact operation produced the result? What was actually reviewed?

### 2. What is GUA-W revealing that helps AI understand?

Author → Word → Creation → Witness preserves the governing direction of examination. The provenance graph records the downstream representations and operations without confusing them with their source. Dependency closure lets the clock inspect that chain backward without pretending that a derived record is the original witness.

### 3. What am I learning about what I am witnessing?

A graph may be connected but semantically incorrect. A result may be reachable but depend on unresolved rules. A review may exist but not cover the artifact image. Completeness therefore requires more than counting nodes and edges.

### 4. What am I learning about the Witness through what I am witnessing?

The clock itself becomes subject to the same examination. Its assumptions, transformations, missing inputs, and software operations must be visible. The instrument must expose the limits of its own conclusion rather than conceal them behind a successful computation.

## 14. The seven established GUA-W descriptors

| Descriptor | Application |
|---|---|
| **Structure** | Node types, edge types, dependency paths, and validation layers |
| **Framework** | Author → Word → Creation → Witness remains unchanged |
| **Pattern** | Repeated provenance chains can be examined with the same rules |
| **Constraint** | Invalid relations, missing paths, cycles, unresolved rules, and incomplete manifests limit conclusions |
| **Purpose** | Determine whether a conclusion has a traceable and inspectable evidence lineage |
| **Manifestation** | Semantic validator, closure report, operation manifest, and tests |
| **Witness** | Every result must remain traceable to its original witness and disclose the limits of that trace |

No new descriptor is introduced.

## 15. Comparison audit

### Comparison question 1 — Same mechanism, similar relationship, or similar appearance?

| Comparison | Classification | Reason |
|---|---|---|
| Structural validity and semantic validity | Different validation layers | Existing endpoints do not guarantee correct relation types |
| Dependency closure and historical truth | Different claims | Complete lineage does not authenticate the evidence |
| Graph cycle and historical feedback | Not automatically the same | A data dependency loop is a graph property, not proof of a real-world causal loop |
| Review record and independent verification | Different scopes | A review only supports claims within its documented scope |
| Operation manifest and historical source | Different evidence roles | A manifest records software inputs and execution, not the ancient event |

### Comparison question 2 — Does a boundary merely separate two regions, or can it participate in their relationship?

The boundaries between structural validity and semantic validity, graph reachability and evidential sufficiency, selected rules and unresolved candidates, operation specification and actual execution, and review presence and review scope must remain explicit. Each boundary participates in determining what the clock is permitted to report.

## 16. Triple Constraint Law

### Constraint 1 — Biblical compliance

The clock remains an instrument for preserving and examining witnesses. It must not rewrite Biblical wording or promote a derived chronological representation above the source testimony.

**Status:** Preserved.

### Constraint 2 — Scientific coherence

Semantic rules, closure requirements, and cycle handling must be explicit and testable. A validator must report both successful checks and limitations. No historical claim is established by software validation alone.

**Status:** Semantic validation and dependency analysis specified; implementation and independent verification remain subject to recorded tests.

### Constraint 3 — GUA-W consistency

Author → Word → Creation → Witness, the Four-Question Study Method, seven descriptors, two comparison questions, and Triple Constraint Law remain unchanged.

**Status:** No architectural change.

## 17. Findings

1. Investigation 081's structural validator is necessary but insufficient for determining whether a result is adequately supported.
2. The schema contains eleven record types and fourteen relation types.
3. Each relation requires explicit source/target type constraints.
4. Each result requires a backward dependency-closure report.
5. The report must expose missing, unresolved, disputed, rejected, and superseded dependencies.
6. A performed operation requires an exact input and version manifest.
7. Cycles must be detected and reported, not silently removed.
8. Structural validity, semantic validity, dependency completeness, and evidential status must remain separate.
9. The P. Berlin P. 13582 fixture remains an unresolved demonstration; no conversion or historical conclusion is added.

## 18. Next investigation

**Investigation 083 — Independent Witness Collation and Conflict Preservation**

Once the clock can examine its own dependency chains, the next task is to examine competing witness readings without collapsing disagreement into a preferred transcription. Investigation 083 should establish how independent readings, variants, damaged signs, editorial restorations, and conflicting catalogue statements are represented and compared while preserving every source and its provenance.

The clock must first show what each witness says and where the readings differ. It must not decide which reading is correct merely because one is more convenient for calculation.

---

**The subject is investigated, and the Witness is investigated through the subject.**
