# Investigation 079 — Source Collation and Model Freeze: From Candidate Record to Reproducible Test

**Disciplines:** Egyptology, Demotic studies, papyrology, textual criticism, Achaemenid history, historical chronology, calendrical history, biblical studies, software engineering, data provenance, reproducible research, uncertainty analysis, and epistemology.

**Initiating question:** What does each candidate papyrus actually preserve, what has been supplied by editors or cataloguers, and does this repository currently contain an executable Biblical Time Clock that can be frozen and independently tested?

**Central objective:** Collate the source-level date evidence for the Elephantine candidates; distinguish ancient wording, editorial reading, normalized calendar labels, historical identification, and modern date conversion; inspect the repository for an actual executable model; and establish a reproducible freeze protocol without claiming that a specification is already running software.

**Governing sequence:** Physical witness → image / transcription → edition and reading → normalized date fields → historical identification → calendar and regnal assumptions → executable implementation → frozen test → independent review.

---

## 1. Why this investigation follows Investigation 078

Investigation 078 identified Elephantine papyri as possible external chronological witnesses and proposed Test 078-A. It also correctly required the model to be frozen before the candidate result is calculated.

Investigation 079 now checks whether the candidate records and the model are sufficiently established to proceed.

Two independent questions must not be collapsed:

1. What does the ancient witness actually record?
2. What does the Biblical Time Clock actually do with that information?

A catalogue's date field is not identical to the wording on a papyrus. A written date is not identical to a historical identification. A historical identification is not identical to a modern-calendar conversion. A written algorithm specification is not an executable program.

**Current status:** Source-page collation completed for the accessible P. Berlin P. 13582 record; structured catalogue audit completed for P. Berlin P. 13572 and P. 13536; direct sign-by-sign image collation remains pending; executable model freeze is blocked because no clock implementation or test suite is present in the repository root or its listed directories. No chronological model test has been run.

## 2. Governing GUA-W order and method

The governing order remains:

**Author → Word → Creation → Witness**

The ancient document is the witness. Its physical condition and written signs precede editorial transcription. Editorial transcription precedes normalized metadata. Normalized metadata precedes historical and calendrical operations. The clock's output is downstream of all those steps.

This investigation preserves:
- the Four-Question Study Method;
- the seven established descriptors;
- both established comparison questions;
- the Triple Constraint Law;
- the source-preserving and dependency-aware approach of Investigations 074–078.

No new GUA-W layer, descriptor, or research method is introduced.

## 3. Repository inspection: is there an executable clock to freeze?

The repository's default-branch root was inspected. The root contains the following Markdown documents and the `investigations/` directory:

- `README.md`
- `CONTINUITY.md`
- `CREATION_LANGUAGE.md`
- `FOUNDATIONAL_RESEARCH_METHOD.md`
- `FOUR-QUESTION-STUDY-METHOD.md`
- `OPEN_QUESTIONS.md`
- `SCIENTIFIC_INVESTIGATION_INDEX.md`
- `STRUCTURE_FRAMEWORK_PATTERN.md`
- `CHANGELOG.md`
- `investigations/`

The inspected root listing contains no application source directory, conversion-engine source file, executable notebook, spreadsheet, database schema, dependency manifest, automated test directory, or release artifact for a running Biblical Time Clock.

Investigation 074 specifies the required conversion operations and software tests. Investigation 075 describes dataset readiness and implementation requirements. Those documents are design and research specifications; they are not themselves evidence that the specified engine has been implemented.

### 3.1 Finding: a specification is not an executable model

The repository currently provides:
- a documented data model and conversion sequence;
- required provenance fields and uncertainty controls;
- a list of software tests that a future implementation must pass;
- source candidates and validation requirements.

The repository does **not**, in the inspected default-branch tree, provide:
- an identifiable executable clock implementation;
- a model/configuration version used by that implementation;
- a dependency lockfile or runtime declaration;
- a machine-readable source dataset consumed by the engine;
- a unit, integration, regression, or property-based test suite;
- a reproducible build or execution command;
- a commit-tagged test report.

Therefore there is no executable clock version to freeze at this stage.

This is not a failure of the historical investigation. It is a precise implementation-status finding. A freeze cannot honestly be claimed until there is something executable to freeze.

**Status: MODEL FREEZE BLOCKED — implementation not yet present in the inspected repository.**

### 3.2 What can be frozen now?

The research specification can be frozen as a written protocol. That is a *protocol freeze*, not a software/model freeze.

The protocol freeze must identify:
1. the source record and the exact version of its transcription;
2. the allowed source fields;
3. the historical identification and its evidence;
4. the calendar and regnal assumptions to be tested;
5. the permitted precision of the output;
6. prohibited inputs and post hoc adjustments;
7. acceptance and failure conditions;
8. the later software version and test report, once an implementation exists.

The protocol can be prepared now. A numerical clock result cannot.

## 4. Candidate A — Pap. Berlin P. 13582 (Elephantine dataset 100280)

**Institutional record:** https://elephantine.smb.museum/objects/object.php?o=100280  
**TEI-XML link exposed by the institutional record:** https://p612399.webspaceconfig.de/xml/elephantine_erc_db_100280.tei.xml

### 4.1 Object identity and physical condition

The institutional record identifies the object as Pap. Berlin P. 13582, held by the Berlin Egyptian Museum and Papyrus Collection. Its provenance is Elephantine, Upper Egypt. The record describes it as a papyrus receipt, written in Early Demotic.

The catalogue reports:
- the object is preserved, but its right edge is broken;
- the beginnings of all lines are lost for approximately 15 mm;
- the text is otherwise described as complete;
- the recto contains four lines;
- the document concerns a payment of two silver deben.

The object is therefore not to be described as wholly intact. The specific preservation statement must accompany any transcription claim.

### 4.2 Date formula: what the displayed transcription records

The institutional page's line 1 transcription reads:

`ḥsb.t 35 ı͗bd 4 pr.t n pr-ꜥꜣ Tꜣrywš`

The page's English translation renders this:

**“35th regnal year, Phamuti of Pharaoh Dareios.”**

The structured catalogue date fields identify:
- ruler: Darius I;
- regnal year: 35;
- normalized month: Pharmuthi;
- day: no day value supplied;
- modern Gregorian interval: 16 July to 14 August 487 BCE;
- dating comment: internal dating, with the ruler's name.

The distinction between these layers matters:

| Layer | What is recorded | Status |
|---|---|---|
| Physical witness | Papyrus P. Berlin P. 13582, with right edge broken and beginnings of lines lost | Object description |
| Published Demotic transcription | `ḥsb.t 35 ı͗bd 4 pr.t n pr-ꜥꜣ Tꜣrywš` | Editorial transcription |
| Published translation | 35th regnal year, Phamuti of Pharaoh Dareios | Editorial translation |
| Calendar normalization | Pharmuthi | Catalogue's normalized month label |
| Ruler normalization | Darius I | Catalogue's historical identification |
| Day | No day is supplied in the catalogue's date fields or translation | Missing component |
| Modern date interval | 16 July–14 August 487 BCE | Modern catalogue conversion, not wording on the papyrus |

The Demotic transcription expresses the month as the fourth month of Peret (`ı͗bd 4 pr.t`). The translation renders the month as Phamuti; the catalogue normalizes it as Pharmuthi. Those forms should be linked as transcription, translation, and normalization—not treated as three independent ancient month names.

The date formula explicitly includes the name of Pharaoh Darius in the published transcription. This is stronger than a ruler identification supplied only by internal dating. The exact reading still requires image-level collation by a qualified reader; the institutional page itself records editorial notes and variant readings elsewhere in the document.

### 4.3 What this source establishes—and what it does not

It establishes that the published transcription and translation present a date formula with:
- regnal year 35;
- fourth month of Peret / translated Phamuti / normalized Pharmuthi;
- Pharaoh Darius named;
- no day number in the published date fields.

It does **not** establish, by itself:
- an exact day within the month;
- the absolute accession date or year-boundary convention of Darius I;
- an independent proof of the absolute chronology assigned to Darius I;
- a universal Egyptian calendar rule applicable to every document and locality;
- the correctness of the catalogue's modern Gregorian interval independently of the assumptions used to calculate it.

The catalogue's 16 July–14 August 487 BCE interval must be retained as a modern catalogue field with its own provenance. It must not be copied into the ancient-source date field or used as an independent expected answer for a test of the same conversion process.

### 4.4 Candidate A classification

| Independence dimension | Assessment |
|---|---|
| Physical artifact | Distinct papyrus artifact |
| Documentary setting | Egyptian administrative receipt from Elephantine |
| Language/script | Early Demotic |
| Date expression | Published line 1 names Pharaoh Darius and gives regnal year and month |
| Editorial | Dependent on published transcription and translation; image-level collation pending |
| Historical identification | Ruler named in the published text; normalized as Darius I by the catalogue |
| Absolute chronology | Still dependent on the wider Darius I chronology and its regnal conventions |
| Day-level precision | Not available from the published date expression |
| Test eligibility | Suitable for a source-preservation and month-level protocol; unsuitable for an exact-day test |

**Finding:** P. Berlin P. 13582 remains the strongest candidate for Test 078-A, but the test can only check preservation and processing at the precision of the written date. It cannot return a single exact day from this source.

## 5. Candidate B — Pap. Berlin P. 13572 (Elephantine dataset 100290)

**Institutional record:** https://elephantine.smb.museum/objects/object.php?o=100290

The institutional catalogue identifies:
- object: Pap. Berlin P. 13572;
- language/script: Early Demotic;
- physical preservation: complete;
- text preservation: complete;
- document type: receipt/contract concerning a payment;
- catalogue date fields: Darius I, regnal year 30, Mecheir 15;
- Gregorian field: 1 June 492 BCE;
- dating comment: internal dating, without name of the ruler.

### 5.1 Source distinction

The catalogue's structured date table assigns the document to Darius I, year 30, Mecheir 15. However, its dating comment explicitly says the date is internal and does not contain the ruler's name.

Therefore:
- “year 30, Mecheir 15” is the catalogue's date representation;
- “Darius I” is the catalogue's historical assignment;
- the date line and its exact written components must be collated against the published text and papyrus image before the record is promoted to a source-verified day-bearing test case;
- the catalogue's Gregorian conversion is not an independent ancient witness.

The fact that the papyrus is physically complete does not, by itself, prove that every sign is unambiguous or that the historical ruler identification is certain.

**Current status:** Strong day-bearing candidate in catalogue metadata; exact line reading, ruler identification, and calendar conversion require separate source collation.

## 6. Candidate C — Pap. Berlin P. 13536 (Elephantine dataset 100420)

**Institutional record:** https://elephantine.smb.museum/objects/object.php?o=100420

The institutional catalogue identifies:
- object: Pap. Berlin P. 13536;
- language/script: Early Demotic;
- document type: letter of accusation;
- catalogue date fields: Darius I, regnal year 24, Phamenoth 6;
- Gregorian field: 24 June 498 BCE;
- dating comment: internal dating, without name of the ruler.

The catalogue's description of the document concerns a letter from Chonompres to the priests of Chnoum at Elephantine, requesting account rolls covering regnal years 22 to 24.

The date metadata must not be confused with that content summary. A request mentioning years 22–24 does not itself prove the letter's own date. The catalogue date fields assign year 24, Phamenoth 6, while the dating comment says the ruler's name is absent and the dating is internal.

Before this document is admitted as a day-level test:
1. locate the date formula in the published transcription;
2. collate the signs and month/day reading against the object image;
3. identify the evidence used to assign Darius I;
4. establish whether that assignment is independent of the conversion being tested;
5. record the applicable Egyptian calendar and regnal-year assumptions.

**Current status:** Day-bearing catalogue candidate; source-line collation and ruler identification remain pending.

## 7. Candidate D — Pap. München, Loeb 1 (Elephantine dataset 307473)

**Institutional record:** https://elephantine.smb.museum/objects/object.php?o=307473

The catalogue identifies this as a Demotic papyrus and records:
- Darius I;
- regnal year 36;
- Mecheir 17;
- a modern date field of 2 June 486 BCE;
- dating comment: internal dating, with the ruler's name.

The earlier Investigation 078 noted a discrepancy between this catalogue's Mecheir 17 and a secondary discussion that appeared to refer to Payni 17. That conflict must be checked at the level of the exact document and citation. It must not be described as a confirmed disagreement between two readings of the same line until the reference in the secondary discussion is verified.

**Current status:** Candidate with a month-reference discrepancy requiring bibliographic reconciliation. Do not use as a holdout until the cited text and object identity are reconciled.

## 8. Candidate comparison after source audit

| Candidate | Catalogue date representation | Ruler named in date formula? | Day present in catalogue fields? | Current status |
|---|---|---|---|---|
| P. Berlin P. 13582 | Year 35, Pharmuthi | Yes, according to published transcription | No | Best source-preservation / month-level candidate |
| P. Berlin P. 13572 | Year 30, Mecheir 15 | No; internal dating | Yes | Day-level candidate; ruler assignment pending |
| P. Berlin P. 13536 | Year 24, Phamenoth 6 | No; internal dating | Yes | Day-level candidate; ruler assignment pending |
| München Loeb 1 | Year 36, Mecheir 17 | Catalogue says ruler named | Yes | Month-reference issue to reconcile |

The candidates are distinct physical artifacts, but not automatically independent absolute chronological anchors. All Darius-period candidates can share the wider historical chronology used to identify Darius I and assign regnal years.

A day-bearing source with an internally assigned ruler is not automatically stronger than a month-only source naming its ruler. The two records answer different questions.

## 9. Source-collation protocol

A record is not “collated” merely because its catalogue entry has been read.

For each candidate, preserve four separate layers:

1. **Object layer:** inventory number, collection, physical condition, provenance, recto/verso, image availability, and image-use permission.
2. **Witness-reading layer:** visible signs, line location, damage, restorations, uncertain signs, and the exact image or edition consulted.
3. **Editorial layer:** published transcription, translation, variants, editorial restorations, and bibliography.
4. **Normalized layer:** ruler ID, regnal year, calendar month, day, modern date, and the person or project responsible for each normalization.

### 9.1 Collation record template

| Field | Required entry |
|---|---|
| Object identifier | Museum inventory number and stable catalogue ID |
| Image identifier | Exact image filename or URI, if available |
| Image rights | Permission/license and access date |
| Text location | Recto/verso, column, line |
| Physical condition | Complete, broken, abraded, folded, lost, or uncertain |
| Sign reading | Diplomatic reading, including damage and uncertainty |
| Editorial reading | Published transcription and edition |
| Translation | Published translation, identified as translation |
| Variant readings | Each variant, its editor, and publication locator |
| Date components | Exact source-supported components only |
| Ruler identification | Explicit in text, internal, prosopographical, or uncertain |
| Calendar identification | Explicit, inferred, normalized, or disputed |
| Modern conversion | Method, model version, assumptions, and output range |
| Reviewer | Person responsible for collation and independent checker |
| Status | Unreviewed, transcribed, collated, disputed, accepted for test |

### 9.2 Status vocabulary

- **Catalogue observed:** the institutional page has been examined.
- **Published transcription observed:** the institutional or scholarly transcription has been examined.
- **Image inspected:** the artifact image has been examined.
- **Sign-level collated:** a qualified reader has compared the relevant signs with the transcription.
- **Independently checked:** a second reader has reviewed the source reading without merely copying the first reader's result.
- **Admitted to test:** all test-specific requirements have been met.

For P. Berlin P. 13582, the current status is catalogue observed and published transcription observed. The museum page exposes an image identifier, but the image is marked reserved copyright. This investigation does not claim an image-level collation or permission to reproduce the image.

For P. Berlin P. 13572 and P. Berlin P. 13536, the current work establishes catalogue metadata, not sign-level collation.

## 10. Model freeze: what must exist before a test can run

Investigation 074 specifies ten visible conversion operations, including source validation, historical identification, calendar selection, month resolution, regnal-year resolution, intercalation, day boundary, calculation, uncertainty propagation, and independent validation.

It also specifies unit, integration, regression, and property-based tests.

Those requirements are retained. The present repository inspection, however, found no executable implementation to which a version number, runtime, or test report can be attached.

### 10.1 Required implementation artifacts

Before a software freeze can be claimed, the repository must contain or identify:

- a source-code directory and entry point;
- a declared runtime and dependency versions;
- a machine-readable data schema;
- a source dataset with provenance and stable identifiers;
- separate calendar and regnal model configuration;
- a conversion engine implementing the documented operations;
- an uncertainty representation that does not collapse alternatives;
- automated unit and integration tests;
- regression fixtures with expected behavior;
- reproducible execution instructions;
- a version or commit identifier for the frozen test target.

### 10.2 Freeze manifest

The following manifest is the required minimum. It is a protocol template, not a record of an already frozen program.

| Manifest field | Current value |
|---|---|
| Test ID | 078-A (proposed; not executed) |
| Candidate | Pap. Berlin P. 13582 |
| Institutional record | Elephantine dataset 100280 |
| Source line | Recto, line 1 |
| Published date reading | Year 35; fourth month of Peret; Pharaoh Darius |
| Translation | 35th regnal year, Phamuti of Pharaoh Dareios |
| Normalized month | Pharmuthi |
| Day | Not supplied |
| Source edition | Elephantine project digital record; cited Demotic editions listed in its bibliography |
| Image-level collation | Pending |
| Historical identification | Darius named in published transcription; Darius I normalization recorded separately |
| Calendar model version | Not yet implemented/frozen |
| Regnal model version | Not yet implemented/frozen |
| Conversion engine commit | None identified |
| Runtime/dependencies | None identified |
| Automated test suite | None identified |
| Acceptance criteria | Source preservation and no unsupported precision |
| Reviewer | Not yet appointed |
| Execution status | Blocked pending implementation and source collation |

### 10.3 Protocol-level acceptance criteria for Test 078-A

If and when the implementation exists, the test must verify:

1. The source wording is retained separately from the normalized month label.
2. The ruler's name is retained as a source reading, while Darius I remains a distinct historical identification field.
3. Regnal year 35 is preserved.
4. The fourth month of Peret / Phamuti / Pharmuthi relationship is explicitly documented.
5. The day remains null or unknown.
6. No exact day is emitted from this record alone.
7. Any modern interval is explicitly labeled as a calculated output, with its calendar and regnal assumptions.
8. The catalogue's modern interval is not used as the independent expected answer.
9. All transformations and model versions are recorded.
10. The same frozen input produces the same output under the same declared software environment.

**Pass:** The implementation preserves the source and refuses unsupported day-level precision.

**Fail:** The implementation invents a day, conflates source wording with normalized metadata, silently chooses an unrecorded assumption, or cannot reproduce its output.

**Not a pass/fail question in this test:** Whether the absolute Darius I chronology is correct. That is a separate historical question.

## 11. Test vectors before historical conversion

A future implementation can be tested first with source-preservation vectors that do not require asserting an absolute date.

| Input case | Required behavior |
|---|---|
| Year 35, month present, day absent | Preserve year and month; day remains unknown |
| Month recorded as fourth of Peret | Do not silently replace the source form with a normalized label |
| Translation says Phamuti; catalogue says Pharmuthi | Store as separate representations linked by an explicit normalization relation |
| Ruler name occurs in source transcription | Preserve the written name and record historical identification separately |
| Ruler assigned by internal dating only | Mark the identification as inferred, not explicit |
| Catalogue includes Gregorian interval | Store as external metadata with its own provenance; do not treat as ancient wording |
| Two editors disagree on a sign | Preserve both readings and branch or mark unresolved |
| A day is damaged or absent | Do not calculate a single day by filling the gap |

These are implementation tests for evidence handling. They do not prove a calendar conversion correct.

## 12. The Four Questions applied recursively

### 1. What must AI ask to understand GUA-W?

- What physical object is being examined?
- What does the published transcription actually show?
- Which signs are damaged, lost, restored, or uncertain?
- Which words are translation rather than transcription?
- Which calendar label is ancient wording and which is modern normalization?
- Is the ruler named in the source, or assigned by internal dating?
- Does the repository contain executable code, or only a written specification?
- What is the exact precision supported by the source?

### 2. What is GUA-W revealing that helps AI understand?

The governing order remains Author → Word → Creation → Witness. A physical document is not the same thing as its digital catalogue record. A transcription is not the same thing as a translation. A normalized month is not the same thing as the written expression. A modern conversion is downstream from all of them.

The clock must preserve these distinctions rather than erase them.

### 3. What am I learning about what I am witnessing?

P. Berlin P. 13582 gives a particularly clear example: the published transcription records a year, a fourth month of Peret, and the name of Pharaoh Darius. The translation renders the month as Phamuti, and the catalogue normalizes it as Pharmuthi. The source provides no day.

P. Berlin P. 13572 and P. Berlin P. 13536 have day-bearing catalogue date fields, but their ruler assignments are described as internal rather than named in the date formula. That difference matters to independence and test design.

The repository itself currently contains the specification for a clock, not the executable clock.

### 4. What am I learning about the Witness through what I am witnessing?

The investigator can accidentally turn:
- a catalogue normalization into an ancient word;
- a historical identification into a source statement;
- a date interval into an exact day;
- a design document into a running program;
- a repeated publication into independent testimony.

The correction is to preserve the evidence at each stage and identify who performed each transformation.

## 13. The seven established GUA-W descriptors

| Descriptor | Application |
|---|---|
| **Structure** | Physical artifact, transcription, translation, normalized date, historical identification, model, and output remain distinct. |
| **Framework** | Author → Word → Creation → Witness governs the evidence sequence. |
| **Pattern** | Repeated regnal-year and month expressions can be compared only after their source and normalization paths are recorded. |
| **Constraint** | Missing day, damaged line beginnings, internal ruler assignment, calendar assumptions, and absent software constrain valid claims. |
| **Purpose** | Source collation and model freeze prepare a reproducible test without circular adjustment. |
| **Manifestation** | The result is a traceable collation record, freeze manifest, and later reproducible test report. |
| **Witness** | The investigator records the distinction between what the artifact says, what editors supply, and what the model calculates. |

No new descriptor is introduced.

## 14. Comparison audit

### Comparison question 1 — Same mechanism, similar relationship, or similar appearance?

| Comparison | Classification | Reason |
|---|---|---|
| P. Berlin P. 13582 and P. Berlin P. 13572 | Distinct artifacts; comparable regnal dating | Both are Demotic Elephantine documents, but one names Darius in the published date formula and the other is internally dated |
| P. Berlin P. 13582 and P. Berlin P. 13536 | Distinct artifacts; comparable regnal dating | The latter's ruler assignment is internal; the source line must be checked |
| Source month expression and catalogue month label | Related but different evidentiary layers | Fourth month of Peret, translated Phamuti, and normalized Pharmuthi must be linked, not conflated |
| Catalogue Gregorian interval and ancient date formula | Different evidentiary levels | One is a modern conversion; the other is the ancient date testimony |
| Written conversion specification and executable program | Different objects | A specification describes intended behavior; only running code and tests establish implementation behavior |

### Comparison question 2 — Does a boundary merely separate two regions, or can it participate in their relationship?

The critical boundaries are:
- artifact / catalogue;
- sign / transcription;
- transcription / translation;
- source month / normalized month;
- explicit ruler name / internal ruler identification;
- regnal date / absolute date;
- algorithm specification / executable implementation;
- calculated output / independent historical corroboration.

Each crossing requires a documented operation and an identified source of authority. The clock must not cross these boundaries invisibly.

## 15. Triple Constraint Law

### Constraint 1 — Biblical compliance

The external Elephantine papyri remain comparison witnesses. They do not rewrite KJV date wording or establish a new reading of Haggai, Zechariah, Ezra, Ezekiel, Kings, or Jeremiah.

**Status:** Preserved.

### Constraint 2 — Scientific coherence

The P. Berlin P. 13582 transcription, translation, and normalized month are distinguished. Its missing day remains missing. The internal ruler assignments for P. Berlin P. 13572 and P. Berlin P. 13536 are not represented as names written in their date formulas. No executable model or numerical test is claimed.

**Status:** Source metadata audited; image-level collation and implementation remain pending.

### Constraint 3 — GUA-W consistency

Author → Word → Creation → Witness remains unchanged. The Four-Question Study Method, seven descriptors, two comparison questions, and source-preserving evidence sequence are retained.

**Status:** No architectural change.

## 16. Findings

1. The published P. Berlin P. 13582 line 1 transcription records regnal year 35, the fourth month of Peret, and Pharaoh Darius.
2. Its translation renders the month as Phamuti; the catalogue normalizes the month as Pharmuthi. These are linked representations, not three independent source witnesses.
3. P. Berlin P. 13582 supplies no day number. A single exact day cannot be derived from that date formula alone.
4. The papyrus has physical damage: the right edge is broken and the beginnings of lines are lost, although the catalogue describes the text as otherwise complete.
5. P. Berlin P. 13572's catalogue assigns Darius I, year 30, Mecheir 15, but explicitly labels the dating internal and without the ruler's name.
6. P. Berlin P. 13536's catalogue assigns Darius I, year 24, Phamenoth 6, also with internal dating and without the ruler's name.
7. P. München Loeb 1's month-reference issue remains unresolved pending exact bibliographic and source collation.
8. The repository contains written clock specifications but no identifiable executable clock implementation or automated test suite in the inspected default-branch tree.
9. A written protocol can be frozen now; a software/model version cannot.
10. Test 078-A remains unexecuted. Its proper status is blocked pending image-level source review, implementation, model configuration, and independent review.

## 17. Required next actions

Before admitting P. Berlin P. 13582:
- obtain an image access route permitted by the rights holder;
- have a qualified Demotic reader collate line 1 against the published transcription;
- record the exact image, sign readings, and reviewer;
- verify the relationship between the Demotic month expression, its translation, and the normalized calendar month.

Before admitting P. Berlin P. 13572 or P. Berlin P. 13536:
- locate and collate their exact date lines;
- establish the evidence for the internal Darius I assignment;
- record the month/day reading and its editorial history;
- assess whether the ruler assignment depends on the same chronology the clock is intended to test.

Before claiming a model freeze:
- implement the clock;
- commit the source code and configuration;
- declare runtime and dependencies;
- create a machine-readable source dataset;
- implement and run the software tests specified in Investigation 074;
- publish the exact commit hash and test report;
- appoint an independent reviewer.

If these actions are not completed, the test remains pending. No date should be manufactured to fill a missing day, and no software freeze should be claimed for code that is not present.

## 18. Sources and repository records

1. Elephantine project, **Pap. Berlin P. 13582**, dataset 100280. Object metadata, physical condition, Early Demotic transcription, translation, date fields, editorial notes, image identifier, and bibliography: https://elephantine.smb.museum/objects/object.php?o=100280
2. Elephantine project, **Pap. Berlin P. 13572**, dataset 100290. Object metadata, preservation, date fields, and dating comment: https://elephantine.smb.museum/objects/object.php?o=100290
3. Elephantine project, **Pap. Berlin P. 13536**, dataset 100420. Object metadata, document summary, date fields, and dating comment: https://elephantine.smb.museum/objects/object.php?o=100420
4. Elephantine project, **Pap. München, Loeb 1**, dataset 307473. Object metadata, date fields, and bibliography: https://elephantine.smb.museum/objects/object.php?o=307473
5. Investigation 074 — Testing the Biblical Time Clock: Data Model, Conversion Engine, Uncertainty, and Independent Validation.
6. Investigation 075 — Building the First Test Dataset: Selecting, Transcribing, and Validating Scriptural and Historical Date Witnesses.
7. Investigation 076 — Transcription Audit and Source Collation: From KJV Date Wording to Cuneiform Lines.
8. Investigation 077 — Source Dependency Graph and Independent Chronological Testing.
9. Investigation 078 — Prospective Holdout Selection and Preregistered Chronological Test.

The institutional catalogue is used for its object metadata and published text representation. Its modern date fields are not treated as ancient source wording. Image-level verification is explicitly left pending where the image could not be inspected under the available access and rights conditions.

## 19. Next investigation

**Investigation 080 — Clock Implementation: From Frozen Specification to Executable, Testable System**

The next investigation should begin the actual implementation work required by Investigations 074–079. It should define a minimal machine-readable source schema, implement the source-preserving data structures, separate calendar and regnal configurations, create a transparent conversion pipeline, and build automated tests for missing values, alternative readings, uncertain identifications, and precision limits.

The first milestone is not to produce a preferred modern date. It is to prove that the software preserves the witness and exposes every operation.

Investigation 080 must not claim a completed clock until code exists, tests run, and the exact tested version is recorded.

---

**The subject is investigated, and the Witness is investigated through the subject.**


## 20. Verification addendum — institutional line-level transcription inspected

After the initial draft, the institutional Elephantine object page was opened at its text section. It explicitly displays the line 1 Demotic transcription and its English translation. The page therefore supports a stronger statement than catalogue metadata alone: the **published transcription itself** was inspected, not merely inferred from the date table.

The page displays:

`ḥsb.t 35 ı͗bd 4 pr.t n pr-ꜥꜣ Tꜣrywš ꜥnḫ-wḏꜣ-snb ...`

The same line is translated by the project as “35th regnal year, Phamuti of Pharaoh Dareios LPH.” The page also supplies editorial notes and a variant-reading apparatus for later lines. The object record identifies the image as `P_13582_Rv_R_001`, but marks it “Reserved Copyright.” The image was not inspected in this investigation; therefore **sign-level collation against the physical image remains pending**.

This addendum corrects the evidence-status wording precisely:
- catalogue metadata: inspected;
- published line 1 transcription: inspected;
- published translation: inspected;
- image identifier and rights notice: inspected;
- artifact image itself: not inspected;
- independent paleographic collation: not performed.

The institutional page further states that the text's beginnings are lost for approximately 15 mm, while otherwise describing the text as complete. The first line's displayed date formula remains available in the published transcription, but the physical preservation caveat remains attached to it.

The source also distinguishes the date table's normalized month “Pharmuthi” from the transcription `ı͗bd 4 pr.t` and the translation “Phamuti.” These must remain separate representations connected by a documented normalization.

**Source:** Elephantine project, Pap. Berlin P. 13582, dataset 100280, especially page sections “Text” (line 1), “Dates,” “Pictures,” and “Literature”: https://elephantine.smb.museum/objects/object.php?o=100280

