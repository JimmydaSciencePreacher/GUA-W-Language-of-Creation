# Investigation 083 — Independent Witness Collation and Conflict Preservation

**Disciplines:** Textual criticism, papyrology, manuscript studies, epigraphy, archival science, source criticism, data architecture, graph theory, reproducible research, uncertainty analysis, and epistemology.

**Initiating question:** Can the Biblical Time Clock compare independent witnesses and preserve every attested difference without silently merging readings, overwriting source records, or selecting a preferred reading before the evidence has been examined?

**Central objective:** Specify a source-preserving collation model. Each witness, physical observation, transcription, editorial intervention, and reading must retain its own identity and provenance. Collation must record agreements, differences, omissions, damage, uncertainty, and editorial restorations as explicit observations—not as edits to the underlying witnesses.

**Governing sequence:** Physical witness → documented observation → independent transcription or reading → aligned passage/segment → variant record → comparison and classification → review → any declared downstream use.

A collation is a comparison of records. It is not the creation of a new original witness.

---

## 1. Why conflict preservation is the next requirement

Investigation 080 established an executable evidence core that separates source expressions from normalized fields.

Investigation 081 established typed provenance records and relationships.

Investigation 082 specified semantic validation and dependency closure.

Those capabilities expose a further problem: two or more source records may differ. If the clock stores only one preferred transcription, or replaces an earlier reading with a later editorial judgment, the graph may remain connected while the evidence has been lost.

The clock must therefore preserve the difference between:

- the physical artifact;
- an image or other documented representation of it;
- what an observer reports seeing;
- a transcription made by a particular editor or researcher;
- an alternate transcription made independently;
- an editorial restoration of damaged or missing text;
- a translation;
- a normalized or interpreted expression;
- a later correction or review.

These are related records, not interchangeable versions of one field.

**Governing rule:** Never resolve a conflict by destroying the record of the conflict.

## 2. Terms that must remain distinct

| Term | Meaning in this investigation |
|---|---|
| Witness | The physical or documentary source being examined |
| Facsimile/image | A photographic, scanned, or drawn representation of a witness |
| Observation | A documented report of visible or otherwise directly examined features |
| Reading | A proposed identification of the signs, marks, or wording in a witness |
| Transcription | A systematic record of a reading, preserving declared conventions |
| Variant | A recorded difference between readings at an aligned location |
| Lacuna | A missing or lost portion of the source |
| Damage | A physical condition that limits what can be observed |
| Restoration | Editorially supplied material, distinguished from visible source content |
| Emendation | A proposed correction to a transmitted or read text |
| Translation | A rendering of a reading into another language |
| Normalization | A standardized representation that does not replace the source form |
| Collation | A documented comparison of two or more readings or witnesses |
| Review | An assessment of specified records, methods, or observations |

A variant is not automatically an error. A difference may reflect damage, scribal variation, spelling, chronology, editorial convention, translation, or an unresolved reading. The category must be supported by evidence and may remain unknown.

## 3. Preserve the witness before comparing readings

Each witness record must remain independently addressable. Each image or facsimile must identify the object and, where available, repository, catalogue identifier, image reference, capture or publication details, and rights/access information.

Each transcription or reading must identify:

- the witness it describes;
- the image, page, column, line, or other location examined, where available;
- the person or institution responsible;
- the date and version of the reading, where available;
- the transcription convention or sign system;
- editorial symbols and uncertainty notation;
- whether the reading was made directly from the artifact, from an image, from a printed edition, or from another transcription;
- the source from which the reading was copied or adapted;
- any declared limitations.

A reading made from a published transcription is not an independent direct reading of the artifact. The clock must record that dependency.

No transcription may silently become the witness itself.

## 4. Independence is a provenance question

Two transcriptions are not independent merely because they have different authors or filenames.

The clock must ask whether one reading depends on another reading, edition, catalogue, photograph, or shared editorial source.

Record at least these relationships:

- directly examined from the same artifact;
- independently transcribed from the same image;
- copied from an identified edition;
- adapted from another transcription;
- revised from a prior reading;
- reviewed by another person;
- source of an editorial restoration;
- uncertain or undocumented dependency.

Independence must be classified, not presumed.

Two readings copied from the same edition are two records but not two independent observations of the artifact. Two scholars examining the same photograph may be independent readings of that image, but they are not independent physical witnesses. Two photographs of one artifact are representations of one witness, not two artifacts.

The graph must retain these distinctions.

## 5. Alignment without alteration

Collation requires corresponding locations. The system must be able to align readings by declared coordinates such as:

- artifact, page, column, line, and sign position;
- manuscript folio, side, column, and line;
- inscription line and segment;
- document paragraph or clause;
- another explicitly declared coordinate system.

Alignment itself is an editorial or analytical assertion. It must have its own record, method, responsible source, and status.

The clock must not force an alignment when correspondence is uncertain. It must permit:

- aligned segments;
- partially aligned segments;
- unmatched segments;
- uncertain alignment;
- missing or damaged locations;
- one-to-many and many-to-one correspondences.

A location that cannot be aligned must remain visible as unaligned. It must not disappear merely because a comparison table expects matching rows.

## 6. Variant record

Each identified difference should be represented as a separate variant record, linked to the readings and aligned location it compares.

A variant record should include:

- stable variant identifier;
- collation identifier;
- aligned location identifier;
- participating reading identifiers;
- the exact source-form readings, without normalization;
- variant class, if known;
- certainty/status of the classification;
- supporting image or observation references;
- responsible collator and date;
- notes explaining the comparison;
- review and revision history.

Initial variant classes may include:

- omission;
- addition;
- substitution;
- transposition;
- spelling or orthographic difference;
- word division or segmentation;
- sign/character ambiguity;
- damaged or illegible text;
- editorial restoration;
- uncertain alignment;
- other;
- unclassified.

These are descriptive categories, not judgments about which reading is correct. Multiple classifications may apply, and the system must allow an unclassified difference.

## 7. Damage, lacunae, and editorial restoration

The clock must distinguish what is visible from what is supplied.

For example, a damaged line may contain visible signs, a partially visible sign, and a missing section. An editor may propose a restoration based on context or parallel documents.

The record must preserve at least three separate layers:

1. What is directly observable or reported as visible.
2. What the transcriber reads from the visible evidence.
3. What the editor supplies as restoration or conjecture.

A restored sign must never be stored as though it were visibly present in the artifact.

Uncertainty notation must be retained exactly as supplied by the transcription convention, with any machine-readable interpretation stored separately. The machine-readable interpretation must not overwrite the original notation.

## 8. Conflicting readings and adjudication

The clock must permit multiple readings to coexist without requiring a single winner.

A later review may:
- agree with one reading;
- agree with another;
- propose a new reading;
- identify an error in a transcription;
- leave the disagreement unresolved;
- determine that the available image or artifact cannot decide the issue.

Any adjudication must be a new record that identifies the readings reviewed, reviewer, method, rationale, date, and scope. It must not erase or mutate the earlier readings.

A preferred reading, when a project needs one, is a declared selection for a specified purpose and model version. It is not a replacement for the complete collation record.

**No majority vote, institutional label, or computational convenience may silently convert a disputed reading into an established source fact.**

## 9. Relationship to the Investigation 081 graph

The existing eleven node types and fourteen relationship types remain the established baseline. Investigation 083 proposes an extension, not an undocumented alteration of that baseline.

Candidate additional record types for a future schema revision:

- `facsimile` — a representation of a physical witness;
- `observation` — a documented observation of a location or feature;
- `reading` — a source-specific proposed reading;
- `alignment` — a declared correspondence between segments;
- `variant` — a recorded difference among readings;
- `adjudication` — a documented review or decision concerning competing readings.

Candidate relationship concepts:

- `depicts` — image/facsimile depicts a witness or a defined portion;
- `observes` — observation concerns a witness, image, or location;
- `reads` — reading is made from a specified source;
- `aligns_with` — segment is aligned with another segment;
- `participates_in` — reading participates in a collation;
- `records_variant` — variant records a difference at an alignment;
- `adjudicates` — adjudication examines specified readings or variants;
- `revises` — a new record revises an earlier record without deleting it.

These are proposals. They must not be represented as already implemented in the Investigation 081 schema. A future schema migration must define endpoint types, direction, cardinality, versioning, and compatibility with existing fixtures before adoption.

## 10. Revision history and immutability

Source records and submitted readings must be append-only for evidentiary purposes.

If a transcription is corrected:
- retain the prior version;
- create a new version or revision record;
- identify the exact changes;
- identify who made the changes and when;
- record the reason and supporting evidence;
- link the new version to the prior version.

A correction is not a reason to erase the original reading. A mistaken reading can remain historically important as evidence of the research process.

The system may mark a record superseded for a particular use, but supersession must not mean deletion or universal invalidation.

## 11. Collation report

A collation report should show, at minimum:

1. The witness or witnesses examined.
2. The representations used, if any.
3. The readings being compared and their provenance.
4. The declared alignment method and unaligned portions.
5. Every difference at each aligned location.
6. Damage, lacunae, uncertainty, restoration, and editorial intervention.
7. Independence/dependency classifications.
8. Unresolved disagreements.
9. Any adjudication and its scope.
10. The exact reading selected for any downstream operation, including who selected it and why.

The report must allow a reader to move from a displayed variant back to each original reading and its source. A summary that displays only the selected reading is insufficient.

## 12. Demonstration protocol

The existing Pap. Berlin P. 13582 fixture remains the chronological demonstration case, but this investigation does not claim that independent artifact collation has occurred.

For a future demonstration, obtain and identify an accessible image or facsimile and preserve its source and location. Then create separately attributed readings:

- published transcription as a published reading;
- independent image-based reading A;
- independent image-based reading B, if an actual second reading is produced;
- any catalogue or edition rendering as its own dependent representation.

Compare the readings line by line or segment by segment. Record agreements as well as differences. If the artifact image is unavailable or unreadable, record that limitation. Do not invent alternate readings to populate a test.

The existing catalogue-derived wording remains distinct from a direct reading of the papyrus. No date conversion or historical conclusion is added by this protocol.

## 13. Tests required

| Test | Expected behavior |
|---|---|
| Two readings of one witness | Both remain separately addressable |
| Two images of one artifact | They do not become two physical witnesses |
| Two readings copied from one edition | Shared dependency is recorded; independence is not presumed |
| Two independent readings of one image | Separate readings remain linked to the same image |
| Variant at an aligned location | Difference is recorded without modifying either reading |
| Uncertain alignment | Uncertainty is retained; no forced match |
| Damaged or missing text | Damage/lacuna remains distinct from restoration |
| Editorial restoration | Supplied text is not marked as visible source content |
| Revised transcription | Earlier version remains retrievable |
| Adjudication | Review creates a new record and preserves all readings |
| Unresolved disagreement | Report displays the conflict without choosing a winner |
| Downstream selected reading | Operation identifies the exact reading/version used |
| Copied transcription | Dependency is traceable to the source edition/transcription |
| No image collation performed | System does not claim independent artifact verification |

Tests should assert the exact record identities, provenance links, and conflict states—not merely that a generic collation object exists.

## 14. What this investigation does not establish

This investigation does not establish:
- that any particular reading of P. Berlin P. 13582 is correct;
- that two readings are independent without documented provenance;
- that a photograph is a complete or accurate representation of an artifact;
- that an editorial restoration is present in the original source;
- that a majority or preferred reading is historically true;
- that a new collation schema or validator has already been implemented;
- that a date can be calculated from a disputed reading.

It establishes the requirements for preserving and examining disagreement.

## 15. The Four Questions applied recursively

### 1. What must AI ask to understand GUA-W?

What is the physical witness? What exactly was observed? Who made each reading? What source did each reader use? Are the readings independent? Where do they agree and disagree? Which parts are damaged, missing, restored, normalized, or uncertain? What was selected for downstream use, and by whom?

### 2. What is GUA-W revealing that helps AI understand?

A witness and its representations are not the same thing. A reading is not the artifact. A transcription is not a translation. A restoration is not a visible sign. A collation is not an adjudication. Preserving these boundaries allows the system to compare without rewriting the evidence.

### 3. What am I learning about what I am witnessing?

Agreement and disagreement are both evidence about the records being compared. Independence depends on provenance, not on the number of records or names attached to them. Missing evidence must remain missing; uncertainty must remain visible.

### 4. What am I learning about the Witness through what I am witnessing?

The clock's own reading and selection processes must also be witnessed. Every transformation, alignment, revision, and adjudication must disclose its source, method, and limits. The instrument must preserve the possibility that its current preferred reading is wrong.

## 16. The seven established GUA-W descriptors

| Descriptor | Application |
|---|---|
| **Structure** | Witnesses, images, observations, readings, alignments, variants, and adjudications remain distinct records |
| **Framework** | Author → Word → Creation → Witness remains unchanged |
| **Pattern** | Repeated comparison can identify agreements, differences, and recurring dependencies |
| **Constraint** | Source provenance, independence, damage, uncertainty, and editorial intervention constrain claims |
| **Purpose** | Preserve every witness and make comparison reproducible without erasing conflict |
| **Manifestation** | Collation records, variant tables, dependency links, revision history, and validation tests |
| **Witness** | Every reading and every adjudication remains traceable to what was actually examined |

No new descriptor is introduced.

## 17. Comparison audit

### Comparison question 1 — Same mechanism, similar relationship, or similar appearance?

| Comparison | Classification | Reason |
|---|---|---|
| Physical witness and photograph | Representation, not identity | The photograph depicts the artifact but is not another artifact |
| Two transcriptions and two independent witnesses | Different evidential situations | Multiple readings may derive from one physical witness |
| Agreement and proof of independence | Different claims | Agreement does not reveal whether sources share a common ancestor |
| Restoration and visible text | Different evidence states | Editorially supplied text is not directly observed text |
| Collation and adjudication | Different operations | Comparison records differences; adjudication evaluates them |
| Preferred reading and original witness | Different roles | A selection for use does not replace the source record |
| Revision and deletion | Different operations | Revision preserves the history; deletion destroys it |

### Comparison question 2 — Does a boundary merely separate two regions, or can it participate in their relationship?

The boundaries between artifact and image, observation and reading, reading and transcription, visible text and restoration, source wording and normalization, collation and adjudication, and selected reading and original witness must remain explicit. Each boundary governs what can legitimately pass into the next stage.

## 18. Triple Constraint Law

### Constraint 1 — Biblical compliance

The clock remains an instrument for preserving and examining witnesses. It must not alter Scriptural wording or allow an editorial or normalized reading to overwrite the source testimony.

**Status:** Preserved.

### Constraint 2 — Scientific coherence

Readings, dependencies, alignments, variants, and adjudications must be separately represented and testable. Independence cannot be presumed, and disagreements cannot be concealed by a preferred output.

**Status:** Requirements specified; schema extension, implementation, and tests remain pending.

### Constraint 3 — GUA-W consistency

Author → Word → Creation → Witness, the Four-Question Study Method, seven descriptors, two comparison questions, and Triple Constraint Law remain unchanged.

**Status:** No architectural change.

## 19. Findings

1. A physical witness must remain distinct from its images, observations, readings, transcriptions, translations, and normalized representations.
2. Multiple readings of one witness must not be mistaken for multiple physical witnesses.
3. Independence is a provenance claim and must be documented.
4. Alignment is itself an assertion and must retain its method and uncertainty.
5. Variants must be recorded without modifying the readings they compare.
6. Damage, lacunae, and editorial restorations must remain distinct from visible source content.
7. Conflicting readings must coexist until evidence supports a documented adjudication.
8. Revisions must preserve prior versions and the history of changes.
9. Any reading selected for downstream calculation must be identified exactly, with its version and provenance.
10. No actual independent collation of P. Berlin P. 13582 is claimed by this specification.

## 20. Next investigation

**Investigation 084 — Uncertainty Representation and Propagation Without Premature Resolution**

Once the clock can preserve multiple readings and their conflicts, it must examine how uncertainty travels through subsequent operations.

A disputed sign, incomplete date, uncertain ruler identification, or unresolved calendar rule may produce multiple conditional outcomes. Investigation 084 should specify how the clock carries those alternatives forward without silently choosing one, averaging incompatible possibilities, or presenting conditional results as established dates.

The clock must be able to show not only what is known and what is disputed, but how each unresolved dependency changes the downstream result.

---

**The subject is investigated, and the Witness is investigated through the subject.**
