# Investigation 078 — Prospective Holdout Selection and Preregistered Chronological Test

**Disciplines:** Biblical studies, Egyptian chronology, Demotic studies, Aramaic studies, Achaemenid history, Assyriology, calendrical history, textual criticism, historical astronomy, data provenance, model validation, statistics, and epistemology.

**Initiating question:** Can the Biblical Time Clock's chronological rules be tested against a source record that was not used to construct or tune those rules, while preserving the source's own date wording and all dependencies required to interpret it?

**Central objective:** Establish a prospective holdout protocol, identify candidate external records outside the initial dataset, audit their source paths, select a candidate only at the level its evidence can support, and preregister a test that cannot be adjusted after the result is known.

**Governing sequence:** Source witness → source transcription → identification → dependency review → frozen model and acceptance criteria → test execution → result and uncertainty → independent review.

---

## 1. Why this investigation follows source dependency mapping

Investigation 077 established that document count is not witness count. Several publications can represent one ancient artifact; a modern calculation can depend on the same transcription as another calculation; and two apparently separate chronological claims can share an upstream assumption.

Investigation 078 now asks whether a source outside the original construction set can test the model.

The distinction is essential:

- **Construction evidence** helps create the data model or chronological hypothesis.
- **Calibration evidence** sets or adjusts model parameters.
- **Development evidence** is used while correcting the model.
- **Holdout evidence** is reserved for testing a frozen model.
- **External review** checks the result without changing the test after seeing it.

A source already used to design or tune a model cannot become an untouched blind holdout for that same model version.

This investigation does not claim that a complete, executable Biblical Time Clock has already been frozen. Investigations 067–077 define its source, calendrical, regnal, conversion, uncertainty, and provenance requirements. The repository must still identify a specific software/model version and complete parameter manifest before a numerical holdout test can be run.

**Current status:** Candidate selection and preregistration design. No chronological test result is claimed.

## 2. Governing order and research method

The established order remains:

**Author → Word → Creation → Witness**

The clock is a derivative instrument. It receives date testimony, records the operations performed upon it, and displays results with their assumptions. It does not originate the source date or overrule it.

This investigation preserves:
- the Four-Question Study Method, applied recursively;
- the seven established GUA-W descriptors;
- both standing comparison questions;
- the Triple Constraint Law;
- the source-preserving data model and dependency graph established in Investigations 074–077.

No new GUA-W layer, descriptor, or research method is introduced.

## 3. What qualifies as a holdout?

A candidate record is not a holdout merely because it is new to a spreadsheet or comes from a different website.

It must satisfy all of the following:

1. **Source identity:** The underlying physical or textual witness is identifiable.
2. **Source accessibility:** Its date expression can be checked against a reliable transcription, edition, image, or artifact.
3. **Prior-use audit:** It was not used to construct, calibrate, or revise the model version being tested.
4. **Dependency audit:** Its source, edition, transcription, identification, and date conversion are mapped.
5. **Test relevance:** It contains the kind of date information required by the stated test.
6. **Frozen rules:** The model version, inputs, assumptions, and acceptance criteria are fixed before the test result is computed.
7. **Uncertainty policy:** Missing, damaged, disputed, or incomplete date components are handled by rules fixed in advance.
8. **Reviewability:** Another researcher can reproduce the test from the cited source and frozen manifest.

A candidate can be independent in one dimension and dependent in another. The test must state which kind of independence it needs.

### 3.1 Holdout categories

| Category | Meaning | Permitted claim |
|---|---|---|
| Blind holdout | Exact test data are withheld from the model builder until model and criteria are frozen | Strongest prospective test, if custody and selection are documented |
| Sealed prospective test | Candidate is known, but its test fields are locked and not used for model adjustment; an independent custodian can release them after freeze | Prospective validation, not necessarily blind to every investigator |
| Known prospective test | Investigator has seen the source, but the source has not been used to build or tune the frozen model | A useful test of a frozen model; do not call it blind |
| Development comparison | Source has already influenced design, calibration, or correction | Development evidence only |
| Historical comparison | Previously discussed or published comparison with known result | Context and diagnostic evidence, not a new holdout |

The repository's earlier Babylonian, Assyrian, and Scriptural records are known comparisons for the present research sequence. They must not be relabeled as untouched holdouts.

## 4. Candidate search: a different documentary environment

The initial dataset contains:
- KJV date statements from Haggai, Zechariah, Ezra, Ezekiel, Kings, and Jeremiah;
- Babylonian Chronicle 5 / BM 21946;
- astronomical diary VAT 4956;
- the Assyrian Eponym Chronicle and K. 51.

A useful candidate should not merely be another publication of one of those artifacts. It should introduce a distinct documentary witness and, where possible, a different administrative and calendrical environment.

The Persian-period documents from Elephantine in Egypt provide a promising candidate class. They include Demotic and Aramaic papyri, everyday legal and administrative records, and dates expressed in relation to Persian kings and Egyptian or Babylonian calendar forms.

Bob Becking's study of the Aramaic Elephantine documents notes that both Egyptian and Babylonian calendars were used and that equations between the systems were often recorded. This makes the collection relevant to calendar comparison, but it also warns that calendar identity cannot be assumed from the place of discovery alone.

### 4.1 Candidate A — Papyrus Berlin P. 13582

**Object:** Pap. Berlin P. 13582  
**Repository identifier:** Elephantine project dataset 100280  
**Find location/provenance:** Elephantine, Upper Egypt  
**Language/script:** Early Demotic  
**Document type:** Receipt for payment  
**Date expression:** The published transcription reads, in line 1, the 35th regnal year, month Pharmuthi, of Pharaoh Darius.  
**Named ruler:** Darius is explicitly present in the date formula.  
**Day:** No day number is supplied in the date expression displayed by the edition.  
**Textual condition:** The museum catalogue describes the papyrus as complete as an object, with the right edge broken; it states that the beginning of each line is lost, while the text is otherwise complete. The date formula is presented in the published transcription and translation.

The published text records a payment receipt involving two silver deben and the Chnum temple administration. The date line is direct evidence for the written regnal-year and month expression. It does not state a modern Julian or Gregorian date.

Primary institutional record:
https://elephantine.smb.museum/objects/object.php?o=100280

The page provides:
- object identity and collection information;
- provenance and physical description;
- Demotic transcription and English translation;
- the date formula in line 1;
- variant readings and editorial notes;
- bibliographic references to Martin, Porten, Zauzich, and the Demotic document bibliography.

**Why this candidate is valuable:** It is a separate Egyptian documentary witness, in Demotic, rather than another edition of BM 21946, VAT 4956, or K. 51. It names Darius and preserves a regnal-year expression and Egyptian month name.

**What it can test:** A frozen model may test whether its independently specified Darius I regnal-year and Egyptian calendar framework can place the written expression within the expected calendar interval, without replacing the original wording.

**What it cannot test by itself:**
- an exact day of the month, because the date expression shown does not give one;
- the correctness of every Darius I regnal-year boundary;
- an absolute year independently of the historical identification and external chronology of Darius I;
- the biblical meaning of Haggai, Zechariah, or Ezra;
- a full calendar conversion for every Persian-period community.

**Preliminary independence classification:**  
- Physical: separate artifact from the initial Babylonian and Assyrian artifacts — established at the object-identity level.
- Documentary/language: Demotic administrative text, distinct from the initial cuneiform records and the KJV display text — established.
- Editorial: the public transcription is an edited digital representation; exact sign-by-sign collation against the papyrus remains pending.
- Historical identification: Darius is named, but identification as Darius I is an editorial/historical identification that must be supported and separately recorded.
- Absolute chronology: not independent of the broader Achaemenid regnal chronology used to assign Darius I's absolute reign.
- Day-level calendar test: not eligible because the day is absent.

**Classification:** A strong *known prospective candidate* for a regnal-year/month-level test after the model is frozen; not a blind absolute-date holdout and not a day-level conversion test.

### 4.2 Candidate B — Papyrus Berlin P. 13489 / TAD B.5.1 / Porten B47

The Elephantine project catalogue identifies Pap. Berlin P. 13489 as a Darius I regnal-year 27 document, and cites the published Aramaic document collections, including TAD B.5.1 and Porten's B47.

Institutional record:
https://elephantine.smb.museum/objects/object.php?o=100730

The record is potentially valuable because it belongs to a different documentary and linguistic setting from the Demotic receipt P. 13582. However, the date representation and the relationship between its Egyptian date expression, the regnal-year formula, and modern conversion must be collated directly from the papyrus and critical edition before it is admitted.

A secondary discussion reports that B47 is dated to Darius I's year 27 and discusses an Egyptian date. That discussion is a discovery aid, not a substitute for direct source collation.

**Current classification:** Candidate requiring source-level collation. Not yet admitted to the test set. Do not import the catalogue's Gregorian conversion as a source fact. The Elephantine project's broader catalogue identifies other Darius I documents with day-bearing dates, including P. Berlin P. 13572 and P. Berlin P. 13536; those remain separate candidates with ruler-identification caveats.

### 4.3 Candidate C — Papyrus München, Loeb 1

The Elephantine catalogue identifies Pap. München, Loeb 1 as a Darius I year 36 document and supplies a day/month assignment. The academic discussion by Bob Becking also refers to PLoeb 1 and quotes a year-36 Payni 17 time reference.

These descriptions do not agree at the level of month designation: the catalogue result identifies Mecheir 17, while Becking's discussion gives Payni 17. This may reflect a different text reference, editorial reading, or catalogue association; it must not be silently harmonized.

Institutional record:
https://elephantine.smb.museum/objects/object.php?o=307473

Academic discussion:
Bob Becking, “Time and Space in the Aramaic Documents from Elephantine,” in *Chronoi – Topoi*, especially the discussion of the Demotic document PLoeb 1.

**Current classification:** Excluded from the initial holdout until the object identity, edition reference, and month reading are reconciled. The disagreement itself is a useful source-audit finding.

### 4.5 Additional day-bearing candidates: useful, but not yet admitted

The institutional catalogue also identifies two Demotic documents with day-bearing Egyptian dates assigned to Darius I:

- **Pap. Berlin P. 13572**, dataset 100290: the catalogue assigns regnal year 30, Mecheir 15, Darius I. Its dating comment says “internal dating, without name of the ruler.” The document's date therefore supplies a day, month, and year expression, but the identification of the ruler is not explicit in the date line as represented by the catalogue. Object record: https://elephantine.smb.museum/objects/object.php?o=100290
- **Pap. Berlin P. 13536**, dataset 100420: the catalogue assigns regnal year 24, Phamenoth 6, Darius I, again with the comment “internal dating, without name of the ruler.” Object record: https://elephantine.smb.museum/objects/object.php?o=100420

These are promising candidates for a future day-level test, but the catalogue's normalized ruler assignment must not be confused with an explicit ruler name in the source. Before admission, inspect the document, its publication, the date formula, the basis for assigning Darius I, and the calendar conversion independently. Until then, classify both as **candidate; ruler identification and source collation pending**.

This distinction improves the candidate search: P. Berlin P. 13582 is strongest for an explicitly named Darius and month-level source-preservation test, while P. Berlin P. 13572 and P. 13536 may be stronger for day-level testing if their ruler identifications and readings are independently established.

### 4.4 Candidate comparison

| Candidate | Distinct artifact? | Date detail available | Main limitation | Current status |
|---|---|---|---|---|
| Berlin P. 13582 | Yes | Darius year 35; Pharmuthi; no day | No day; absolute Darius chronology remains an upstream dependency | Provisional known prospective candidate |
| Berlin P. 13489 / B47 | Yes | Darius year 27; date details need direct collation | Source-to-calendar mapping not yet fully audited | Candidate pending |
| München Loeb 1 | Yes | Catalogue and scholarly discussion differ on month | Identity/reading conflict unresolved | Excluded pending reconciliation |\n| Berlin P. 13572 | Yes | Darius year 30; Mecheir 15 in catalogue | Catalogue says ruler identification is internal, not named in date line | Candidate; collation and ruler identification pending |\n| Berlin P. 13536 | Yes | Darius year 24; Phamenoth 6 in catalogue | Catalogue says ruler identification is internal, not named in date line | Candidate; collation and ruler identification pending |

The candidate set must remain small and source-auditable. A large set of uncollated dates would create the appearance of statistical strength without establishing what the documents actually say.

## 5. Dependency closure for the leading candidate

For Pap. Berlin P. 13582, the current evidence path is:

~~~text
Papyrus Berlin P. 13582
        |
        v
Elephantine museum / project object record
        |
        v
Demotic transcription and translation
        |
        +------> Editorial reading / variant notes
        |
        v
Date expression:
Year 35 — Pharmuthi — Darius
        |
        +------> Historical identification: Darius I
        |                 |
        |                 v
        |       Achaemenid regnal chronology
        |
        v
Egyptian calendar model
        |
        v
Frozen Biblical Time Clock rules
        |
        v
Candidate interval / test result
        |
        v
Independent review
~~~

This graph is intentionally incomplete. It shows known nodes and the operations still requiring evidence.

The Elephantine papyrus is independent of the Babylonian diary as a physical document and as an Egyptian administrative record. But its assignment to Darius I and its absolute placement depend on historical chronology. It must therefore not be described as fully independent of all Persian chronological anchors.

The test can still be valuable if its scope is narrow and its shared dependencies are disclosed.

## 6. What exactly will be tested?

A holdout test must have one proposition. It cannot be allowed to change its question after the result appears.

### Proposed Test 078-A — Regnal-year and Egyptian-month preservation

**Proposition:** When a source explicitly records Darius, regnal year 35, and Pharmuthi, can the frozen model preserve those source components and represent the possible Egyptian-calendar interval without inventing a day number or overwriting the source expression?

This is first a source-preservation and calendar-interval test. It is not yet a proof of an absolute date.

### Inputs allowed

- the source date formula from P. Berlin P. 13582;
- the independently documented Egyptian calendar rules valid for the relevant period and location;
- a separately documented Darius I regnal-year model;
- a frozen calendar conversion implementation;
- uncertainty and missing-data rules published before execution.

### Inputs prohibited from silently entering the test

- the catalogue's modern Gregorian date range as though it were written on the papyrus;
- a day number absent from the source;
- a month mapping copied from a different papyrus without evidence;
- a calendar rule selected only because it produces agreement with the model;
- a revised Darius chronology introduced after the candidate result is calculated.

### Expected model behavior

The model must:
1. preserve the literal source date expression;
2. identify the named ruler separately from the source wording;
3. record the proposed identification as Darius I with its evidence and status;
4. represent Pharmuthi in the relevant Egyptian calendar model;
5. preserve the missing day as unknown;
6. return an interval or unresolved result rather than a fabricated exact day;
7. show all regnal-year and calendar assumptions used;
8. retain the original result if a later model version changes the interpretation.

**Pass condition:** The model preserves the source expression and returns only the level of precision supported by the source and the frozen rules.

**Fail condition:** The model invents a day, hides an assumption, silently converts the source wording, or produces a single exact date unsupported by the input.

**Not tested by this proposition:** Whether the absolute regnal chronology of Darius I is itself correct. That requires a separate independent anchor and a separately specified test.

## 7. A second, stronger test requires a day-bearing source

A day-level calendar test requires a source that explicitly supplies:
- the ruler or independently established period;
- regnal year;
- calendar/month designation;
- day number;
- sufficient source preservation to check the reading.

Candidate B or another Elephantine record may eventually qualify, but only after source-level collation. Candidate C cannot be admitted while the month identification remains unresolved.

A day-bearing document may test the conversion of a date expression, but it still may share an absolute chronology dependency through the ruler's identification. The independence claim must specify whether the test is about:
- source transcription;
- month/day conversion;
- regnal-year assignment;
- absolute-year placement;
- or all of these.

These are not interchangeable tests.

## 8. Preregistration: what must be frozen before calculation

Before Test 078-A is executed, create a manifest containing:

| Required item | Frozen value or evidence |
|---|---|
| Test ID | 078-A |
| Candidate source | Pap. Berlin P. 13582 |
| Object/catalogue ID | Elephantine dataset 100280 |
| Source locator | Line 1 of the published Demotic transcription |
| Source date wording | Year 35, Pharmuthi, Pharaoh Darius |
| Missing source component | Day not supplied |
| Source edition/version | Exact digital transcription version and cited scholarly edition |
| Model repository commit | Exact commit hash |
| Calendar model ID/version | Exact Egyptian calendar rule set |
| Regnal model ID/version | Exact Darius I regnal convention |
| Historical identification | Darius I, with evidence and confidence |
| Conversion code/version | Exact software commit and runtime version |
| Allowed inputs | Explicit list of source and rule records |
| Prohibited inputs | Catalogue Gregorian result and post-test adjustments |
| Acceptance criteria | Source preservation and justified interval only |
| Uncertainty policy | Unknown day remains unknown; no precision inflation |
| Reviewer | Person not responsible for model construction |
| Test date | Recorded at execution |
| Result | Filled only after the frozen test is run |

The manifest must be committed before execution. If any rule changes after the test is run, the new result receives a new model version and the old result remains intact.

### 8.1 Why the exact model version matters

A description of a model is not an executable model. A statement that the clock will use a particular calendar is not proof that the software implements that calendar correctly.

The repository must therefore identify:
- the actual code or spreadsheet implementing the rule;
- the exact parameter values;
- the source records used to establish those parameters;
- the tests run against the implementation;
- and the commit hash of the tested version.

Until these exist, the investigation can preregister the test design but cannot claim that the clock passed it.

## 9. Anti-circularity controls

The following controls are mandatory:

1. Do not use the candidate papyrus to select or tune the Darius regnal-year model.
2. Do not use its modern catalogue date as the expected result.
3. Do not use the same conversion table both to generate and independently verify the candidate result.
4. Do not treat the Elephantine project's Gregorian date field as independent corroboration of the project's own source transcription and calendar assignment.
5. Do not count multiple publications of P. Berlin P. 13582 as multiple ancient witnesses.
6. Do not treat the separate Demotic papyrus and the Aramaic papyrus as fully independent absolute-date anchors if both rely on the same Darius I chronology.
7. Preserve all disagreement and alternate readings.
8. Record all model changes and their dates.
9. If a source has already influenced model construction, classify it as development evidence rather than holdout evidence.
10. If no independent reviewer or custodian is available, disclose that limitation.

## 10. The Four Questions applied recursively

### 1. What must AI ask to understand GUA-W?

- What exactly does the papyrus say?
- Which date components are present and which are absent?
- What is source wording, and what is a modern identification?
- Which calendar is used in this document?
- What is the evidence for the Darius identification?
- What does the proposed test actually test?
- Has the candidate already influenced the model?
- Is the model frozen and executable?

### 2. What is GUA-W revealing that helps AI understand?

The governing order remains Author → Word → Creation → Witness. The source document is received through a physical carrier, preserved and represented by editors, and examined by the present investigator. A modern conversion is downstream of the written date and depends on rules and evidence that must be exposed.

The investigation does not add a new GUA-W structure. It applies the established framework to the chain between source date and calculated result.

### 3. What am I learning about what I am witnessing?

The Elephantine documentary environment contains more than one language and calendar tradition. The papyri are not interchangeable with Babylonian cuneiform records or biblical passages. A date formula can be explicit about regnal year and month while omitting the day. A catalogue can provide a modern date range that is not itself present in the ancient document.

The P. Loeb 1 month discrepancy shows why catalogue metadata and secondary discussions must be reconciled before a record is used in a test.

### 4. What am I learning about the Witness through what I am witnessing?

The investigator can mistake an external date label for an ancient date, confuse a new artifact with a fully independent chronological anchor, or make the model appear more precise than the source permits.

The correct response to missing information is not to fill the gap with an assumption. It is to preserve the gap and state what the evidence can and cannot test.

## 11. The seven established GUA-W descriptors

| Descriptor | Application to this investigation |
|---|---|
| **Structure** | Source artifact, transcription, identification, calendar model, regnal model, software, result, and review are distinct records. |
| **Framework** | The test remains within Author → Word → Creation → Witness and the established research method. |
| **Pattern** | Repeated date formulas and calendar correspondences may be compared only after source and dependency paths are established. |
| **Constraint** | Missing day, editorial uncertainty, regnal assumptions, calendar rules, and shared absolute chronology limit the test. |
| **Purpose** | The holdout protocol tests whether the model preserves and processes an external date without circular adjustment. |
| **Manifestation** | The result is a preregistered manifest, reproducible output, and documented review. |
| **Witness** | The investigator's choices, assumptions, and possible influence on the result are themselves disclosed and examined. |

These remain the seven established descriptors. No additional descriptor or GUA-W layer is proposed.

## 12. Comparison audit

### Comparison question 1 — Same mechanism, similar relationship, or similar appearance?

| Comparison | Classification | Reason and limit |
|---|---|---|
| P. Berlin P. 13582 and VAT 4956 | Different mechanisms; comparable chronological relationship | One is an Egyptian Demotic receipt; the other a Babylonian astronomical diary. Both preserve regnal dating, but their documentary purposes and calendar systems differ |
| P. Berlin P. 13582 and KJV Haggai dates | Different source mechanisms; similar regnal-year relationship | Both use regnal dating in their own textual settings; that does not prove identical calendar rules |
| P. Berlin P. 13582 and P. Berlin P. 13489 | Distinct physical documents; potentially comparable date formulas | They must be collated separately; shared location or ruler does not make them copies or independent absolute anchors |
| Catalogue date and papyrus date formula | Different evidentiary levels | One is modern metadata; the other is ancient wording |
| P. Loeb 1 catalogue and Becking's cited reading | Unresolved source/edition relationship | Month discrepancy must be reconciled before any comparison is admitted |

### Comparison question 2 — Does a boundary merely separate two regions, or can it participate in their relationship?

The relevant boundaries are:
- ancient date formula / modern conversion;
- Egyptian calendar / Babylonian calendar;
- regnal-year label / absolute-year assignment;
- papyrus artifact / digital transcription;
- source evidence / historical identification;
- model construction / holdout testing.

Each boundary requires a documented operation. A month name crossing from an Egyptian source into a modern calendar is not a simple relabeling; it requires a calendar rule and an evidenced year placement. A ruler's name crossing into a modern historical chronology requires identification and regnal-year evidence.

Do not claim that two calendar systems are identical because their dates can sometimes be equated. Do not claim that a boundary has no effect simply because a modern database supplies a converted date.

## 13. Triple Constraint Law

### Constraint 1 — Biblical compliance

The KJV date wording remains untouched by the external papyrus. Haggai, Zechariah, Ezra, Ezekiel, Kings, and Jeremiah retain their own source expressions. Elephantine documents are external comparison witnesses, not authority to rewrite Scriptural wording.

**Status:** Preserved. No Scriptural date is converted or harmonized in this investigation.

### Constraint 2 — Scientific coherence

The candidate's source identity, language, transcription, missing day, calendar identification, regnal identification, dependencies, and model version are separated. No exact day or absolute result is claimed without evidence. The P. Loeb 1 month discrepancy is left unresolved pending collation.

**Status:** Candidate identified; numerical test not yet run. An executable frozen model and independent review are still required.

### Constraint 3 — GUA-W consistency

Author → Word → Creation → Witness remains unchanged. The Four-Question Study Method, seven descriptors, two comparison questions, and source-preserving evidence distinctions are retained.

**Status:** No architectural change is proposed.

## 14. Findings

1. **A new artifact is not automatically a fully independent absolute-date anchor.** Independence must be classified by dimension.
2. **Elephantine is a promising external documentary environment.** Its Egyptian and Aramaic documents provide evidence from a different documentary setting than the initial Babylonian and Assyrian anchors.
3. **Pap. Berlin P. 13582 is a strong candidate for a limited test.** Its published Demotic date formula gives Darius, regnal year 35, and Pharmuthi, but no day.
4. **The missing day is a real constraint.** A model that produces an exact day from this source alone would overstate the evidence.
5. **The absolute Darius I chronology remains an upstream dependency.** The candidate is not a blind independent proof of the absolute reign dates.
6. **Pap. Berlin P. 13489 / B47 requires further source collation.** Its date representation must be checked directly before admission.
7. **P. München Loeb 1 is not admitted.** A month discrepancy between catalogue metadata and scholarly discussion must be resolved first.
8. **The test cannot yet be executed.** The repository must freeze an actual model/software version and parameter manifest before calculating the candidate result.
9. **A known prospective test is still useful.** It can test a frozen model, provided it is not misrepresented as blind and all prior exposure is disclosed.
10. **No forced agreement is permitted.** A mismatch is evidence to investigate, not permission to alter a source or conceal a rule.

## 15. Unresolved questions and next actions

Before Test 078-A:
- verify the exact digital transcription version and line-level reading for P. Berlin P. 13582;
- inspect the source image or obtain a documented collation against the papyrus;
- establish which Egyptian calendar rule applies to this specific document and period;
- establish the Darius I identification and regnal-year convention from evidence not derived from the candidate's converted date;
- identify the actual Biblical Time Clock code or spreadsheet and freeze its commit/version;
- publish the complete parameter manifest and acceptance criteria;
- appoint an independent reviewer.

Before a day-level test:
- collate P. Berlin P. 13489 / B47 directly;
- reconcile the P. Loeb 1 month discrepancy;
- search for another Elephantine source with an unambiguous day-bearing date formula;
- map whether the candidate shares the same absolute chronology assumptions as the model.

If these requirements are not met, the correct status remains **test designed; execution pending**.

## 16. Sources and source-path references

1. Elephantine project, **Pap. Berlin P. 13582**, dataset 100280. Object identity, physical condition, provenance, Demotic transcription, translation, date formula, and bibliographic references: https://elephantine.smb.museum/objects/object.php?o=100280
2. Elephantine project, **Pap. Berlin P. 13489**, dataset 100730; catalogue record associated with TAD B.5.1 / Porten B47: https://elephantine.smb.museum/objects/object.php?o=100730
3. Elephantine project, **Pap. München, Loeb 1**, dataset 307473: https://elephantine.smb.museum/objects/object.php?o=307473\n4. Elephantine project, **Pap. Berlin P. 13572**, dataset 100290; catalogue assigns Darius I year 30, Mecheir 15, with internal dating and no ruler name in the date formula: https://elephantine.smb.museum/objects/object.php?o=100290\n5. Elephantine project, **Pap. Berlin P. 13536**, dataset 100420; catalogue assigns Darius I year 24, Phamenoth 6, with internal dating and no ruler name in the date formula: https://elephantine.smb.museum/objects/object.php?o=100420
6. Bob Becking, “Time and Space in the Aramaic Documents from Elephantine,” in *Chronoi – Topoi: Concepts of Time and Space as Literary Devices in Second Temple Judaism*, ed. Alexandra Grund-Wittenberg and Martina Kepper (De Gruyter, 2026), pp. 55–73. The chapter notes the use of Egyptian and Babylonian calendars in the Elephantine Aramaic documents and discusses time expressions, including a Demotic document from year 36: https://doi.org/10.1515/9783112240366
7. Leo Depuydt, “Evidence for Accession Dating under the Achaemenids,” *Journal of the American Oriental Society* 115, no. 2 (1995): 193–204. This study discusses possible variation in Achaemenid accession dating and is relevant to the caution against assuming one regnal convention across all settings: https://doi.org/10.2307/604664
8. Bezalel Porten and Ada Yardeni, *Textbook of Aramaic Documents from Ancient Egypt*, vol. II: *Contracts* (Jerusalem, 1989), including TAD B.5.1.
9. Cary J. Martin, *The Demotic Texts* (1996), including the publication references for the Elephantine Demotic documents.
10. Investigations 067–077, which establish the Scriptural Date Register, synchronism network, calendar and regnal audits, clock data model, first dataset, source collation protocol, and source dependency graph.

The institutional object record is the primary online source used here for P. Berlin P. 13582. The modern date range displayed in a catalogue is not treated as wording on the papyrus and is not imported as the test's expected answer.

## 17. Next investigation

**Investigation 079 — Source Collation and Model Freeze: From Candidate Record to Reproducible Test**

The next investigation should complete the source-level collation for the leading Elephantine candidate, reconcile the P. Loeb 1 discrepancy, identify the actual executable clock model and version, freeze its parameter manifest, and establish the independent review procedure.

Only after those steps should Test 078-A be executed. If the model cannot be frozen or the source cannot be verified, preserve the result as pending rather than claiming a pass.

---

**The subject is investigated, and the Witness is investigated through the subject.**
