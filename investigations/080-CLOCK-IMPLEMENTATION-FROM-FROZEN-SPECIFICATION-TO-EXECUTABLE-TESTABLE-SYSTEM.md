# Investigation 080 — Clock Implementation: From Frozen Specification to Executable, Testable System

**Disciplines:** Software engineering, data modeling, database design, chronology, source criticism, calendrical history, testing, data provenance, uncertainty analysis, and epistemology.

**Initiating question:** Can the Biblical Time Clock begin operating as an executable instrument while preserving the source witness, exposing every later representation, and refusing to manufacture missing information?

**Central objective:** Implement the first source-preserving software core, define its current scope, establish reproducible tests, and identify the next implementation steps without claiming that calendar conversion or the complete clock already exists.

**Governing sequence:** Source witness → structured transcription → contextual identification → calendar model → conversion operations → candidate result(s) → uncertainty and conflict analysis → independent validation → reviewable display.

---

## 1. Why implementation begins with evidence preservation

Investigation 074 defined what the clock must preserve and how its conversion operations should be separated. Investigation 079 established that a written specification is not an executable program and that a software freeze could not be claimed before code existed.

Investigation 080 begins the executable work. The first milestone is intentionally narrower than a complete chronological engine.

The first implementation must answer a prior question: can the software retain what a source says, distinguish that from editorial and normalized representations, and report the precision actually supplied?

A clock that calculates quickly but overwrites the witness is not an acceptable clock.

**First rule:** Never overwrite the witness. A conversion, identification, or normalization is a linked downstream record—not a replacement for the source.

## 2. Implementation scope: version 0.1.0

The repository now contains an initial Python package under `clock/` and unit tests under `tests/`.

### 2.1 Files added

| File | Purpose |
|---|---|
| `clock/gua_w_clock.py` | Source-component validation, precision assessment, structured issue reporting, and JSON-compatible assessment output |
| `clock/__init__.py` | Marks the clock directory as a Python package |
| `clock/data/pap_berlin_13582.json` | Machine-readable source-preserving fixture for Elephantine dataset 100280 |
| `tests/test_clock_evidence.py` | Initial unit tests for evidence preservation and precision limits |

The core uses the Python standard library and requires no third-party package for the present functions.

### 2.2 What the core does

The function `assess_witness(record)` accepts a structured record and:
1. checks that a witness identifier is present;
2. checks that source date, transcription, and normalized date sections have the expected object shape;
3. rejects supplied numeric regnal-year, month, or day values that are not positive integers;
4. preserves missing date components as missing;
5. reports when no day is supplied;
6. reports missing source wording or missing source month information;
7. classifies the source's supported precision as day, month, regnal-year, or undetermined;
8. keeps source date components separate from normalized date components.

The function `assessment_to_dict(assessment)` returns a JSON-compatible representation. It explicitly reports `conversion_performed: false`.

The implementation does not modify the input record or fill missing values.

### 2.3 What the core does not do

Version 0.1.0 does not:
- identify a ruler or resolve competing historical identifications;
- select a calendar model;
- resolve month beginnings or day boundaries;
- calculate intercalation;
- assign a regnal year to an absolute year;
- calculate Julian or Gregorian dates;
- propagate probabilistic uncertainty;
- validate a historical chronology independently;
- claim a frozen full-model version.

These remain later tasks governed by Investigation 074. The current schema version identifies this small evidence core only.

## 3. First fixture: Pap. Berlin P. 13582

The first machine-readable fixture is `clock/data/pap_berlin_13582.json`, corresponding to Elephantine institutional dataset 100280.

It keeps the following representations distinct:

| Representation | Stored value |
|---|---|
| Source date components | Regnal year 35; month expression recorded as `ı͗bd 4 pr.t`; day absent |
| Published transcription | `ḥsb.t 35 ı͗bd 4 pr.t n pr-ꜥꜣ Tꜣrywš` |
| Translation | “35th regnal year, Phamuti of Pharaoh Dareios” |
| Catalogue normalization | Darius I; year 35; Pharmuthi; no day |
| Modern catalogue metadata | 16 July–14 August 487 BCE, stored separately and explicitly not treated as source wording or an independent test answer |
| Review limitations | Published transcription inspected; artifact image not inspected; independent sign-level collation not performed |

The fixture is not a claim that the papyrus has been independently read from its image. Its review fields preserve the distinction between the institutional published transcription and a future image-level collation.

### 3.1 Expected assessment

For this fixture, the core reports **month-level precision**, not day-level precision.

The source does not provide a day number. The catalogue's modern interval must not be used to manufacture one. This is the first direct implementation of the evidence limit established in Investigation 079.

## 4. Initial tests and observed result

Five unit tests were added:

| Test | Expected behavior |
|---|---|
| P. Berlin P. 13582 precision | Reports month precision, not exact-day precision |
| Source and normalized month separation | Retains `ı͗bd 4 pr.t` separately from “Pharmuthi” |
| No false conversion claim | Assessment explicitly states that no conversion was performed |
| Invalid day rejection | Rejects day zero |
| Complete day-bearing input | Allows day precision when a positive day is actually supplied |

**Execution command:**

```bash
python -m unittest discover -s tests -v
```

**Observed local test result:** 5 tests run; 5 passed.

This is a local Python test-harness result. A repository-hosted continuous-integration workflow and independent review have not yet been configured. The test result does not validate a calendar conversion because no conversion is implemented.

## 5. The first executable boundary

The initial code establishes a narrow but important boundary:

- a source date is not the same thing as a normalized date;
- a published transcription is not the same thing as an artifact image reading independently checked;
- a missing component is not a value waiting for the program to guess;
- a catalogue's modern date interval is not an independent ancient date witness;
- a precision label is not a conversion result.

This is not merely documentation. The code now checks and reports some of these distinctions.

The implementation remains deliberately conservative. It is better for the first version to report “month” than to display an unsupported exact day.

## 6. Architecture required next

The next stage must expand the single-record assessment into typed, linked records. The minimum entities are:

1. **Witness** — physical or textual source identity and its provenance.
2. **DateExpression** — exact date wording and component-level readings.
3. **Transcription** — editor, edition, line location, reading, variants, and review state.
4. **Translation** — translation text, translator/editor, and edition.
5. **Normalization** — proposed normalized month, ruler, era, or date label, with authority and rationale.
6. **HistoricalIdentification** — proposed ruler, place, event, alternatives, and evidence.
7. **CalendarModel** — region, period, month sequence, month-start rule, day boundary, year boundary, and intercalation policy.
8. **RegnalModel** — accession convention, year boundary, co-regencies, and evidence.
9. **ConversionOperation** — typed inputs, rule version, parameters, outputs, assumptions, and uncertainty contribution.
10. **CandidateResult** — one possible result with date scale, precision, dependencies, and unresolved questions.
11. **ReviewRecord** — reviewer, date, scope, decision, and limitations.

The records must be linked by typed relations such as quotes, transcribes, translates, normalizes, identifies, supports, assumes, derives-from, contradicts, tests, and supersedes.

A generic “related to” relation is insufficient because it hides the nature of the dependency.

## 7. Conversion engine: do not implement before its inputs are explicit

Investigation 074 established a visible operation sequence. The future engine must preserve that order:

1. Validate source expression.
2. Resolve or branch historical identifications.
3. Select a supported calendar model.
4. Resolve month identity.
5. Resolve regnal-year convention.
6. Establish month sequence and intercalation.
7. Establish day boundary and month start.
8. Calculate candidate date.
9. Propagate uncertainty.
10. Validate independently.
11. Render the result with its provenance.

The present version implements only a small part of Operation 1: structural checks on date components and a precision assessment. It does not claim to implement the full first operation, and it does not implement Operations 2–11.

Each future operation must be independently inspectable and tested. A calculation must not silently absorb a historical assumption.

## 8. Test strategy

The first five tests cover source-component validation and precision. The test suite must expand in layers.

### 8.1 Evidence-preservation tests

- source wording remains unchanged after assessment;
- normalized values never replace source values;
- missing values remain missing;
- conflicting readings can coexist;
- damaged or restored signs remain flagged;
- a catalogue date is never silently promoted to source wording.

### 8.2 Calendar and regnal tests

These tests must not be written as historical assertions until their model rules and source evidence are documented. They should include:
- month sequence and month-name mapping;
- month-start alternatives;
- day-boundary alternatives;
- year-boundary conventions;
- intercalary-month handling;
- accession-year and non-accession-year conventions;
- out-of-range model application;
- unresolved or competing identifications.

### 8.3 Conversion and uncertainty tests

- each operation records its inputs and outputs;
- multiple assumptions produce separate branches;
- uncertainty is not collapsed into a single preferred answer without justification;
- exact-day output is blocked when source precision does not support it;
- results identify the exact software and model versions used.

### 8.4 Reproducibility tests

- identical inputs and versions produce identical outputs;
- a changed rule creates a new result version;
- previous results remain traceable;
- the execution environment and test report are recorded.

## 9. Reproducibility and versioning

The current code declares schema version 0.1.0. This is not a frozen version of the full Biblical Time Clock.

Before a full model freeze, the repository must have:
- a declared Python/runtime support range;
- a machine-readable schema;
- versioned calendar and regnal model configurations;
- a conversion engine;
- a test suite covering the operations;
- a reproducible execution command;
- a continuous-integration result;
- a commit identifier for the tested code and configuration;
- an independent review record.

The current five passing tests establish only that the initial evidence-core tests pass in the local test harness.

## 10. The Four Questions applied recursively

### 1. What must AI ask to understand GUA-W?

What is the source witness? What does it state? Which parts are transcription, translation, or normalization? Which components are missing? What precision does the witness support? Which operations are performed by code, and which are still only specified in writing?

### 2. What is GUA-W revealing that helps AI understand?

The established order Author → Word → Creation → Witness directs attention to the source and its representations before a calculated result. The clock is downstream from the witness. It must make the path visible rather than conceal it.

### 3. What am I learning about what I am witnessing?

The first implementation can already distinguish a month-level source from a day-level source and preserve source and normalized month fields separately. It can also report that no conversion was performed. The code does not yet know how to calculate a historical date, and it must not pretend otherwise.

### 4. What am I learning about the Witness through what I am witnessing?

A software instrument can introduce its own errors: silent normalization, invented precision, hidden assumptions, overwritten readings, or false claims of validation. Those errors must be made detectable by design and tests.

## 11. The seven established GUA-W descriptors

| Descriptor | Application |
|---|---|
| **Structure** | The code separates source date, transcription, normalized date, assessment, and future conversion records. |
| **Framework** | Author → Word → Creation → Witness remains the governing order. |
| **Pattern** | Repeated source records can be assessed using the same explicit validation behavior. |
| **Constraint** | Missing day, uncertain reading, unsupported calendar, and absent model rules constrain what the software may report. |
| **Purpose** | The initial core preserves evidence and prepares a reproducible chronological instrument. |
| **Manifestation** | Executable code, machine-readable fixture, unit tests, and structured assessment output. |
| **Witness** | The software must retain the source's testimony and disclose every downstream transformation. |

No new descriptor is introduced.

## 12. Comparison audit

### Comparison question 1 — Same mechanism, similar relationship, or similar appearance?

| Comparison | Classification | Reason |
|---|---|---|
| Source date and normalized date | Different data roles | One records source testimony; the other records a later identification or normalization |
| Published transcription and image-level collation | Related but not identical | The transcription is an editorial representation; image collation is a separate review act |
| Precision assessment and calendar conversion | Different operations | Precision assessment describes source completeness; conversion calculates under a model |
| Five passing unit tests and historical validation | Different evidence | Software tests verify specified code behavior; they do not establish historical chronology |
| GUA-W descriptors and software data types | Comparison only | The common vocabulary can describe relationships, but does not make conceptual descriptors identical to programming constructs |

### Comparison question 2 — Does a boundary merely separate two regions, or can it participate in their relationship?

The key boundaries are source / transcription, transcription / translation, source / normalization, precision / conversion, specification / implementation, and unit test / historical validation. Each boundary requires an explicit relation and provenance. The code must not cross one invisibly.

## 13. Triple Constraint Law

### Constraint 1 — Biblical compliance

The software is an instrument for preserving and examining date witnesses. It does not alter KJV wording, dictate a reading of Scripture, or allow external chronology to rewrite a Biblical source.

**Status:** Preserved.

### Constraint 2 — Scientific coherence

The implementation has a narrow, stated scope. Its five unit tests passed locally. No calendar conversion, absolute-date result, or independent chronological validation is claimed.

**Status:** Initial evidence core implemented; broader model and validation remain pending.

### Constraint 3 — GUA-W consistency

Author → Word → Creation → Witness, the Four-Question Study Method, seven descriptors, two comparison questions, and Triple Constraint Law remain unchanged.

**Status:** No architectural change.

## 14. Findings

1. An executable Python source-preserving core now exists in the repository.
2. The core validates supplied date components, preserves missing components, separates source and normalized fields, and reports supported precision.
3. The P. Berlin P. 13582 fixture retains its published transcription, translation, catalogue normalization, modern-date metadata, and review limitations as distinct fields.
4. The core reports month-level precision for P. Berlin P. 13582; it does not invent a day.
5. Five initial unit tests were run locally and passed.
6. No historical calendar conversion is implemented.
7. No calendar or regnal model has yet been encoded or frozen.
8. A repository-hosted continuous-integration workflow and independent code review remain pending.
9. Version 0.1.0 is the evidence-core schema/version label, not a full Biblical Time Clock model release.

## 15. Next implementation actions

1. Expand the data model into typed witness, date-expression, transcription, translation, normalization, identification, model, operation, result, and review records.
2. Add explicit provenance relations and non-destructive revision history.
3. Add schema validation for machine-readable records.
4. Configure repository-hosted automated tests.
5. Define versioned calendar and regnal models from documented evidence before writing conversion calculations.
6. Implement the conversion pipeline operation by operation, with separate tests and uncertainty handling.
7. Record exact software, configuration, and test versions before any full model freeze.
8. Arrange independent review of both source records and software behavior.

## 16. Next investigation

**Investigation 081 — Schema and Provenance Graph: Typed Records for Witness, Date Expression, Identification, Calendar Rule, Regnal Rule, and Operation Log**

Investigation 081 should expand the initial evidence core into typed records and traceable relationships. It should preserve original wording, transcription, translation, normalization, identification, assumptions, review status, and revision history without overwriting earlier evidence.

Only after the provenance structure is established should calendar and regnal conversion models be added.

---

**The subject is investigated, and the Witness is investigated through the subject.**
