# Investigation 076 — Transcription Audit and Source Collation: From KJV Date Wording to Cuneiform Lines

## 1. Investigation question

Investigation 075 selected the first Scriptural and external date witnesses for the Biblical Time Clock. It established the need to preserve source wording, transcription, contextual information, historical identification, dependency, and model role as separate records.

The next question is:

**Can each selected date witness be traced from its source, through an independently checkable transcription, to every later identification or chronological conclusion without silently crossing an evidentiary boundary?**

This investigation moves from dataset design to source audit. It establishes the collation protocol, examines the accessible published witnesses, identifies what can presently be verified, and records what still requires direct inspection of an artifact, facsimile, or specified edition.

It does not attempt to complete a chronology or convert the Scriptural dates into modern dates.

## 2. Governing order and scope

The established order remains:

**Author → Word → Creation → Witness**

The Biblical Time Clock is a derivative instrument of the Witness. It receives testimony, records the Witness's operations, and makes each operation inspectable. It does not originate the testimony or become an authority over it.

The investigation preserves:
- the Four-Question Study Method, applied recursively;
- the seven established GUA-W descriptors;
- both standing comparison questions;
- the Triple Constraint Law;
- the distinction between Scripture, historical documentation, astronomical observation, and modern calculation.

No new GUA-W layer, descriptor, or research method is introduced.

## 3. The collation rule: four records must not become one

Every date entry must preserve at least four distinct records:

| Record | Meaning | Example |
|---|---|---|
| Source witness | The original textual or material testimony | A KJV verse; a clay tablet |
| Source representation | A specified edition, photograph, hand copy, transliteration, or transcription | A printed KJV edition; a published cuneiform copy |
| Reading or transcription | The words, signs, numbers, restorations, and editorial decisions entered from that representation | “Year 37 of Nebuchadnezzar” in a published diary transcription |
| Identification or conversion | A later scholarly or computational conclusion | Identifying a regnal year with a Julian or Gregorian interval |

A fifth record is required when a conclusion depends on another record:

| Record | Meaning |
|---|---|
| Review and dependency | Who checked the reading, against which representation, what was corrected, and which other witnesses or assumptions the conclusion depends upon |

**A source locator is not a transcription. A transcription is not an identification. An identification is not the original testimony.**

The clock must retain those distinctions even when a modern display presents a concise date.

## 4. KJV edition freeze and Scriptural transcription audit

### 4.1 Why an edition must be named

“KJV” identifies a translation tradition, but it does not by itself identify one exact printed setting. The 1611 printings were not identical, and later editions standardized spelling, punctuation, and other features. The history of the 1769 Oxford edition associated with Benjamin Blayney and the 1873 Cambridge Paragraph Bible edited by F. H. A. Scrivener demonstrates why the edition must be recorded.

For the first controlled transcription pass, this investigation designates the **Oxford 1769 edition associated with Benjamin Blayney** as the reference edition to be collated. This is an edition-selection decision, not a claim that every modern electronic KJV reproduces that edition exactly.

The actual copy or facsimile used must be recorded with:
- publisher, place, year, and edition statement;
- repository or library holding the copy;
- stable catalogue or digital identifier;
- page and column for each checked passage;
- image or scan reference;
- transcription date and reviewer;
- file checksum when a digital file is retained.

Until a particular copy or facsimile has been inspected and logged, the entries below remain **provisional KJV transcriptions**, not completed edition-level collations.

### 4.2 Scriptural date register: first audit sample

The following table records the date expressions that the first dataset must preserve. The wording shown is the working KJV transcription carried forward from Investigation 075. It is not represented as independently collated against the frozen 1769 copy.

| Record ID | Reference | Date expression to verify | Audit issue |
|---|---|---|---|
| S-HAG-001 | Haggai 1:1 | Second year of Darius; sixth month; first day | Explicit year, month, and day |
| S-HAG-002 | Haggai 1:15 | Second year of Darius; sixth month; twenty-fourth day | Explicit year, month, and day |
| S-HAG-003 | Haggai 2:1 | Seventh month; twenty-first day | Year is supplied by surrounding context, not repeated in this verse |
| S-HAG-004 | Haggai 2:10 | Second year of Darius; ninth month; twenty-fourth day | Explicit year, month, and day |
| S-HAG-005 | Haggai 2:18 | From the twenty-fourth day of the ninth month | Retrospective wording; preserve “from” |
| S-HAG-006 | Haggai 2:20 | Twenty-fourth day of the month | Month is not repeated in this verse |
| S-ZEC-001 | Zechariah 1:1 | Eighth month; second year of Darius | Explicit month and regnal year |
| S-ZEC-002 | Zechariah 1:7 | Eleventh month; twenty-fourth day; second year of Darius | Explicit year, month, and day |
| S-ZEC-003 | Zechariah 7:1 | Fourth year of Darius; ninth month; fourth day | Explicit year, month, and day |
| S-EZR-001 | Ezra 6:15 | Third day of the month Adar; sixth year of Darius | Explicit month name, day, and regnal year |
| S-EZK-001 | Ezekiel 1:1–2 | Thirtieth year; fourth month; fifth day; fifth year of Jehoiachin's captivity | Two year expressions occur in adjacent verses; do not silently equate them |
| S-EZK-002 | Ezekiel 8:1 | Sixth year; sixth month; fifth day | The epoch must be represented from context |
| S-EZK-003 | Ezekiel 20:1 | Seventh year; fifth month; tenth day | The epoch must be represented from context |
| S-EZK-004 | Ezekiel 24:1 | Ninth year; tenth month; tenth day | The epoch must be represented from context |
| S-EZK-005 | Ezekiel 29:17 | Twenty-seventh year; first month; first day | Preserve the stated year without assuming its epoch |
| S-KGS-001 | 2 Kings 25:8 | Seventh day of the fifth month; nineteenth year of Nebuchadnezzar | Explicit day, month, and regnal year |
| S-JER-001 | Jeremiah 52:12 | Tenth day of the fifth month; nineteenth year of Nebuchadnezzar | Preserve the difference from 2 Kings 25:8 |

### 4.3 Scriptural audit findings

**Finding A — Explicit and contextual information must be separate.**

Haggai 2:20 gives the twenty-fourth day but does not repeat “ninth month” in that verse. The ninth-month identification is supplied by the immediate dated context. The clock may store that contextual relationship, but it must not present the month as though the verse itself repeats it.

**Finding B — Adjacent year expressions must remain distinct.**

Ezekiel 1:1–2 contains the thirtieth year and the fifth year of Jehoiachin's captivity. Their relationship requires examination. The database must not replace one with the other before the textual and chronological question is resolved.

**Finding C — Parallel differences are testimony to preserve.**

2 Kings 25:8 states the seventh day of the fifth month. Jeremiah 52:12 states the tenth day of the fifth month. The two statements must remain separately transcribed. This investigation does not harmonize the day numbers, decide that one is a copying error, or assume that they describe precisely the same stage of an event without examining the contexts.

**Finding D — A date formula is not yet an absolute date.**

“Second year of Darius” is a source-level regnal expression. Identifying the particular Darius, the applicable regnal-year convention, the month system, and a modern calendar interval requires separately documented evidence and rules.

## 5. Babylonian Chronicle 5 — BM 21946

### 5.1 Object identity and publication history

The tablet commonly called the Babylonian Chronicle, Chronicle 5, or the Jerusalem Chronicle is registered by the British Museum as **BM 21946**, registration number **1896,0409.51**.

The principal publication history to retain includes:

1. D. J. Wiseman, *Chronicles of Chaldaean Kings (626–556 B.C.) in the British Museum* (London: British Museum, 1956).
2. A. K. Grayson, *Assyrian and Babylonian Chronicles*, Texts from Cuneiform Sources 5 (Locust Valley, NY: J. J. Augustin, 1975), Chronicle 5, pp. 99–102.
3. The British Museum catalogue entry for object 1896,0409.51.
4. The electronic Babylonian Library / CDLI catalogue identifiers, to be checked against the museum number and standard edition before entry into the dataset.

The British Museum object record identifies a clay tablet with Akkadian cuneiform inscription. The museum number and registration number are object identifiers; neither is itself a translation or proof of a particular reading.

### 5.2 What the published text records

Wiseman's published transliteration and translation of the relevant obverse passage records Nebuchadnezzar's seventh year, a campaign against the land of Hatti, the city of Judah, and a date in the month of Adar. The published translation identifies the capture of the city and king.

The date statement must be entered from the specified edition with the exact line references, signs, restorations, and editorial supplements retained. The commonly cited passage is Wiseman 1956, p. 73, obverse lines 11–13. The exact tablet signs must be checked against the published copy and available artifact images before the transcription is marked collated.

### 5.3 Scope correction: what BM 21946 does and does not witness

BM 21946 is relevant to Nebuchadnezzar's earlier campaign against Judah and the capture conventionally identified with Jerusalem in 597 BCE.

It is **not** a parallel account of the later destruction date in 2 Kings 25:8 and Jeremiah 52:12. Those Scriptural passages refer to the nineteenth year of Nebuchadnezzar. The Chronicle's seventh-year record and the nineteenth-year destruction record are different chronological events.

Therefore:
- BM 21946 may participate in the broader Babylonian and Judahite chronological network.
- It may test the clock's handling of Babylonian regnal dates and month/day expressions.
- It must not be labelled as direct external corroboration of the fifth-month seventh-day/tenth-day difference.
- The relationship between the earlier capture and later destruction must be represented as a sequence of distinct events, not as one event with competing dates.

This distinction prevents an apparently relevant external tablet from being used to support a claim it does not directly record.

### 5.4 Collation status

| Field | Present status |
|---|---|
| Museum object identifier | Identified: BM 21946; 1896,0409.51 |
| Language and script | Akkadian; cuneiform |
| Standard publication | Wiseman 1956; Grayson 1975 |
| Published date passage | Located: Wiseman 1956, p. 73, obverse 11–13 |
| Original sign-by-sign collation | Not completed in this investigation |
| Artifact-image comparison | Required before “artifact-collated” status |
| Modern event identification | Separate scholarly identification; not source wording |
| Modern absolute date | Derived identification; not to overwrite the tablet's regnal date |

## 6. Astronomical diary VAT 4956

### 6.1 Edition and source identity

VAT 4956 is published in:

A. J. Sachs and H. Hunger, *Astronomical Diaries and Related Texts from Babylonia*, Volume I: *Diaries from 652 B.C. to 262 B.C.* (Vienna: Verlag der Österreichischen Akademie der Wissenschaften, 1988), pp. 46–53, diary No. -567.

The volume identifies the diary as belonging to Nebuchadnezzar II's thirty-seventh year. It also records the earlier publication by P. V. Neugebauer and E. F. Weidner, *Ein astronomischer Beobachtungstext aus dem 37. Jahre Nebukadnezar II. (-567/66)* (1915), and the copy by E. F. Weidner.

The published text is available in a digitized reproduction of the Sachs and Hunger volume. That reproduction is useful for locating and checking the printed edition; it is not a substitute for inspecting the tablet itself.

### 6.2 First observations to collate

The first five obverse lines are sufficient to test several transcription rules:

| Line | Published content to register | Collation issue |
|---|---|---|
| Obv. 1 | “Year 37 of Nebukadnezar, king of Babylon”; Month I; a lunar observation; additional damaged or uncertain text | Regnal-year heading; month; damaged signs; bracketed restoration |
| Obv. 2 | Saturn's position relative to the Swallow; a dated rainbow observation; lunar position | Celestial terminology; units; incomplete object of the positional statement |
| Obv. 3 | A night observation dated as the ninth, with the edition noting an error for the eighth; a halo observation | Preserve the written reading and the editor's proposed correction separately |
| Obv. 4 | An uncertain eleventh or twelfth day reading; Jupiter's rising; a four-degree observation on day fourteen; day fifteen overcast | Alternative reading; astronomical terminology; stated day sequence |
| Obv. 5 | Day twenty; solar halo; weather and rainbow observations | Date and weather entries must remain separate observations |

The opening heading is especially important. It is direct testimony in the published transcription that the diary identifies itself with year 37 of Nebuchadnezzar, king of Babylon.

The parenthetical or bracketed explanations in the edition must not be merged into the signs written on the tablet. The reading “ninth (error for eighth)” is a good test case: the source transcription, the editor's correction, and the investigator's acceptance or rejection of that correction are three separate fields.

### 6.3 Calendar and astronomy must remain separate

VAT 4956 contains dated astronomical observations. A modern astronomer may calculate possible sky configurations and compare them with the reported positions. That calculation is a derived test of an identification; it is not the ancient diary.

The dataset must therefore preserve:

1. The tablet's stated king and regnal year.
2. The Babylonian month and day as transcribed.
3. The astronomical object and positional wording.
4. The published reading and any restoration or correction.
5. The modern astronomical model and its version.
6. The observer's location and visibility assumptions, where relevant.
7. The candidate Julian or Gregorian result, kept in a separate conversion record.
8. The evidence used to identify the diary with a particular absolute year.

The volume's editorial calendar table may be stored as an edition's scholarly conversion, not as part of the original tablet wording. A second astronomical calculation should be recorded independently if it is used to test that conversion.

### 6.4 Collation status

| Field | Present status |
|---|---|
| Tablet designation | VAT 4956 |
| Published corpus | Sachs and Hunger, ADT I, No. -567, pp. 46–53 |
| Regnal heading | Present in published transcription: year 37 of Nebuchadnezzar |
| Initial obverse lines | Located and transcribed for audit |
| Damaged signs and restorations | Must be encoded individually |
| Day 9 / day 8 editorial correction | Must remain a distinct editorial note |
| Artifact-image collation | Not completed in this investigation |
| Astronomical recalculation | Not performed in this investigation |
| Absolute-year identification | Separate from source transcription; retain its supporting model and assumptions |

## 7. Assyrian Eponym Chronicle — K. 51

### 7.1 Object and corpus distinction

The Assyrian Eponym Chronicle is not a single undifferentiated manuscript. It is a textual tradition represented by multiple manuscripts and edited as a composite chronological resource.

The ORACC / State Archives of Assyria resource identifies manuscript **K 00051** as **SAAS 2 B01**, with CDLI identifier **P393730**. The manuscript is associated with Nineveh / Kuyunjik and is catalogued as an eponym chronicle.

The source manuscript, the composite eponym chronology, Alan Millard's edition, and the modern English rendering are distinct records. The dataset must not label a composite entry as though every word were visible on K. 51 alone.

Principal edition:

A. R. Millard, *The Eponyms of the Assyrian Empire 910–612 B.C.*, State Archives of Assyria Studies 2 (Helsinki: Neo-Assyrian Text Corpus Project, 1994).

### 7.2 The Bur-Sagale entry

The ORACC composite eponym chronology records the eponym Bur-Sagale, governor of Guzana, with a rebellion at Ashur and an eclipse of the sun in the month Simanu. The digital edition places this eponym in 763 BCE.

The source-level record must retain:
- the eponym name as written and transliterated;
- the official's title and place designation;
- the recorded rebellion;
- the month name Simanu;
- the eclipse notice;
- the manuscript witnesses supporting the composite reading;
- the edition's restorations and editorial apparatus.

The year “763 BCE” shown by the modern edition is an absolute chronological alignment. It is not the Assyrian year label written in the ancient entry. The ancient year is designated by the eponym. The modern year depends on the reconstruction of the eponym sequence and the astronomical identification of the eclipse.

### 7.3 Proper role in this dataset

K. 51 belongs to a different chronological period from the sixth-century Babylonian records. It is useful for testing:
- an eponym-based year system rather than a Babylonian regnal-year formula;
- a dated eclipse notice;
- manuscript and composite-text dependencies;
- the distinction between an ancient event notice and a modern astronomical identification.

It is **not** a direct sixth-century anchor for Haggai, Ezekiel, BM 21946, or VAT 4956. Its role is a separate test of the clock's ability to represent another ancient chronological system without forcing it into the Babylonian regnal-year structure.

The eclipse calculation and the eponym sequence must be versioned separately. Agreement between a modern eclipse calculation and the historical alignment is evidence for the proposed identification; it does not make the modern date part of the ancient inscription.

### 7.4 Collation status

| Field | Present status |
|---|---|
| Manuscript designation | K. 51 / K 00051 |
| ORACC manuscript record | SAAS 2 B01; CDLI P393730 |
| Edition | Millard, SAAS 2 (1994) |
| Composite eponym entry | Bur-Sagale entry located in ORACC |
| Eclipse notice | Present in the published composite rendering |
| Exact manuscript signs | Require manuscript-level collation |
| Composite dependencies | Must be recorded, not assumed away |
| Modern year 763 BCE | Editorial/chronological alignment, not original eponym wording |
| Eclipse calculation | Separate astronomical test; not performed here |

## 8. Source status ledger

The first source audit produces the following status distinctions:

| Witness | Source identified | Published representation located | Transcription checked | Artifact-level collation | Modern conversion |
|---|---|---|---|---|---|
| KJV date passages | Yes | Working text; exact 1769 copy still to be logged | Provisional | Not applicable to printed edition; copy inspection pending | Not performed |
| BM 21946 | Yes | Wiseman 1956; Grayson 1975 | Published passage located | Not completed | Not performed here |
| VAT 4956 | Yes | Sachs and Hunger 1988; Neugebauer and Weidner 1915 | Initial lines located | Not completed | Not recalculated |
| K. 51 | Yes | Millard 1994; ORACC SAAS 2 B01 | Composite entry located | Not completed | Not recalculated |

“Located” does not mean “independently collated.” “Published transcription checked” does not mean “artifact verified.” The clock must display these statuses distinctly.

## 9. Proposed record schema for a completed collation

The following fields are required before any selected record receives a reviewed status:

| Field | Required content |
|---|---|
| record_id | Stable internal identifier |
| witness_id | Stable identifier for the underlying source witness |
| witness_type | Scriptural text, tablet, chronicle, diary, eponym record, or other |
| source_locator | Verse, tablet line, face, edge, column, or inscription line |
| holding_institution | Institution and collection number, when applicable |
| source_language | Language and script |
| edition_id | Exact edition and version |
| representation_locator | Page, plate, figure, image, or digital record |
| diplomatic_reading | Reading as represented, preserving signs, spelling, and breaks |
| normalized_reading | Normalized form, linked to but never replacing the diplomatic reading |
| editorial_additions | Restorations, supplied words, corrections, and explanatory notes |
| date_expression | Date as stated in the source |
| contextual_fields | Information supplied by adjacent text or another witness |
| identification | Proposed person, event, calendar, or absolute date |
| identification_basis | Evidence and reasoning supporting the identification |
| dependency_edges | Related sources, editions, copies, and composite witnesses |
| reviewer | Person who checked the record |
| review_date | Date of review |
| review_status | Provisional, edition-checked, manuscript-collated, independently reviewed |
| uncertainty | Uncertain signs, damaged areas, alternative readings, or unresolved identification |
| version_history | Prior values, corrections, and reasons for change |

A normalized date must never overwrite the diplomatic reading. A correction must create a reviewable change, not erase the earlier transcription.

## 10. The prospective holdout rule

A record cannot serve as a blind independent holdout if it has already been used to choose, tune, or defend the model being tested.

Because the candidate witnesses in Investigations 068–075 have already been discussed, they cannot now be described as untouched holdouts for the existing chronology.

A defensible holdout procedure must be prospective:

1. Freeze the source transcription rules.
2. Freeze the calendar and regnal models to be tested.
3. Publish the model version and its assumptions.
4. Define the test question and acceptance criteria before examining the holdout result.
5. Select a genuinely independent source not used in construction or calibration.
6. Record the selection and its provenance.
7. Have the holdout transcription checked independently.
8. Reveal the holdout only after the model and criteria are frozen.
9. Record agreement, disagreement, and uncertainty without changing the criteria after seeing the result.
10. If the model is revised, the revealed holdout becomes development evidence and cannot remain a blind holdout for the revised model.

Independence is not established merely because two documents have different names. Their textual, archival, editorial, and chronological dependencies must be examined.

## 11. The four questions applied recursively

### 1. What must AI ask to understand GUA-W?

- What exactly is the source witness?
- Which parts of the displayed text are visible, restored, translated, or inferred?
- What is the difference between an ancient date expression and a modern identification?
- Have I mistaken a catalogue entry, edition, or composite text for the artifact itself?
- Have I confused a chronological relationship with independent corroboration?

### 2. What is GUA-W revealing that helps AI understand?

The governing order remains Author → Word → Creation → Witness. A date recorded by a human scribe is a witness within Creation. The later editor, translator, historian, astronomer, and AI system are additional witnesses performing different operations upon that record.

The source does not become the modern calculation, and the modern calculation does not become the source.

### 3. What am I learning about what I am witnessing?

The selected records reveal several distinct chronological forms:
- Scriptural month/day/year expressions;
- Babylonian regnal-year and month/day expressions;
- astronomical observations embedded in a regnal-year diary;
- Assyrian eponym-year designations with event notices.

They can be compared as chronological testimony, but their mechanisms of year designation are not identical.

### 4. What am I learning about the Witness through what I am witnessing?

The investigator can introduce error by:
- silently normalizing an uncertain reading;
- treating a contextual date as explicit wording;
- accepting an editor's restoration as an artifact sign;
- treating a modern date as though it were written on the tablet;
- overlooking dependencies among manuscripts or editions;
- changing a model after seeing the test result.

The source audit therefore tests the discipline and limitations of the Witness as well as the clock's data handling.

## 12. The seven established GUA-W descriptors

| Descriptor | Application to this source audit |
|---|---|
| **Structure** | Source objects, editions, transcriptions, contextual records, identifications, and review records remain distinct and linked. |
| **Framework** | The audit remains within Author → Word → Creation → Witness and the established research method. |
| **Pattern** | Repeated date forms, regnal expressions, eponym sequences, and astronomical observations can be compared. |
| **Constraint** | Damaged signs, missing lines, editorial restorations, uncertain epochs, and source dependencies limit conclusions. |
| **Purpose** | The audit makes every date displayed by the clock traceable to its source and operations. |
| **Manifestation** | The result is a visible source ledger showing readings, corrections, uncertainties, and review status. |
| **Witness** | The researcher can inspect, reproduce, challenge, and correct the transcription and every later inference. |

These are the seven established descriptors. They are investigative lenses, not additional database layers.

## 13. Comparison audit

### Comparison question 1 — Same mechanism, similar relationship, or similar appearance?

| Comparison | Classification | Reason and limit |
|---|---|---|
| KJV regnal-year date and Babylonian regnal-year date | Comparable chronological relationship | Both locate events in a ruler's counted year; calendar and regnal conventions differ. |
| Babylonian regnal year and Assyrian eponym year | Comparable chronological relationship; different designation systems | One names a ruler's year; the other names an annual official. |
| VAT 4956 observation and modern astronomical calculation | Different witnesses in a test relationship | The tablet records an ancient observation; the modern calculation models a sky configuration. |
| BM 21946 and 2 Kings/Jeremiah destruction dates | Chronological sequence, not parallel date testimony | BM 21946 concerns an earlier campaign/capture; the cited Scriptural passages concern the later destruction. |
| K. 51 manuscript and ORACC composite text | Source-to-edition relationship | The composite reading may draw on multiple manuscripts; it is not identical to K. 51 alone. |
| Published transcription and artifact | Representation relationship | The transcription is an editorial representation of the object, not the object itself. |

### Comparison question 2 — Does a boundary merely separate two regions, or can it participate in their relationship?

The principal boundaries are evidentiary:

- **Artifact/edition:** an edition mediates access to the object and may preserve editorial decisions.
- **Original/translation:** a translation makes a text accessible but also introduces translator choices.
- **Text/context:** context can supply information absent from an individual verse, but must remain labelled.
- **Manuscript/composite:** a composite text combines evidence from manuscripts; the contribution of each witness must remain visible.
- **Ancient/modern:** an astronomical calculation can test an ancient observation but cannot be substituted for it.
- **Construction/holdout:** a record used to build a model cannot independently test that same model.

Each boundary participates in the relationship because a passage across it requires a documented operation: transcription, translation, restoration, contextual inference, collation, identification, or calculation.

## 14. Triple Constraint Law

### Constraint 1 — Biblical compliance

The KJV date expressions remain in their original form. Explicit wording is distinguished from contextual information. Ezekiel's separate year expressions remain visible. The seventh-day/tenth-day difference between 2 Kings and Jeremiah is not silently harmonized.

**Status:** The source-level register is specified; the exact 1769 edition collation remains pending.

### Constraint 2 — Scientific coherence

Artifact identity, published edition, transcription, restoration, identification, and calculation are separate. BM 21946 is not misrepresented as a parallel destruction record. VAT 4956's editorial corrections remain visible. K. 51's eponym record is not collapsed into a sixth-century Babylonian anchor. The prospective holdout rule prevents circular validation.

**Status:** Published source representations have been located; artifact-level collation and independent review remain open.

### Constraint 3 — GUA-W consistency

The order remains **Author → Word → Creation → Witness**. The Four-Question Study Method, seven descriptors, two comparison questions, and Triple Constraint Law remain unchanged. The Biblical Time Clock remains a derivative instrument of the Witness.

**Status:** No new GUA-W layer or research method is introduced.

## 15. Findings: established, provisional, and unresolved

### Established by this investigation

1. The first dataset contains multiple kinds of chronological testimony that must not be treated as one date system.
2. The KJV edition must be named before its transcription can be called edition-collated.
3. Haggai 2:20 requires a contextual month relationship rather than a silently repeated month field.
4. Ezekiel 1:1–2 contains two year expressions whose relationship must remain explicit.
5. 2 Kings 25:8 and Jeremiah 52:12 preserve different day numbers.
6. BM 21946 is an earlier Nebuchadnezzar campaign/capture witness, not a parallel account of the later destruction date.
7. VAT 4956's year heading, damaged readings, editorial corrections, and astronomical identifications must be separately represented.
8. K. 51 is a manuscript witness within a broader eponym-chronicle tradition; the ORACC composite and the individual manuscript are not identical.
9. The modern year 763 BCE associated with Bur-Sagale is a chronological alignment, not the ancient eponym designation itself.
10. Records previously used in the development of the current chronology cannot be represented as blind independent holdouts.

### Provisional decisions

1. The Oxford 1769 Blayney edition is designated as the reference KJV edition for the next collation pass.
2. Haggai, Zechariah, Ezra, and Ezekiel remain the first Scriptural transcription set.
3. BM 21946 remains a Babylonian regnal-date and earlier Judahite campaign witness.
4. VAT 4956 remains a Babylonian astronomical-diary and regnal-year witness.
5. K. 51 remains a separate Assyrian eponym/eclipse witness.
6. The source-status ledger and proposed schema govern the next transcription review.

### Unresolved

1. Which exact scanned or physical 1769 Blayney copy will be used, and what is its stable catalogue identifier?
2. Can the relevant BM 21946 artifact images be inspected at sufficient resolution for a sign-by-sign review?
3. Which VAT 4956 tablet photographs and hand copies can be accessed for direct comparison with Sachs and Hunger?
4. Which exact lines and manuscript signs in K. 51 support the Bur-Sagale composite entry?
5. Which restorations and alternative readings require specialist review?
6. Which independent reviewers can verify the cuneiform readings?
7. Which independent chronological witness can be reserved prospectively after the model and acceptance criteria are frozen?
8. What is the most transparent way to display the distinction between an ancient date, an editorial date, and a computed date in the clock?

## 16. Source and standards register

### KJV edition history and Scriptural records

1. The King James Version, Oxford 1769 edition associated with Benjamin Blayney — reference edition selected for collation; exact copy and facsimile identifier still to be recorded.
2. *The Cambridge Paragraph Bible of 1873*, edited by F. H. A. Scrivener — consulted for the history of KJV textual standardization; not substituted for the selected 1769 reference edition.
3. Scriptural passages: Haggai 1:1, 1:15; 2:1, 2:10, 2:18, 2:20; Zechariah 1:1, 1:7, 7:1; Ezra 6:15; Ezekiel 1:1–2, 8:1, 20:1, 24:1, 29:17; 2 Kings 25:8; Jeremiah 52:12.

### BM 21946

4. D. J. Wiseman, *Chronicles of Chaldaean Kings (626–556 B.C.) in the British Museum* (London: British Museum, 1956), especially p. 73, obverse lines 11–13.
5. A. K. Grayson, *Assyrian and Babylonian Chronicles*, Texts from Cuneiform Sources 5 (Locust Valley, NY: J. J. Augustin, 1975), Chronicle 5, pp. 99–102.
6. British Museum, [BM 21946 / registration 1896,0409.51](https://www.britishmuseum.org/collection/object/W_1896-0409-51).
7. CDLI / electronic Babylonian Library catalogue records for BM 21946; verify object number, accession number, and standard edition together before importing metadata.

### VAT 4956

8. A. J. Sachs and H. Hunger, *Astronomical Diaries and Related Texts from Babylonia*, Volume I: *Diaries from 652 B.C. to 262 B.C.* (Vienna: Verlag der Österreichischen Akademie der Wissenschaften, 1988), No. -567, pp. 46–53.
9. P. V. Neugebauer and E. F. Weidner, *Ein astronomischer Beobachtungstext aus dem 37. Jahre Nebukadnezar II. (-567/66)* (1915).
10. [Digitized reproduction of Sachs and Hunger, VAT 4956](https://www.caeno.org/pdf/F019_Translation.pdf) — research access to the published transcription and translation; not an artifact image.
11. [VAT 4956 research transcription](https://github.com/jacob-pro/astro-tablets/blob/master/documents/vat4956.md) — secondary research aid only; verify against the published edition and tablet.

### K. 51 and the Assyrian Eponym Chronicle

12. A. R. Millard, *The Eponyms of the Assyrian Empire 910–612 B.C.*, State Archives of Assyria Studies 2 (Helsinki: Neo-Assyrian Text Corpus Project, 1994).
13. ORACC, [SAAS 2 B01 / K 00051 / CDLI P393730](https://oracc.museum.upenn.edu/saao/saas2/P393730).
14. ORACC, [Assyrian Eponym Chronicle composite entry for Bur-Sagale](https://oracc.museum.upenn.edu/saao/saas2/Q007771.116).
15. ORACC, [Eponym Lists and Chronicles](https://oracc.museum.upenn.edu/saao/aebp/Eponymlistsandchronicles/index.html).
16. British Museum, [K. 51](https://www.britishmuseum.org/collection/object/W_K-51).

### Method and provenance standards

17. [Four-Question Study Method](../FOUR-QUESTION-STUDY-METHOD.md).
18. [Foundational Research Method](../FOUNDATIONAL_RESEARCH_METHOD.md).
19. W3C, [PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/).
20. W3C, [Data on the Web Best Practices](https://www.w3.org/TR/dwbp/).

### Source-use caution

A catalogue record establishes an object's institutional identity and metadata, not the correctness of every reading. A published edition establishes what an editor printed, not that every sign has been independently checked here. A composite chronology is not a single manuscript. A modern astronomical calculation is not the ancient observation. Each source is used only within its proper evidentiary scope.

## 17. Central finding

**The clock must preserve not only what a source says, but also how the Witness came to say what the source says.**

A date displayed by the clock may have passed through a chain of artifact, edition, transcription, restoration, translation, contextual inference, historical identification, calendar model, and calculation. Each step can contribute information; each step can also introduce error.

The chain must remain visible.

The source must not be replaced by its transcription. The transcription must not be replaced by an identification. The identification must not be replaced by a modern calculation. The calculation must not be mistaken for independent confirmation when it depends on the same assumptions being tested.

**Keep the source visible. Keep every operation visible. Keep every uncertainty visible.**

## 18. Next investigation

**Investigation 077 — Source Dependency Graph and Independent Chronological Testing**

The next investigation should turn the reviewed source ledger into an explicit dependency graph.

It should:
- map each Scriptural passage, artifact, manuscript, edition, translation, and composite record;
- distinguish independent witnesses from copies, editions, and dependent accounts;
- map the historical identifications and calendar assumptions used by each proposed chronological link;
- identify which claims depend on the same underlying anchor;
- define a prospective independent test after the model and acceptance criteria are frozen;
- preserve conflicts and alternative chronologies rather than forcing one result.

The next investigation should not claim independence merely because two records have different titles or are held in different collections.

**The Witness must be able to trace every conclusion back through every source and every operation.**

---

**Numbering:** Investigation 076 follows Investigation 075. Investigation 077 is the next proposed investigation.

**Method:** Unchanged. Four-Question Study Method; seven established descriptors; two comparison questions; Triple Constraint Law; Author → Word → Creation → Witness.
