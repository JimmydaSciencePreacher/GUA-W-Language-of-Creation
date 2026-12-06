# Investigation 077 — Source Dependency Graph and Independent Chronological Testing

## 1. Investigation question

Investigation 076 separated the source witness, published representation, transcription, identification, and conversion. It also established that records previously discussed during model construction cannot now be presented as blind holdouts.

The next question is:

**When two or more witnesses agree, are they independently witnessing the same event, or do they depend upon a common source, manuscript tradition, edition, translation, composite text, observation, or chronological assumption?**

This investigation builds a source-dependency graph for the first Biblical Time Clock dataset. It defines what independence means for this project, maps the known and suspected dependencies among the selected records, and establishes rules for evaluating agreement without double-counting testimony.

It does not decide a disputed absolute chronology, complete artifact collation, or claim that any candidate record is an untouched holdout.

## 2. Governing order and scope

The established order remains:

**Author → Word → Creation → Witness**

The clock is a derivative instrument of the Witness. It records testimony and the operations performed upon it; it does not originate the testimony or become an authority over its sources.

This investigation preserves the Four-Question Study Method, the seven established GUA-W descriptors, both standing comparison questions, and the Triple Constraint Law. It also preserves the distinction between Scriptural wording, ancient material records, modern editions, historical identifications, astronomical calculations, and software outputs.

No new GUA-W layer, descriptor, or research method is introduced.

## 3. Why agreement is not automatically independence

Two records may agree for several different reasons:

1. They may be genuinely independent observations of the same event.
2. One may copy, quote, summarize, or translate the other.
3. Both may derive from a shared earlier document or administrative record.
4. Both may depend on the same modern edition or reconstruction.
5. Both may be assigned the same date by a chronological model that was itself built from one of them.
6. They may be independent at one level but dependent at another.

Therefore, independence is not a single yes/no property.

A clay tablet and a modern book are different physical objects, but the book may be an edition of that tablet. Two modern websites may be separate publications but reproduce the same edition. Two astronomical calculations may use different software yet share the same ancient transcription, ephemeris, and assumptions. Their outputs are not automatically independent confirmations.

**The unit of evidence is not the number of documents or websites. It is the identifiable source testimony and the documented path by which a claim reaches the investigator.**

## 4. Dependency graph: node types and edge types

### 4.1 Node types

Every graph node must be assigned one of the following types:

| Node type | Meaning | Examples |
|---|---|---|
| Primary witness | The ancient or Scriptural testimony under examination | A biblical passage; a clay tablet |
| Physical carrier | The particular manuscript, tablet, inscription, or printed copy that preserves testimony | BM 21946; VAT 4956; K. 51; a specified KJV copy |
| Manuscript witness | A distinct surviving textual witness within a textual tradition | A manuscript used in a composite edition |
| Edition | A scholarly publication that presents a source reading | Wiseman 1956; Grayson 1975; Sachs and Hunger 1988; Millard 1994 |
| Digital representation | A catalogue, transliteration, translation, image, or structured electronic edition | British Museum catalogue; ORACC; CDLI; eBL |
| Transcription or translation | A representation of source signs or words in another written form or language | Diplomatic transliteration; normalized text; English translation |
| Identification | A scholarly claim identifying a person, event, ruler, or chronological position | Identification of a diary with a regnal year |
| Model or calculation | A rule set or computational result applied to source data | Regnal-year model; lunar visibility calculation; astronomical ephemeris |
| Claim | A proposition whose evidence path must be audited | “This record belongs to year 37 of Nebuchadnezzar” |
| Review | A documented human or computational check | Independent collation; second-reader review |

A single historical object may be represented by several nodes when the distinction matters. For example, the tablet, its museum catalogue entry, the printed edition, a digital transliteration, and a modern absolute-date identification must not be collapsed into one node.

### 4.2 Edge types

Use explicit, directed relationships:

| Edge | Meaning |
|---|---|
| preserves | A physical carrier preserves a witness |
| copied_from | A manuscript or text was copied from another identified witness |
| quotes | A source quotes another source |
| transcribes | An edition or digital resource represents source signs or wording |
| translates | A representation renders a source into another language |
| normalizes | An editor regularizes spelling, signs, numbers, or presentation |
| restores | An editor supplies missing or damaged content |
| collates_with | A reading is compared against another witness or representation |
| derived_from | A result depends on an identified input or earlier conclusion |
| identifies | A scholarly interpretation assigns an identity to a source person, event, or date |
| calibrates | A record or result is used to set model parameters |
| tests | A record is used to evaluate a model under previously defined criteria |
| reviews | A reviewer checks a specified record or operation |
| shares_assumption_with | Two claims depend on a common premise or model rule |
| contradicts | Two claims or readings are in conflict under stated conditions |

Edges must be directional when the relationship is directional. A later edition may derive from a tablet; the tablet does not derive from the edition. If direction is unknown, record the relationship as unresolved rather than guessing.

### 4.3 Required edge metadata

Every dependency edge should include the source node ID and target node ID; edge type; exact bibliographic, catalogue, line, page, or image locator; evidence supporting the edge; date the relationship was entered; reviewer and review status; confidence classification (established, probable, possible, or unresolved); and an explanatory note with known limitations.

A graph edge is itself a claim and must have a source. Do not create a dependency merely because two records look alike or agree numerically.

## 5. Dimensions of independence

The project must test independence separately across these dimensions:

| Dimension | Question |
|---|---|
| Physical | Are the records preserved on distinct physical carriers? |
| Textual | Does one text copy, quote, or derive from the other, or do both depend on a shared textual ancestor? |
| Observational | Were the reported observations made separately, or is one report repeating another? |
| Editorial | Are the readings independently established, or do they reproduce the same editor's transcription or restoration? |
| Translational | Are translations independently made from source language, or copied from a common translation? |
| Chronological | Are the absolute dates established by independent evidence, or assigned through the same chronological framework? |
| Computational | Do calculations use independent inputs and assumptions, or merely different software applied to the same data? |
| Interpretive | Were conclusions reached independently, or does one scholarly identification depend on the other? |

A pair of witnesses may be physically distinct but editorially dependent. They may be textually independent but chronologically dependent. State the dimension being claimed.

### 5.1 Independence classifications

Use the following classifications in the dataset:

- **Independent at the specified level:** Evidence demonstrates that the relevant testimony or operation does not derive from the other record or a shared controlling input.
- **Partially independent:** Some dimensions are independent while one or more important dimensions are shared.
- **Dependent:** The record is copied, quoted, derived, or calculated from the other record or a common controlling source.
- **Common-source relationship:** The records are separate witnesses but derive from an identified common source or tradition.
- **Unknown / not yet established:** Available evidence does not decide the relationship.

Never write simply “independent” without naming the level and explaining the basis.

## 6. First dependency map

The following map is a working graph specification, not a completed manuscript stemma. It records established publication relationships and flags relationships requiring further source-level examination.

### 6.1 Scriptural date records

| Nodes | Known or required relationship | Independence finding |
|---|---|---|
| Haggai date passages → specified KJV edition | KJV renders the Hebrew text in English; exact edition and copy must be logged | The English KJV wording is a translation witness, not the Hebrew manuscript itself |
| Zechariah date passages → specified KJV edition | Same translation-edition path | Do not count repeated KJV renderings as separate independent translations |
| Ezra 6:15 → specified KJV edition | Same translation-edition path | The date statement remains a distinct passage; textual witness history is a separate question |
| Ezekiel date passages → specified KJV edition | Same translation-edition path | Contextual and explicit year expressions remain separately represented |
| 2 Kings 25:8 and Jeremiah 52:12 → KJV | Distinct canonical passages, rendered in the same translation tradition | Their differing day numbers remain distinct testimony; independence of textual traditions and historical information is not established merely by separate book names |

The present dataset uses the KJV as its declared Scriptural display text. A future textual-critical comparison may examine Hebrew witnesses, ancient versions, and edition history. That work must not be silently mixed into the current KJV transcription field.

**Important limit:** Two biblical books are not automatically two fully independent historical witnesses. Nor does a shared translation prove that the underlying Hebrew textual histories are identical. Both claims require separate evidence.

### 6.2 Babylonian Chronicle BM 21946

| Nodes | Relationship | Independence finding |
|---|---|---|
| BM 21946 → Wiseman 1956 | Wiseman publishes a transliteration and translation of the tablet | Edition is dependent on the artifact |
| BM 21946 → Grayson 1975, Chronicle 5 | Later standard edition of the chronicle | A second edition is not a second ancient event witness |
| BM 21946 → museum / CDLI / eBL catalogue records | Digital records identify and describe the same artifact | Multiple catalogue pages do not multiply the tablet's testimony |
| Wiseman / Grayson → modern event identification | Scholarly interpretation of the tablet's wording and historical context | Identification must cite its own reasoning and not be mistaken for tablet wording |

BM 21946 is one physical chronicle witness, even when several catalogues, editions, and websites describe it. Agreement among those representations may demonstrate editorial consistency or improved reading; it is not multiple independent ancient attestations.

The tablet's seventh-year campaign/capture record must remain distinct from the later nineteenth-year destruction dates in 2 Kings 25 and Jeremiah 52. It is part of a broader chronological network, not a direct duplicate account of the later event.

### 6.3 Astronomical diary VAT 4956

| Nodes | Relationship | Independence finding |
|---|---|---|
| VAT 4956 → Neugebauer and Weidner 1915 | Earlier publication and copy of the diary | Derived representation of the same tablet |
| VAT 4956 → Sachs and Hunger 1988, ADT I, diary -567 | Standard published edition | A later edition of the same ancient diary, not another ancient observing session |
| Sachs and Hunger → later digital reproductions or transcriptions | Digital presentation of the published edition | Dependent unless independently collated against the tablet |
| Tablet observations → modern astronomical calculation | Calculations test whether described positions are compatible with candidate dates | The calculation is a modern test, not a second ancient observation |
| Regnal heading → absolute-year identification | The year 37 heading is mapped to a modern chronology | The mapping requires separate historical and astronomical assumptions |

Multiple modern software packages that calculate the same sky using the same transcription and the same adopted date are not independent ancient witnesses. They may provide independent computational implementations, but that is a narrower form of independence.

The source observation, the reading of damaged signs, the editor's correction, the astronomical model, and the absolute-year conclusion must remain distinct nodes.

### 6.4 Assyrian Eponym Chronicle and K. 51

| Nodes | Relationship | Independence finding |
|---|---|---|
| K. 51 / K 00051 → Millard 1994, SAAS 2 B01 | Manuscript represented in the scholarly edition | Edition derives from the manuscript and its collation |
| K. 51 → ORACC SAAS 2 B01 | Digital annotated representation adapted from Millard | Explicitly derivative of Millard's edition |
| Other eponym manuscripts → Millard's composite chronicle | Multiple manuscript witnesses contribute to the composite text | Each manuscript must be separately identified and mapped |
| Composite eponym chronology → Bur-Sagale entry | Reconstructed text and year sequence | Composite reading is not equivalent to the surviving signs of K. 51 alone |
| Eponym sequence + eclipse notice → modern absolute year | Historical sequence and astronomical identification | The modern year is a derived alignment, not the ancient year label |

ORACC identifies K. 51 as K 00051 / CDLI P393730 and identifies its digital text as adapted from Millard's 1994 edition. ORACC's project overview also distinguishes individual manuscript witnesses from the composite eponym list and chronicle. These relationships must be explicit in the graph.

The Bur-Sagale eclipse notice must not be attributed to K. 51 alone unless the manuscript-level evidence demonstrates that attribution. The source manuscript, composite text, and modern chronological alignment are separate nodes.

### 6.5 The first graph in compact form

The dependency structure can be represented as:

~~~text
ANCIENT / SCRIPTURAL WITNESS
        |
        v
PHYSICAL OR TEXTUAL CARRIER
        |
        v
EDITION / MANUSCRIPT COLLATION
        |
        v
DIPLOMATIC READING
        |
        +------> NORMALIZATION / TRANSLATION
        |                    |
        v                    v
CONTEXTUAL RECORD       INTERPRETIVE READING
        |                    |
        +----------+---------+
                   v
             IDENTIFICATION
                   |
                   v
          CALENDAR / REGNAL MODEL
                   |
                   v
          CONVERSION / CALCULATION
                   |
                   v
             CLAIM / RESULT
                   |
                   v
           INDEPENDENT REVIEW
~~~

This is a data-lineage diagram, not a claim that every source passes through every node or that the sequence is a new GUA-W architecture. Actual paths may branch, omit operations, or contain feedback. Every branch must be recorded rather than forced into a single chain.

## 7. Chronological claims and their evidence paths

A chronological claim must be stored as a claim node with a traceable path back to its source.

For each claim, record the exact proposition being tested; source witness or witnesses directly relevant to it; edition and transcription used; contextual information used; historical identifications required; regnal or eponym system assumed; calendar model and year-boundary convention; astronomical inputs, where applicable; computational method and version; other claims or records on which the conclusion depends; evidence that is independent, partially independent, dependent, or unknown; and counterevidence and unresolved alternatives.

A claim must not cite a modern date as though it were present in an ancient source when that date was obtained through a chain of identifications and calculations.

### 7.1 Dependency closure

Before calling a claim independently supported, trace its dependencies backward until reaching the actual source observations, source texts, or independently established measurements.

If two apparent supporting records converge on the same upstream edition, transcription, model assumption, or historical identification, that common dependency must be visible.

A claim's dependency closure is the set of all upstream nodes required to produce it. Two claims with overlapping dependency closures are not fully independent merely because their final documents or calculations differ.

## 8. Preventing circular chronological validation

Circular validation occurs when a record helps establish a model and the same record is later presented as independent confirmation of that model.

Examples of prohibited reasoning include:

- using VAT 4956 to select an absolute year, then claiming the same diary independently proves that selected year without a separately specified test;
- using a reconstructed eponym sequence to date an eclipse and then treating that same sequence and eclipse alignment as two independent anchors;
- using a modern date conversion to identify a historical event, then citing the event identification as independent proof of the conversion;
- counting Wiseman, Grayson, and a digital reproduction as three independent ancient attestations of BM 21946;
- counting several websites that reproduce one published translation as separate translations.

A source may legitimately serve as construction evidence, calibration evidence, and later diagnostic evidence, but its role must be labelled each time. It cannot be promoted to a blind holdout after its result has influenced the model.

### 8.1 Role labels

Every record must have one or more explicit roles:

- construction — used to design the data model or chronological hypothesis;
- calibration — used to set or tune model parameters;
- development_test — used during model refinement;
- known_comparison — used for a comparison whose result or relationship is already known;
- prospective_holdout — selected and sealed before the tested model or criteria are exposed to its result;
- external_review — examined by a reviewer who did not construct the relevant model;
- software_test_fixture — used to test code behavior, not historical truth.

A record can have multiple roles over time. Role history must be retained. A record used during development cannot later be called an untouched holdout for that same model version.

## 9. Protocol for a genuinely independent chronological test

The next phase must follow a prospective protocol:

1. Define the exact chronological proposition and scope.
2. Freeze source transcription rules and the current model version.
3. Freeze the calendar, regnal, and conversion assumptions to be tested.
4. Publish the acceptance criteria and treatment of uncertainty before opening the test record.
5. Identify candidate sources and map their known dependencies.
6. Exclude candidates whose evidence path shares a controlling input with the model in a way that defeats the intended test.
7. Select a candidate that is independent at the specified level; state the level.
8. Record the selection rationale, source locator, and dependency review.
9. Have the source transcription or observation independently checked.
10. Apply the frozen model without changing its rules after seeing the result.
11. Record agreement, disagreement, ambiguity, and missing information.
12. If the model changes, preserve the old result and version; the revealed record becomes development evidence for the revised model.

If no suitable independent witness is found, report that no qualifying holdout is presently available. Do not weaken the independence requirement merely to produce a test result.

## 10. The Four Questions applied recursively

### 1. What must AI ask to understand GUA-W?

- What is the actual witness behind each displayed date?
- Which records are distinct witnesses and which are representations of the same witness?
- Where do apparently independent paths converge?
- What assumptions are shared by the claims being compared?
- What evidence establishes each dependency edge?
- Am I counting documents, editions, or websites instead of independent testimony?

### 2. What is GUA-W revealing that helps AI understand?

The governing order remains Author → Word → Creation → Witness. The ancient record, the scribe or observer, the surviving carrier, the editor, the translator, the historian, the astronomer, and the AI system occupy different positions in a chain of witnessing and representation.

A later witness may report, preserve, interpret, or calculate from an earlier witness. These operations can be valuable, but they do not make the later record the origin of the earlier testimony.

The graph makes those relationships visible without adding a new GUA-W layer.

### 3. What am I learning about what I am witnessing?

The first dataset contains several different documentary structures: Scriptural passages represented through a translation and edition tradition; one Babylonian chronicle preserved through multiple modern editions and catalogues; one astronomical diary represented by successive editions and later calculations; and an Assyrian eponym tradition represented by multiple manuscripts and a composite scholarly edition.

The sources can be compared as chronological testimony, but their textual, observational, and chronological mechanisms are not identical.

### 4. What am I learning about the Witness through what I am witnessing?

The investigator can create false corroboration by counting derivative representations as separate witnesses, overlooking a common source, accepting an inherited date as an independent observation, or failing to disclose that a record was used to tune the model.

The graph therefore examines the Witness's own dependence. The investigator must disclose not only what was observed, but how the observation reached the claim.

## 11. The seven established GUA-W descriptors

| Descriptor | Application to the dependency investigation |
|---|---|
| **Structure** | Source witnesses, carriers, editions, transcriptions, models, claims, and reviews are distinct nodes joined by explicit edges. |
| **Framework** | The graph remains under Author → Word → Creation → Witness and the established research method. |
| **Pattern** | Repeated agreement, shared readings, common editorial sources, and recurring chronological assumptions can be traced. |
| **Constraint** | Missing manuscripts, damaged signs, shared assumptions, editorial dependence, and unknown provenance limit independence claims. |
| **Purpose** | The graph prevents double-counting and makes each chronological claim traceable to its actual evidence. |
| **Manifestation** | The result is a visible dependency map, claim lineage, and independence classification. |
| **Witness** | Researchers can inspect, challenge, reproduce, and revise the graph and the evidence supporting each edge. |

These remain the seven established descriptors, not new graph layers or categories of GUA-W.

## 12. Comparison audit

### Comparison question 1 — Same mechanism, similar relationship, or similar appearance?

| Comparison | Classification | Reason and limit |
|---|---|---|
| BM 21946 as represented by Wiseman and Grayson | Same underlying artifact; different editorial representations | The editions are not separate ancient witnesses; their readings may be compared for editorial change |
| VAT 4956 and modern astronomical calculations | Different mechanisms in a test relationship | Ancient observation and modern calculation can be compared, but one is not another ancient witness |
| K. 51 and the ORACC composite eponym chronicle | Source manuscript and composite editorial relationship | A manuscript contribution must not be equated with the entire composite |
| Haggai and Zechariah date formulas | Comparable chronological relationship | Both use regnal-year dating, but separate textual and historical contexts remain |
| 2 Kings 25:8 and Jeremiah 52:12 | Parallel Scriptural testimony with a textual difference | Their day numbers differ; neither agreement nor independence resolves the difference |
| Multiple websites displaying one published translation | Derivative representations | Repetition of a common text is not independent corroboration |

### Comparison question 2 — Does a boundary merely separate two regions, or can it participate in their relationship?

The critical boundaries are evidentiary:

- **Witness / carrier:** the physical object preserves testimony, but the object and its reading are not identical.
- **Manuscript / composite:** a composite edition may combine multiple witnesses; its construction must disclose those contributions.
- **Artifact / edition:** the edition mediates access and may introduce restorations or editorial choices.
- **Source language / translation:** translation conveys meaning but introduces linguistic decisions.
- **Observation / calculation:** calculation tests a report but does not become the ancient observation.
- **Construction / holdout:** a test record can evaluate a frozen model only if it has not already shaped that model.

These boundaries participate in the relationship because crossing them requires a documented operation. Each operation may preserve, transform, omit, normalize, or infer information. The graph records the operation and its limits.

## 13. Triple Constraint Law

### Constraint 1 — Biblical compliance

The KJV date statements remain distinct from their editions, Hebrew textual witnesses, contextual information, and modern chronological identifications. The difference between 2 Kings 25:8 and Jeremiah 52:12 remains visible. No dependency claim is used to erase or harmonize the wording.

**Status:** The Scriptural source-to-translation path is specified at a working level; exact edition and manuscript-level textual dependencies remain open.

### Constraint 2 — Scientific coherence

Physical artifacts, manuscript witnesses, editions, digital representations, transcriptions, identifications, and calculations are separate nodes. Derivative sources are not counted as independent observations. The source graph records unknown dependencies rather than assuming independence. A prospective holdout must be selected only after model and criteria freeze.

**Status:** Several publication relationships are established; a complete dependency graph and independently reviewed source collation remain unfinished.

### Constraint 3 — GUA-W consistency

The investigation preserves Author → Word → Creation → Witness, the Four-Question Study Method, seven established descriptors, and both comparison questions. The graph is a research record used by the Witness, not an addition to GUA-W.

**Status:** No architectural change is proposed or required.

## 14. Findings

1. **Document count is not witness count.** Several editions, websites, or catalogues may represent one underlying ancient artifact.
2. **Independence has dimensions.** Physical, textual, observational, editorial, translational, chronological, computational, and interpretive independence must be assessed separately.
3. **Composite texts require manuscript-level attribution.** A reading in a composite edition cannot automatically be assigned to one surviving manuscript.
4. **A modern calculation is not a second ancient observation.** It may be an independent computational test only to the extent that its inputs and assumptions are independent.
5. **A shared chronological assumption creates dependency.** Two claims that rely on the same absolute-date alignment cannot be counted as fully independent support for that alignment.
6. **Dependency edges require evidence.** Similarity or agreement alone does not establish copying, derivation, or independence.
7. **The current candidate dataset is not a blind holdout.** Its records have already informed the investigation and model design.
8. **No forced holdout is better than a false holdout.** If a genuinely independent source cannot be identified, the limitation must remain visible.

## 15. Unresolved questions

- Which surviving Hebrew manuscript witnesses and ancient versions should be registered for the Scriptural date passages, and what specific textual relationships can be demonstrated?
- Which editions of BM 21946 provide genuinely independent collation work, and where do they depend on shared earlier copies or readings?
- Which observations in VAT 4956 can be independently checked against available photographs or museum records?
- Which individual manuscripts contribute the Bur-Sagale entry to the composite eponym chronology?
- What chronological holdout source is sufficiently independent of the current model's construction and calibration?
- What minimum evidence is required before an independence edge can be marked established rather than probable?

These remain open. The next investigation should not assume answers.

## 16. Sources and source-path references

The following sources support the source identities and publication relationships discussed here. They are not counted as additional ancient witnesses.

1. ORACC, **SAAS 2 B01 / K. 51**, catalogue and digital edition, CDLI P393730: https://oracc.museum.upenn.edu/saao/saas2/P393730
2. ORACC, **Eponym lists and chronicles**, explanation of manuscript witnesses, composite texts, and the Millard edition: https://oracc.museum.upenn.edu/saao/aebp/eponymlistsandchronicles/index.html
3. Alan R. Millard, *The Eponyms of the Assyrian Empire 910–612 B.C.*, State Archives of Assyria Studies 2 (Helsinki, 1994).
4. A. J. Sachs and H. Hunger, *Astronomical Diaries and Related Texts from Babylonia*, vol. I (Vienna, 1988), diary No. -567, pp. 46–53.
5. D. J. Wiseman, *Chronicles of Chaldaean Kings (626–556 B.C.) in the British Museum* (London, 1956), including the BM 21946 transliteration and translation.
6. A. K. Grayson, *Assyrian and Babylonian Chronicles*, Texts from Cuneiform Sources 5 (Locust Valley, 1975), Chronicle 5, pp. 99–102.
7. Repository investigations 074–076, which define the clock's data model, first source dataset, and transcription-audit status.

ORACC identifies K. 51 as K 00051 / CDLI P393730 and states that its digital text is adapted from Millard. ORACC's overview separately identifies the individual manuscript sources and the composite chronicle. Those are documented editorial dependencies, not separate ancient attestations.

## 17. Next investigation

**Investigation 078 — Prospective Holdout Selection and Preregistered Chronological Test**

The next investigation should identify candidate source records outside the current construction and calibration set, map their dependency closure, define a precise test proposition, freeze model versions and acceptance criteria, and document whether any candidate qualifies as independent at the level claimed.

The selection must be prospective. If no candidate satisfies the independence criteria, record that result rather than presenting a dependent source as independent.

---

**The subject is investigated, and the Witness is investigated through the subject.**
