# Investigation 075 — Building the First Test Dataset: Selecting, Transcribing, and Validating Scriptural and Historical Date Witnesses

## 1. Investigation question

Investigation 074 established the requirements for an auditable Biblical Time Clock: preserve the source witness, separate source transcription from historical identification, version calendar and regnal models independently, record every transformation, preserve uncertainty and conflicts, and distinguish software tests from independent historical validation.

The next question is practical:

**What is the smallest defensible body of actual Scriptural and historical date witnesses with which the clock can be tested?**

This investigation builds the first dataset specification and a deliberately limited initial record set. It does not attempt to solve the entire biblical chronology, select a universal calendar, or convert every record into a modern date.

The objective is to test whether the clock can preserve, relate, classify, and audit date testimony without silently supplying missing information.

## 2. Governing order and scope

The established GUA-W order remains:

**Author → Word → Creation → Witness**

The Biblical Time Clock is a derivative instrument of the Witness. It receives source testimony and records the Witness's transcription, identification, comparison, calculation, and uncertainty. It does not originate the testimony or become an authority over it.

This investigation is limited to dataset construction. It does not add a GUA-W layer, change the established vocabulary, or revise the research method.

### The dataset must answer five practical questions

1. Can an investigator return from every normalized field to the exact source passage or artifact?
2. Can a second investigator independently check the transcription?
3. Can the clock distinguish explicit source wording from contextual inference?
4. Can source relationships and dependencies be represented without treating all agreement as independent confirmation?
5. Can some records be withheld from model construction and used later for a genuinely independent test?

A dataset that cannot answer these questions is not yet suitable for testing the clock's historical conclusions.

## 3. Dataset design: preserve the witness before normalizing it

The first dataset is not a flat table of dates. It is a set of linked source records and derived records.

### 3.1 Required record classes

| Record class | What it stores | What it must not pretend |
|---|---|---|
| Source witness | The Scriptural passage, tablet, inscription, or published primary-source image/text | That a modern transcription is identical to the original artifact |
| Source locator | Stable reference: book/chapter/verse, museum number, tablet designation, publication page/line | That a locator alone proves the reading |
| Transcription | Diplomatic or normalized transcription, with editorial additions marked | That restorations or supplied words are visible on the artifact |
| Date expression | Year, month, day, regnal designation, duration, or relative sequence exactly as stated | That every number has a known epoch or calendar |
| Context record | Nearby statements needed to understand an abbreviated or contextual date | That context supplies wording absent from the date statement |
| Identification | Proposed ruler, event, location, or calendar identity | That identification is source wording |
| Relationship edge | Same event, parallel account, synchronism, chronological order, or possible dependence | That related records are independent |
| Model assignment | Construction, calibration, validation, or holdout role | That a record used in model selection is an independent test |
| Review record | Reviewer, date, edition, image checked, corrections, and unresolved readings | That review removes every uncertainty |

### 3.2 Minimum fields for each source witness

Each source record should carry:

- Stable internal record ID.
- Source type: Scriptural text, tablet, inscription, astronomical record, or publication.
- Exact source reference.
- Original language and script where relevant.
- Edition or translation used.
- Publication details and page, line, column, or verse.
- Holding institution and object number for artifacts, where known.
- Image or facsimile location, where legally and technically accessible.
- Transcription status: not started, provisional, collated, independently reviewed.
- Visible damage, restorations, lacunae, uncertain signs, or editorial supplements.
- Date-expression wording as written.
- Context needed to interpret an incomplete expression.
- Distinction between source statement, transcription choice, identification, and inference.
- Provenance: who entered or reviewed the record, when, and from which edition.
- Version history and correction history.

A translated text and its source-language edition must be separate linked representations. A translation is a witness to the translator's rendering; it is not the physical artifact or the original-language text.

### 3.3 Date fields must retain their source form

A date expression should be stored in at least two forms:

**Source form:** the actual wording, including order, qualifiers, and omissions.

**Normalized form:** fields such as ruler, regnal year, month, and day, only when the source supports them.

For example, if a passage says “in the four and twentieth day of the month” but does not repeat the month name, the normalized record must not silently enter “ninth month” as though that word appeared in the verse. It may store “ninth month” as a contextual inference, linked to the preceding date statement and marked accordingly.

Unknown values remain unknown. A blank month is not automatically an error to be repaired.

## 4. Selection rules: what belongs in the first dataset?

The initial set should be small enough to audit manually and varied enough to test different functions.

### Inclusion criteria

A record is suitable for the first dataset when:

1. It contains an explicit temporal expression or a well-defined chronological relationship.
2. It has a stable source reference.
3. Its date wording can be transcribed or collated.
4. Its role in the test can be stated before the result is calculated.
5. Its uncertainty and dependency status can be described.
6. It tests a distinct feature of the clock.

### Exclusion or deferral criteria

Defer a record when:

- Its source locator cannot be verified.
- The transcription is based only on an unattributed secondary quotation.
- Its date depends on a disputed restoration that is not recorded.
- The proposed event identification is being treated as certain when it is not.
- Its only role is to repeat a conclusion already used to select the model.
- Its calendar or regnal assumptions are hidden.
- It cannot be distinguished from a later paraphrase of another source.

A deferred record is not discarded as false. It is marked “not yet suitable for this test.”

## 5. Initial Scriptural dataset

The KJV is the repository's Scriptural text basis. The following entries are a first transcription sample. The verse references and date expressions are retained; modern calendar equivalents are deliberately omitted.

### 5.1 Haggai: a compact internal sequence

Haggai is a strong first test because several passages give ruler, regnal year, month, and day.

| Record ID | KJV reference | Date wording (KJV) | Source-level fields |
|---|---|---|---|
| S-HAG-001 | Haggai 1:1 | “In the second year of Darius the king, in the sixth month, in the first day of the month” | Darius; second year; sixth month; first day |
| S-HAG-002 | Haggai 1:15 | “in the four and twentieth day of the sixth month, in the second year of Darius the king” | Darius; second year; sixth month; twenty-fourth day |
| S-HAG-003 | Haggai 2:1 | “In the seventh month, in the one and twentieth day of the month” | seventh month; twenty-first day; year supplied by immediate context (second year of Darius) |
| S-HAG-004 | Haggai 2:10 | “In the four and twentieth day of the ninth month, in the second year of Darius” | Darius; second year; ninth month; twenty-fourth day |
| S-HAG-005 | Haggai 2:18 | “from the four and twentieth day of the ninth month” | ninth month; twenty-fourth day; contextual date relationship |
| S-HAG-006 | Haggai 2:20 | “in the four and twentieth day of the month” | twenty-fourth day; month omitted in this verse; ninth month is contextual, not repeated wording |

**Direct textual observations**

- Haggai 1:1 explicitly states the second year, sixth month, and first day.
- Haggai 1:15 explicitly states the second year, sixth month, and twenty-fourth day.
- Haggai 2:1 explicitly states the seventh month and twenty-first day; the second-year context is established by the surrounding dated sequence, not repeated in this verse.
- Haggai 2:10 explicitly states the second year, ninth month, and twenty-fourth day.
- Haggai 2:18 repeats the twenty-fourth day of the ninth month in its retrospective instruction.
- Haggai 2:20 states the twenty-fourth day of the month without repeating the month number.

**First clock test**

The dates in Haggai 1:1 and 1:15 permit a within-month ordering check. The difference between day 1 and day 24 is 23 date-number increments. That is a source-calendar arithmetic relation, not a claim that a modern elapsed-time interval has already been established. A day-boundary convention and any conversion to an absolute date remain separate operations.

Haggai 2:10, 2:18, and 2:20 provide a test of repeated and contextual date references. The system must preserve the difference between an explicit month number and a month supplied from context.

**Dependency caution**

These verses belong to the same literary book and should be treated as one textual stream for independence analysis. Their internal consistency is valuable, but they are not six independent historical confirmations of the second year of Darius.

### 5.2 Zechariah and Ezra: a related Darius-period sequence

The next small group is:

| Record ID | KJV reference | Date wording or temporal statement | Initial use |
|---|---|---|---|
| S-ZEC-001 | Zechariah 1:1 | “In the eighth month, in the second year of Darius” | Darius-year and month record |
| S-ZEC-002 | Zechariah 1:7 | “Upon the four and twentieth day of the eleventh month, which is the month Sebat, in the second year of Darius” | Explicit month name, month number, day, and regnal year |
| S-ZEC-003 | Zechariah 7:1 | “in the fourth year of king Darius” and “in the fourth day of the ninth month, even in Chisleu” | Month name and month number in a later regnal year |
| S-EZR-001 | Ezra 6:15 | “the third day of the month Adar, which was in the sixth year of the reign of Darius the king” | Month name, day, and regnal year |

The Darius identification and the absolute placement of these years must be recorded as identification/model fields, not embedded in the source transcription.

These passages can test:
- Month-name and month-number pairing.
- Date ordering across a regnal-year sequence.
- Whether different books preserve compatible or conflicting temporal statements.
- Whether the system can distinguish an explicit synchronism from a modern historical reconstruction.

**Dependency caution:** Haggai, Zechariah, and Ezra are distinct textual books and contexts, but they share a historical setting and may preserve knowledge of overlapping events or administrative chronology. They are not automatically independent in every evidentiary sense. The dataset should record the relationship as “related Darius-period records; dependence not fully determined,” not simply “independent.”

### 5.3 Ezekiel: year-counting and epoch ambiguity

Ezekiel supplies a valuable second Scriptural test because its date formulae repeatedly use years, months, and days, while the starting point and meaning of some year counts require contextual examination.

| Record ID | KJV reference | Date wording (KJV) | Initial issue |
|---|---|---|---|
| S-EZK-001 | Ezekiel 1:1–2 | “in the thirtieth year, in the fourth month, in the fifth day of the month”; then “the fifth year of king Jehoiachin's captivity” | Two year expressions appear together; do not collapse them without stating the proposed relationship |
| S-EZK-002 | Ezekiel 8:1 | “in the sixth year, in the sixth month, in the fifth day of the month” | Year epoch must be identified from context |
| S-EZK-003 | Ezekiel 20:1 | “in the seventh year, in the fifth month, the tenth day of the month” | Same year-counting system must be tested, not assumed |
| S-EZK-004 | Ezekiel 24:1 | “in the ninth year, in the tenth month, in the tenth day of the month” | Compare with the siege chronology without importing a modern date |
| S-EZK-005 | Ezekiel 29:17 | “in the seven and twentieth year, in the first month, in the first day of the month” | Long-range year sequence and month/day fields |

The first record is especially important. Ezekiel 1:1 gives “the thirtieth year”; verse 2 supplies the fifth year of Jehoiachin's captivity. The text places these expressions together, but the identity of the “thirtieth year” is a question for textual and historical examination. The dataset must preserve both expressions before testing any proposed interpretation.

**First clock test**

Can the system store multiple year expressions in one passage without forcing them into one field? Can it represent the fifth year of Jehoiachin's captivity as a source-stated count while keeping the interpretation of the thirtieth year open?

**Unresolved**

The exact epoch, counting convention, and relationship of all Ezekiel year references must be examined in context. Published modern-date charts are not substitutes for that source-level work.

### 5.4 Jerusalem's fall: preserve a known textual difference

Two Scriptural records must be entered as separate witnesses:

| Record ID | KJV reference | Date wording | Event description |
|---|---|---|---|
| S-2KI-001 | 2 Kings 25:8 | “the seventh day of the fifth month, which is the nineteenth year of king Nebuchadnezzar king of Babylon” | Arrival of the captain of the guard; burning of the house of the LORD and Jerusalem |
| S-JER-001 | Jeremiah 52:12 | “the tenth day of the fifth month, which was the nineteenth year of king Nebuchadrezzar king of Babylon” | Arrival of Nebuzar-adan; burning of the house of the LORD and Jerusalem |

The seventh-day/tenth-day difference is preserved. The records may describe the same broad destruction event, but the date difference must not be removed by assuming that one passage refers to a different stage, that one is a scribal error, or that inclusive counting resolves it.

Those are possible explanatory hypotheses to test, not source statements.

**Dataset rule:** retain both source readings; link them as parallel accounts of the destruction; assign the relationship “same broad event, differing stated day”; and keep the discrepancy open.

This pair tests whether the clock can display a conflict without silently harmonizing it.

## 6. Initial external historical witnesses

External records are included only when a stable artifact or publication identifier can be given. A published translation is not treated as a substitute for the tablet image, edition, or transliteration.

### 6.1 Babylonian Chronicle 5 — BM 21946

**Stable identifiers**

- Museum number: BM 21946.
- British Museum registration: 1896,0409.51.
- Chronicle designation: Babylonian Chronicle 5 / ABC 5; often called the Jerusalem Chronicle.
- Primary publication: D. J. Wiseman, *Chronicles of Chaldaean Kings (626–556 B.C.) in the British Museum* (1956), including the tablet's transliteration and translation.
- Further edition: A. K. Grayson, *Assyrian and Babylonian Chronicles* (1975; later reprint/edition information should be recorded precisely in the bibliography).

**Relevant source content**

The chronicle records Nebuchadnezzar's seventh year, a campaign against the land of Hatti, the siege of the city of Judah, and its capture on the second day of the month Adar, with the king captured and a replacement appointed.

**Dataset record**

| Field | Entry |
|---|---|
| Record ID | E-BAB-ABC5-001 |
| Artifact | BM 21946 |
| Source language | Akkadian |
| Script | Cuneiform |
| Source type | Babylonian chronicle |
| Date expression | Seventh year; month Kislev for the campaign; second day of Adar for the capture |
| Event identification | Capture of Jerusalem / city of Judah; event identification linked to the chronicle's wording |
| Edition | Wiseman 1956; Grayson 1975 |
| Transcription status | Provisional for dataset design; must be collated against the published transliteration and available artifact images |
| Model role | Initial construction candidate; not an independent holdout if used to select the Jehoiachin chronology |

**Comparison with Scripture**

The chronicle's seventh-year statement is relevant to the difference between 2 Kings 24:12 and Jeremiah 52:28, which preserve different regnal-year numbers for the capture of Jehoiachin. The comparison must preserve each source's own date expression.

The chronicle is a distinct documentary witness to the Babylonian campaign. It is not a second copy of the biblical account. Its independence from the biblical literary sources is a reasonable working classification, but the dataset should record the basis and limits of that classification rather than treat “different document” as automatic proof of complete independence.

**Boundary:** The chronicle directly dates its own account by Babylonian regnal year and month/day. Converting that date into a modern calendar year requires a supported Babylonian calendar and regnal model. The artifact does not by itself establish every later chronological link.

### 6.2 Astronomical diary VAT 4956

**Stable identifiers**

- Tablet designation: VAT 4956.
- Collection: Vorderasiatisches Museum, Berlin.
- Scholarly publication history: P. V. Neugebauer and E. F. Weidner published an early study in 1915; the diary is included as Text -567 in A. J. Sachs and H. Hunger, *Astronomical Diaries and Related Texts from Babylonia*, Volume I (1988).
- A modern methodological discussion by Mathieu Ossendrijver explains the diary's fragmentary condition, its copying history, and the relationship between the surviving tablet and the original diary.

**Relevant source content**

The tablet identifies the thirty-seventh year of Nebuchadnezzar II and preserves dated lunar and planetary observations, weather reports, and other entries across portions of the year.

**Dataset record**

| Field | Entry |
|---|---|
| Record ID | E-BAB-VAT4956-001 |
| Artifact | VAT 4956 |
| Source language | Akkadian |
| Script | Cuneiform |
| Source type | Astronomical diary |
| Date expression | Year 37 of Nebuchadnezzar II; month/day entries throughout the preserved sections |
| Edition | Sachs and Hunger 1988, Text -567; earlier Neugebauer and Weidner 1915 |
| Transcription status | Provisional; source edition and tablet signs must be collated |
| Model role | Candidate astronomical/regnal calibration record; not a blind holdout if used to select the date of Nebuchadnezzar's thirty-seventh year |

**Important methodological distinction**

VAT 4956 is not a single eclipse date. It contains multiple astronomical observations, some damaged or incomplete. Its use requires an observation-by-observation audit:
- preserve the tablet's own year and month labels;
- record each observation separately;
- distinguish visible observation from calculated or inferred event;
- preserve broken signs and uncertain readings;
- identify the astronomical theory, ephemeris, and time-scale used in any modern calculation;
- disclose whether a particular observation was used to select the candidate year.

The tablet's present form is understood in scholarship as a later copy of an earlier diary record, not necessarily the original observing tablet. That copying history belongs in provenance.

**Independence boundary**

The diary is independent of the biblical text as an astronomical diary from Babylonia, but modern chronology arguments may use the same astronomical observations to establish the regnal date later used to convert biblical dates. If so, those observations cannot also be called an independent holdout test of that same selected chronology.

### 6.3 Assyrian Eponym Chronicle — K. 51

**Stable identifiers**

- Tablet: K. 51, British Museum collection.
- Publication: A. R. Millard, *The Eponyms of the Assyrian Empire 910–612 B.C.* (State Archives of Assyria Studies 2, 1994).
- Digital corpus and introduction: the Open Richly Annotated Cuneiform Corpus (ORACC), Assyrian Eponym Lists and Chronicles.

**Relevant source content**

The eponym chronicle entry for the eponym Bur-Sagale records a revolt and a solar eclipse in the month Simānu. Modern astronomical calculation identifies a solar eclipse in June 763 BCE as the candidate corresponding to this notice.

**Dataset record**

| Field | Entry |
|---|---|
| Record ID | E-ASS-K51-001 |
| Artifact | K. 51 |
| Source language | Akkadian |
| Script | Cuneiform |
| Source type | Assyrian eponym chronicle |
| Date expression | Eponym of Bur-Sagale; month Simānu; solar eclipse |
| Edition | Millard 1994; ORACC corpus record |
| Transcription status | To be collated against Millard's edition and the digital corpus |
| Model role | Separate test of eponym-sequence and astronomical-anchor handling |

**Scope limitation**

This is a useful test of how the clock represents an eponym date linked to an astronomical event. It does not directly date Haggai, Ezekiel, or the sixth-century Babylonian records. It belongs to a separate chronological period and should not be connected to the sixth-century dataset without explicit intermediate synchronisms.

**Astronomical caution**

The source states an eclipse in a named eponym and month. The exact modern date is a calculated identification. The source record and the astronomical calculation must remain separate.

## 7. First dataset register and test roles

The initial set should be entered with role assignments made before the clock's outputs are examined.

| Record group | Primary test | Initial role | Independence note |
|---|---|---|---|
| Haggai 1:1 and 1:15 | Within-month sequence and arithmetic | Construction | Same book/textual stream |
| Haggai 2:1, 2:10, 2:18, 2:20 | Contextual month, repeated date, omitted field | Construction | Same book/textual stream |
| Zechariah 1:1, 1:7, 7:1 | Month names, month numbers, regnal sequence | Calibration candidate | Related Darius-period setting |
| Ezra 6:15 | Regnal-year and month-name comparison | Calibration candidate | Historical setting overlaps; independence not assumed |
| Ezekiel 1:1–2, 8:1, 20:1, 24:1, 29:17 | Multiple year fields and epoch handling | Construction | Same book/textual stream |
| 2 Kings 25:8 and Jeremiah 52:12 | Parallel accounts and conflict preservation | Construction / conflict test | Parallel literary witnesses; exact dependence unresolved |
| BM 21946 / ABC 5 | External regnal date and event comparison | Calibration candidate | Distinct Babylonian documentary witness |
| VAT 4956 | Astronomical observations and regnal-year candidate | Calibration candidate | Separate astronomical diary; not independent if used to select the year |
| K. 51 / Eponym Chronicle | Eponym sequence and eclipse linkage | Separate software test | Separate period; not a direct sixth-century anchor |

### Why the first dataset does not yet name a true holdout

A holdout must be withheld from all model construction, model selection, parameter tuning, and interpretive adjustment that could influence the result being tested.

At this stage, the source records and the proposed calendar/regnal models have already been discussed in prior investigations. Calling one of these records a genuinely blind holdout would overstate independence.

Therefore:
- The first dataset can test data entry, provenance, field separation, and software behavior.
- It can support calibration and internal consistency checks.
- It cannot yet claim a fully independent historical holdout test.
- A true holdout must be selected prospectively from a documented candidate pool, with the model and acceptance criteria frozen first.

The clock should display “holdout not yet established” until that process is completed.

## 8. Transcription and collation protocol

The first data-entry pass should be deliberately conservative.

### 8.1 Scriptural records

For each KJV entry:

1. Copy the date wording exactly from the cited verse.
2. Preserve punctuation and the order of year, month, and day expressions.
3. Record whether a field is explicit in the verse or supplied by immediate context.
4. Record the wider passage needed to interpret the date.
5. Compare parallel passages without merging them.
6. Have a second reviewer verify the transcription against the same stated KJV edition.
7. Record corrections as versioned changes, not silent overwrites.

If the repository later compares Hebrew or Greek source texts, those are additional linked witnesses with their own edition and transcription records. They do not replace the KJV record.

### 8.2 Cuneiform records

For each tablet:

1. Identify the museum number and publication designation.
2. Locate the primary edition and, where available, the tablet photograph or hand copy.
3. Enter the transliteration with line numbers.
4. Preserve broken signs, restorations, uncertain readings, and editorial brackets.
5. Enter the translation as a separate layer.
6. Record whether a number or month name is directly preserved or restored.
7. Link each date expression to its exact line.
8. Have an Assyriologist or qualified reader independently collate difficult signs before the record is marked reviewed.

A web translation alone is not enough to mark a cuneiform record independently verified.

### 8.3 Astronomy-linked records

For each astronomical entry:

1. Preserve the ancient observation wording.
2. Separate the ancient observation from modern astronomical identification.
3. Record the location assumed for visibility.
4. Record the calendar and time-scale conventions used by the calculation.
5. Record the computational ephemeris/software version.
6. Preserve alternative candidate events when more than one remains plausible.
7. Identify whether the observation was used in model construction or reserved for testing.

A computed eclipse is not the ancient witness. It is a modern calculation compared with the ancient witness.

## 9. Relationship and dependency graph

The clock should not store sources as an unqualified list. It should store explicit relationships.

### Relationship labels

- **Same event:** two records refer to the same historical event, subject to event-identification review.
- **Parallel account:** records narrate the same or overlapping event in different textual forms.
- **Explicit synchronism:** one source directly relates two chronological systems or rulers.
- **Contextual relationship:** a date is understood through nearby text.
- **Possible dependence:** one record may draw on another or on a shared source.
- **Independent documentary tradition:** distinct documentary source with no established literary dependence; independence is still bounded by the event and historical context.
- **Model-dependent link:** the relationship exists only under a stated calendar or regnal hypothesis.
- **Unresolved relationship:** available evidence does not decide.

### Example relationship entries

| From | To | Relationship | Status |
|---|---|---|---|
| Haggai 1:1 | Haggai 1:15 | Same Darius regnal year and sixth month; day sequence | Explicit source-level relation |
| Haggai 2:10 | Haggai 2:18 | Repeated ninth-month day 24 | Explicit textual repetition |
| Haggai 2:10 | Haggai 2:20 | Same date inferred from immediate context | Contextual relation; month omitted in 2:20 |
| 2 Kings 25:8 | Jeremiah 52:12 | Parallel destruction accounts; seventh/tenth day difference | Conflict retained |
| Jeremiah 52:28 | BM 21946 | Jehoiachin capture; seventh/eighth-year comparison | Event relation; regnal discrepancy retained |
| VAT 4956 | Nebuchadnezzar II year 37 | Astronomical observations within named regnal year | Direct source date; modern absolute placement model-dependent |
| K. 51 | Bur-Sagale eclipse candidate | Eponym and month linked to eclipse notice | Source statement plus separate astronomical identification |

The graph must permit a relationship to be revised without altering the underlying source record.

## 10. Validation plan: test the dataset before testing chronology

The first validation target is the integrity of the data and its transformations, not a preferred absolute chronology.

### 10.1 Source-preservation tests

- Every date field links to a source passage or tablet line.
- Every transcription has an edition or source reference.
- Every editorial supplement is marked.
- Missing fields remain missing.
- Source wording is never replaced by a normalized value.
- Corrections retain their history.

### 10.2 Internal-sequence tests

- Haggai 1:1 precedes Haggai 1:15 within the same sixth month.
- The day-number difference is computed as 23 increments, not misreported as a modern elapsed-time measurement.
- Haggai 2:10 and 2:18 preserve the ninth-month day 24.
- Haggai 2:20 retains the month omission in the verse while linking its contextual identification.
- Zechariah 1:7 stores Sebat and the eleventh month as paired source expressions.
- Ezekiel 1:1 and 1:2 remain separate year expressions.
- The seventh/tenth-day difference in 2 Kings 25:8 and Jeremiah 52:12 remains visible.

### 10.3 External-source tests

- BM 21946 retains its object number, publication, line references, and provisional transcription status.
- VAT 4956 retains year 37 as the source expression and preserves the fragmentary nature of the observations.
- K. 51 retains the eponym and month wording separately from the modern eclipse identification.
- Each artifact's provenance is distinct from the history of its modern edition.
- No external record is linked to a biblical event merely because the proposed chronology would make the dates fit.

### 10.4 Independence tests

- Records from the same biblical book are not counted as independent external confirmations.
- Parallel accounts are not automatically treated as statistically or historically independent.
- A modern astronomical calculation based on an ancient observation is not a second ancient witness.
- A record used to select a model cannot be reported as a blind holdout for that model.
- A different museum object does not, by itself, prove independent information if it copies a common source.

### 10.5 Reproducibility tests

A second researcher should be able to:
- retrieve the same edition or source image;
- identify the exact line or verse;
- reproduce the transcription;
- identify every contextual supplement;
- reconstruct the relationship graph;
- rerun the same arithmetic or calendar conversion under the same model version;
- explain any difference between their result and the stored result.

## 11. Dataset acceptance criteria

The first dataset is ready for clock implementation testing when:

| Acceptance test | Required result |
|---|---|
| Stable identity | Each record has a unique and persistent ID |
| Source traceability | Every date expression points to an exact source location |
| Transcription status | Provisional and independently reviewed entries are distinguished |
| Explicit/inferred separation | Contextual values cannot be mistaken for words in the source |
| Parallel preservation | Differing source dates remain separately visible |
| Dependency classification | Relationships are labeled and justified |
| Model separation | Calendar, regnal, and astronomical models remain independently versioned |
| Role assignment | Construction/calibration/holdout roles are recorded before testing |
| Uncertainty | Missing, damaged, ambiguous, and disputed data remain visible |
| Reproducibility | A second reviewer can reproduce the stored record and operations |

Passing these criteria means the dataset is suitable for testing the clock's data architecture. It does not mean the absolute chronology has been proved.

## 12. The four-question study method — recursive application

### Question 1 — What must AI ask to understand GUA-W?

- What is the actual source witness?
- What exact date wording does it contain?
- Which parts are explicit, and which are supplied from context?
- What is the stable locator for the passage or artifact?
- What is the edition and transcription history?
- Which relationships are direct, inferred, parallel, dependent, or unresolved?
- What records have already influenced the model?
- What could be reserved prospectively for independent testing?
- Can every result be reconstructed from the stored source and model versions?

### Question 2 — What is GUA-W revealing that helps AI understand?

The established order remains:

**Author → Word → Creation → Witness**

The date record is received testimony. The Witness transcribes, identifies, compares, calculates, and reports. Those operations are derivative and must remain distinguishable from the source itself.

The dataset therefore preserves the source before the Witness's normalization and preserves the Witness's assumptions alongside every derived result.

No new GUA-W architecture is required to do this. The established framework already requires the Witness to distinguish what is received from what is inferred and reported.

### Question 3 — What am I learning about what I am witnessing?

The first dataset reveals that chronological evidence is heterogeneous.

A biblical date formula, a Babylonian chronicle, an astronomical diary, and an Assyrian eponym chronicle do not provide the same kind of information. One may name a regnal year; another a day and month; another a sequence of sky observations; another an eponym and an eclipse notice.

Their differences are not defects to be erased. They are the conditions under which the records can be compared.

The dataset also reveals that a source can be precise in one field and silent in another. Precision in the day number does not establish the year epoch. A named regnal year does not by itself identify the modern calendar date. A repeated date in the same book is internal consistency, not independent confirmation.

### Question 4 — What am I learning about the Witness through what I am witnessing?

The Witness can introduce error before any calculation begins:
- copying a date incorrectly;
- supplying a missing month without marking the inference;
- treating two similar records as independent;
- preferring a modern conversion chart over the source wording;
- selecting a model with a record and then calling that record confirmation;
- overlooking a damaged sign or variant reading.

The first dataset therefore tests the discipline of the Witness as much as the clock's software. A transparent source ledger makes correction possible.

## 13. The seven established GUA-W descriptors

| Descriptor | Application to the first test dataset |
|---|---|
| **Structure** | Source witnesses, transcriptions, date expressions, context, identifications, relationships, models, and review records remain distinct and linked. |
| **Framework** | The dataset operates within Author → Word → Creation → Witness and the established research method. |
| **Pattern** | Repeated date forms, month sequences, regnal references, and parallel accounts can be compared. |
| **Constraint** | Missing wording, damaged artifacts, uncertain epochs, dependencies, and model boundaries limit valid conclusions. |
| **Purpose** | Build a small, auditable dataset that can test the clock before full chronological reconstruction. |
| **Manifestation** | The dataset displays source wording, normalized fields, relationships, uncertainties, and review status. |
| **Witness** | Researchers can inspect, reproduce, challenge, and correct the records and the transformations. |

These descriptors remain established investigative lenses. They are not new database layers or additions to GUA-W.

## 14. Comparison audit

### Comparison question 1 — Are we witnessing the same mechanism, a similar relationship, or merely a similar appearance?

| Comparison | Classification | Boundary |
|---|---|---|
| Haggai date statements and Zechariah date statements | Comparable chronological relationship | Distinct textual books and date sequences; shared Darius-period setting |
| Biblical date formula and Babylonian regnal date | Comparable relationship | Both locate events in counted time; their calendars, rulers, and documentary purposes differ |
| Astronomical diary and eponym chronicle | Comparable relationship | Both can anchor chronological sequences; one records celestial observations, the other eponym-year events |
| Two parallel biblical accounts | Same broad event may be represented; textual relationship remains to be studied | Different wording and differing day numbers must remain visible |
| Ancient eclipse notice and modern computed eclipse | Not the same witness | Ancient record is source testimony; modern result is a calculation and identification |
| Multiple verses in one book and independent corroboration | Not identical | Internal repetition is not an independent external source |

### Comparison question 2 — Does a boundary merely separate two regions, or can it also participate in the relationship between them?

For this investigation, the principal boundaries are evidentiary and methodological rather than physical interfaces.

- **Source/transcription boundary:** separates artifact or verse from the entered representation.
- **Explicit/contextual boundary:** separates wording present in the source from information supplied by surrounding text.
- **Source/identification boundary:** separates a date statement from the proposed ruler or event identification.
- **Document/dependency boundary:** separates distinct documents from genuinely independent information.
- **Construction/holdout boundary:** separates evidence used to build a model from evidence reserved to test it.
- **Ancient/modern boundary:** separates an ancient observation from a modern astronomical or calendrical calculation.

These boundaries participate in the evidence relationship because crossing one requires an explicit operation, inference, or justification. They must not be crossed silently.

## 15. Triple Constraint Law

### Constraint 1 — Biblical compliance

The KJV date wording is preserved. Parallel passages remain separate. Contextual supplements are marked. No modern date is substituted for the Scriptural date expression.

**Status:** The source record remains intact; derived values are separate and traceable.

### Constraint 2 — Scientific coherence

The dataset uses stable identifiers, provenance, versioned transcriptions, explicit relationship types, uncertainty labels, and preassigned test roles. Historical source review, astronomical calculation, software validation, and independent corroboration remain distinct.

**Status:** The dataset is designed to be auditable and reproducible; unresolved source and chronology questions remain open.

### Constraint 3 — GUA-W consistency

The governing order remains **Author → Word → Creation → Witness**. The Four-Question Study Method, seven descriptors, two comparison questions, and Triple Constraint Law remain unchanged. The Biblical Time Clock remains a derivative instrument of the Witness.

**Status:** No new GUA-W layer or authority is introduced.

## 16. Findings: what is established, what is provisional, and what remains unresolved

### Established by this investigation

1. A first test dataset can be built from a small set of Scriptural and external date witnesses.
2. Haggai provides an internal date sequence suitable for testing explicit and contextual fields.
3. Ezekiel provides a useful test of multiple year expressions and uncertain epoch identification.
4. 2 Kings 25:8 and Jeremiah 52:12 preserve a seventh-day/tenth-day difference that must remain visible.
5. BM 21946, VAT 4956, and K. 51 have stable artifact or corpus identifiers suitable for source registration.
6. An astronomical calculation is a derived result, not the ancient source witness.
7. Records used to select or tune a model cannot be presented as blind holdouts for that same model.

### Provisional dataset decisions

1. Haggai and Zechariah are included for Darius-period internal sequencing.
2. Ezekiel is included for year-epoch and date-field handling.
3. 2 Kings and Jeremiah are included for parallel-account conflict handling.
4. BM 21946 is included for Babylonian regnal-date comparison.
5. VAT 4956 is included for astronomical diary and regnal-year handling.
6. K. 51 is included as a separate Assyrian eponym/eclipse test, not as a direct sixth-century anchor.

### Unresolved

1. Which exact edition and textual base should be frozen for each KJV entry?
2. Which cuneiform photographs, hand copies, transliterations, and translations can be accessed and legally retained?
3. Which tablet lines should be collated first by a qualified Assyriologist?
4. What is the precise dependency relationship among some Darius-period Scriptural records?
5. Which candidate record can be prospectively withheld as a true independent holdout?
6. Which calendar and regnal model versions should be frozen before that holdout is unsealed?
7. How should disputed readings and alternative event identifications be displayed in the clock interface?

---

## 17. Source and standards register

The following references identify the source editions, artifacts, and data resources for the first dataset. The source register distinguishes primary artifacts from editions, translations, and modern analysis.

### Scriptural date witnesses

1. **King James Version**, Haggai 1:1, 1:15; 2:1, 2:10, 2:18, 2:20; Zechariah 1:1, 1:7, 7:1; Ezra 6:15; Ezekiel 1:1–2, 8:1, 20:1, 24:1, 29:17; 2 Kings 25:8; Jeremiah 52:12, 28. The cited KJV passages are the source text for the Scriptural entries.

### Babylonian Chronicle 5 / BM 21946

2. D. J. Wiseman, *Chronicles of Chaldaean Kings (626–556 B.C.) in the British Museum* (London: British Museum, 1956), especially the transliteration and translation of BM 21946.
3. A. K. Grayson, *Assyrian and Babylonian Chronicles*, Texts from Cuneiform Sources 5 (Locust Valley, NY: J. J. Augustin, 1975).
4. British Museum, [BM 21946, registration 1896,0409.51](https://www.britishmuseum.org/collection/object/W_1896-0409-51). Artifact catalogue locator.
5. CDLI, [Assyrian and Babylonian Chronicles](https://cdli.earth/publications/1685149), bibliographic record and related artifact catalogue.

### VAT 4956

6. P. V. Neugebauer and E. F. Weidner, *Ein astronomischer Beobachtungstext aus dem 37. Jahre Nebukadnezars II. (-567/66)* (1915).
7. A. J. Sachs and H. Hunger, *Astronomical Diaries and Related Texts from Babylonia*, Volume I: Diaries from 652 B.C. to 262 B.C. (Vienna: Verlag der Österreichischen Akademie der Wissenschaften, 1988), Text -567.
8. Mathieu Ossendrijver, “Translating Babylonian Astronomical Diaries and Procedure Texts,” in *Translating Writings of Early Scholars in the Ancient Near East, Egypt, Greece and Rome* (2016). Discusses the diary's copying history, fragmentary state, and modern translation.
9. [VAT 4956 research transcription and references](https://github.com/jacob-pro/astro-tablets/blob/master/documents/vat4956.md). Use as a research aid only; verify readings against Sachs and Hunger and the tablet publication.

### Assyrian Eponym Chronicle

10. A. R. Millard, *The Eponyms of the Assyrian Empire 910–612 B.C.*, State Archives of Assyria Studies 2 (Helsinki: Neo-Assyrian Text Corpus Project, 1994).
11. ORACC, [Eponym Lists and Chronicles](https://oracc.museum.upenn.edu/saao/aebp/Eponymlistsandchronicles/index.html). Includes the digital corpus and identifies the British Museum K. 51 manuscript.
12. British Museum, [K. 51](https://www.britishmuseum.org/collection/object/W_K-51). Artifact catalogue locator.

### Method and data provenance

13. W3C, [PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/). Used as a provenance-design reference for entities, activities, and agents; it does not determine historical truth.
14. W3C, [Data on the Web Best Practices](https://www.w3.org/TR/dwbp/). Used for data quality, provenance, versioning, and reuse.
15. [Investigation 073 — Auditing the Calendar Conversion](073-AUDITING-THE-CALENDAR-CONVERSION-MONTH-NAMES-YEAR-BOUNDARIES-INTERCALATION-AND-ASTRONOMICAL-CHECKS.md).
16. [Investigation 074 — Testing the Biblical Time Clock](074-TESTING-THE-BIBLICAL-TIME-CLOCK-DATA-MODEL-CONVERSION-ENGINE-UNCERTAINTY-AND-INDEPENDENT-VALIDATION.md).
17. [Four-Question Study Method](../FOUR-QUESTION-STUDY-METHOD.md).
18. [Foundational Research Method](../FOUNDATIONAL_RESEARCH_METHOD.md).

### Source-use caution

An artifact catalogue identifies an object; it does not supply a complete transcription. A published translation is not the artifact. A digital corpus may incorporate editorial decisions. An astronomical calculation is not the ancient observation. Each source is used only within its proper evidentiary scope.

---

## 18. Central finding

**The first test dataset must be a source-preserving evidence register, not a collection of already-converted dates.**

Haggai tests internal sequences and contextual omissions. Ezekiel tests multiple year expressions and epoch ambiguity. The parallel destruction accounts test conflict preservation. BM 21946, VAT 4956, and K. 51 test the registration of external documentary and astronomical witnesses without collapsing their distinct evidentiary roles.

The dataset is not yet a proof of a complete chronology. It is the first controlled test of whether the clock can preserve the source, expose the Witness's operations, and prevent assumptions from becoming invisible data.

**Record first. Transcribe carefully. Relate explicitly. Separate dependencies. Freeze the model before independent testing.**

---

## 19. Next investigation

**Investigation 076 — Transcription Audit and Source Collation: From KJV Date Wording to Cuneiform Lines**

The next investigation should move from the dataset specification to a source-by-source collation protocol and completed first records.

It should:
- freeze the exact KJV edition and record the cited date expressions;
- verify every Scriptural transcription and contextual field;
- collate BM 21946 against Wiseman's edition and available artifact images;
- collate selected VAT 4956 entries against Sachs and Hunger, preserving damaged and restored signs;
- collate K. 51 against Millard and ORACC;
- record reviewers, corrections, and transcription status;
- establish a prospective holdout procedure before any further model tuning.

The next investigation should not change the numbering or research method. It should complete the source work that this dataset design has specified.

**The source must remain visible behind every date the clock displays.**
