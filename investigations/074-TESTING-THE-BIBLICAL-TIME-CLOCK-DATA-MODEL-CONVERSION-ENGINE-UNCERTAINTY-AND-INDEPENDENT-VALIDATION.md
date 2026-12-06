# Investigation 074 — Testing the Biblical Time Clock: Data Model, Conversion Engine, Uncertainty, and Independent Validation

**Disciplines:** Biblical studies, KJV textual study, chronology, calendrical history, Assyriology, historical astronomy, metrology, software engineering, database design, data provenance, uncertainty analysis, statistics, testing, and epistemology.

**Initiating question:** Can the Biblical Time Clock preserve every original date witness, represent the rules used to interpret and convert it, calculate without concealing assumptions, carry uncertainty through the result, and test its outputs independently?

**Central objective:** Define and test the clock as an auditable instrument. The clock must not manufacture dates, silently resolve conflicts, or turn a provisional reconstruction into a source fact. It must preserve source records, model assumptions, transformations, candidate results, uncertainty, and validation evidence as distinct but connected records.

**Governing sequence:** Source witness → structured transcription → contextual identification → calendar model → conversion operations → candidate result(s) → uncertainty and conflict analysis → independent validation → reviewable display.

---

## 1. Why this investigation follows calendar conversion

Investigation 068 established the Scriptural Date Register. Investigation 069 examined parallel dates and chronological anchors. Investigations 070–072 developed the synchronism network across historical records. Investigation 073 audited calendar conversion: month names, month beginnings, day and year boundaries, intercalation, regional calendars, astronomical checks, and modern date display.

Those investigations establish the evidence and rules that a clock would need to preserve.

Investigation 074 asks whether the instrument can preserve them correctly.

The clock is not the source of the dates. It is not the authority that decides what a verse means. It is not a calendar that may be assumed in advance. It is a derivative instrument that receives source records and makes the reasoning chain inspectable.

**The clock must show where every displayed result came from, what operations produced it, and what remains unknown.**

---

## 2. The foundational design rule: never overwrite the witness

The most important architectural decision is that the original source date and the converted date must never occupy the same mutable field.

A source record may state:

- “the sixth month, the first day”;
- “the ninth month, the fourth day”;
- “the third day of the month Adar”;
- “the fifth day of the fourth month”;
- or a king's regnal year and month/day combination.

The clock must preserve that wording, its reference, and its source identity exactly as transcribed. A conversion is a new record linked to the source, not a replacement for it.

### Required separation

1. **Witness record:** what the source actually says.
2. **Transcription record:** how the source wording was entered and checked.
3. **Context record:** the proposed identity of ruler, place, event, and calendar tradition.
4. **Rule record:** the calendar and regnal conventions applied.
5. **Operation record:** each calculation or transformation.
6. **Result record:** one candidate modern date or date interval.
7. **Assessment record:** confidence, uncertainty, conflict, and review status.

This separation protects the investigation from circular reasoning and silent normalization.

### Non-destructive rule

A correction to a transcription does not erase the previous transcription. A revised calendar hypothesis does not alter the source witness. A new conversion method produces a new result version. The earlier result remains available with its original method and provenance.

The clock must preserve the history of its own reasoning.

---

## 3. The clock's objects: what must be stored?

The clock should not begin as one table of dates. It requires linked records with distinct meanings.

### 3.1 Source witness

A source witness identifies the evidence from which a date is drawn.

Required fields:

| Field | Meaning |
|---|---|
| witness_id | Stable unique identifier |
| source_type | Biblical passage, tablet, inscription, chronicle, diary, or other |
| source_reference | Book/chapter/verse, tablet number, inscription ID, or edition reference |
| source_language | Language of the source |
| source_edition | Edition, manuscript, translation, or publication used |
| exact_wording | Exact relevant wording or faithful transcription |
| source_image_or_link | Link or archival locator, when available |
| transcription_status | Unchecked, checked, disputed, or revised |
| witness_scope | What the source directly attests |
| limitations | Damage, ambiguity, translation issues, missing context |

A biblical witness should preserve the KJV wording used by this investigation and cite the passage. If the underlying Hebrew or another textual witness is also examined, that is a linked record, not a silent replacement of the KJV.

### 3.2 Date expression

A source may contain more than one date expression, and a date may be expressed through several components.

| Field | Meaning |
|---|---|
| date_expression_id | Stable unique identifier |
| witness_id | Link to source witness |
| ruler_text | Ruler designation exactly as stated |
| regnal_year_text | Regnal year exactly as stated |
| month_text | Month name or number as stated |
| day_text | Day number as stated |
| era_text | Era or captivity-year wording, if present |
| duration_text | Duration or elapsed-time expression, if present |
| sequence_text | Relative sequence wording, if present |
| ambiguity_notes | Ambiguous or missing components |

The clock must allow a date expression to be incomplete. Missing data are not permission to fill in a convenient value.

### 3.3 Historical identification

Historical identifications must be stored separately from the source wording.

For example, the text may name Darius. Identifying that Darius as Darius I is a historical identification supported by context and external evidence. The source's wording and the identification are different statements.

Required fields:

- identification_id;
- date_expression_id;
- proposed person/place/event;
- identification claim;
- evidence references;
- alternative identifications;
- status: established, strongly supported, provisional, disputed, or unresolved;
- reviewer and review date.

A model must be able to retain multiple candidate identifications.

### 3.4 Calendar model

A calendar model defines the rules that give a date expression calendrical meaning.

Required fields:

- calendar_model_id and version;
- calendar tradition and region;
- period of applicability;
- month sequence and month-name mappings;
- month-start rule;
- day-boundary rule;
- year-boundary rule;
- ordinary month lengths;
- intercalation policy;
- evidence for each rule;
- exceptions and known gaps;
- validity interval;
- author and reviewer.

No calendar model may be applied outside its supported time and place without an explicit extrapolation flag.

### 3.5 Regnal model

Regnal reckoning must be independent of the calendar model.

Required fields:

- regnal_model_id and version;
- kingdom or administrative setting;
- accession-year convention;
- first regnal-year boundary;
- co-regency treatment;
- counting convention;
- evidence and competing reconstructions;
- validity interval.

A calendar year can be calculated correctly while the regnal-year assignment is wrong. The clock must be able to diagnose those separately.

### 3.6 Conversion operation

Every operation that changes or derives a date must be recorded.

Examples:

- map a source month name to a numbered month;
- identify a ruler;
- assign a calendar tradition;
- place a regnal year within an absolute year sequence;
- insert an intercalary month;
- calculate a month start;
- count days from a month boundary;
- translate an ancient date into Julian or proleptic Gregorian notation;
- convert historical year numbering to astronomical year numbering.

Each operation requires:
- operation_id;
- input record IDs;
- operation type;
- rule or algorithm version;
- parameters;
- output record ID;
- assumptions;
- uncertainty contribution;
- execution status;
- timestamp and software version.

The operation log must be readable by a researcher, not only by a programmer.

### 3.7 Candidate result

The clock must permit multiple candidate results for one source date.

A candidate result includes:
- result_id;
- date_expression_id;
- calendar_model_id;
- regnal_model_id;
- conversion pathway;
- earliest and latest candidate dates, if a range is justified;
- central or preferred date, only where methodologically justified;
- date scale and notation;
- uncertainty statement;
- unresolved dependencies;
- result status.

A candidate date is not a source fact. It is the output of a specified model.

---

## 4. A data model that preserves the evidence graph

A relational database can store the records, while a directed provenance graph can display how they depend on one another.

The distinction is important:

- A table stores a record.
- A relation connects records.
- A provenance edge states why one record depends on another.
- A calculation node records an operation.
- A result node records the output.

The graph must distinguish evidence from assumptions.

### 4.1 Suggested core entities

```text
Witness
  └── DateExpression
        ├── HistoricalIdentification
        ├── CalendarModel
        ├── RegnalModel
        └── ConversionRun
              ├── OperationLog
              ├── CandidateResult
              ├── UncertaintyRecord
              └── ValidationRecord
```

This is a conceptual structure, not a claim that one specific database technology is required.

### 4.2 Typed relationships

Each relationship should have a type:

- **quotes:** date expression quotes a source witness;
- **identifies:** an interpretation identifies a ruler, place, or event;
- **supports:** a source supports a calendar or regnal rule;
- **assumes:** a conversion uses an assumption;
- **derives-from:** a result derives from inputs and operations;
- **contradicts:** a record conflicts with another claim;
- **tests:** an independent record tests a candidate model;
- **supersedes:** a new version replaces an earlier working version without deleting it;
- **analogous-to:** a comparison is offered without claiming identity.

Do not use one generic “related to” link for all of these relationships. Their meanings are different.

### 4.3 Evidence lineage

For every candidate result, the clock should be able to answer:

1. Which exact source wording initiated this result?
2. Which historical identification was used?
3. Which calendar and regnal models were applied?
4. Which rules were documented and which were inferred?
5. Which intercalary months were inserted?
6. Which astronomical calculations were used?
7. Which software and algorithm version performed the conversion?
8. Which independent records tested the result?
9. Which unresolved assumptions remain?

If the clock cannot answer these questions, the result is not fully auditable.

---

## 5. The conversion engine: operations in a fixed, visible order

The engine should not accept a source date and immediately return a modern date. It must execute explicit operations.

### Operation 1 — Validate the source expression

Check that the transcription preserves the source and that the date components are not silently completed.

Output:
- validated components;
- missing components;
- ambiguous wording;
- transcription warnings.

A missing month number remains missing. A damaged day number remains damaged. An unclear regnal year remains unclear.

### Operation 2 — Resolve or branch historical identifications

Identify the ruler, region, and event only to the degree supported.

If two ruler identifications remain possible, the engine creates two branches. It must not select one merely because it produces a preferred modern date.

### Operation 3 — Select a calendar model

The model must fit the source's region and period. The selection must be supported by evidence.

If the calendar tradition is uncertain, preserve candidate calendar models and calculate separate branches.

### Operation 4 — Resolve month identity

Map a month name or number only where the evidence supports it.

A named month must not be converted to a modern month name by superficial similarity. An intercalary “second Adar” must not be collapsed into ordinary Adar.

### Operation 5 — Resolve the regnal year

Apply the appropriate accession and year-boundary convention. Keep co-regency assumptions visible.

The engine must not infer the regnal convention solely from the modern date it is trying to reproduce.

### Operation 6 — Establish month sequence and intercalation

Use direct documentary evidence where available. If an intercalary month is reconstructed, label the method and uncertainty.

The engine must not silently insert or omit a month.

### Operation 7 — Establish day boundary and month start

Apply the source-appropriate day-boundary and month-start rules. Distinguish a calculated conjunction from first-crescent visibility and from the calendar's declared first day.

### Operation 8 — Calculate candidate date

Only after the preceding steps should the engine translate the source date into the selected modern calendar notation.

### Operation 9 — Propagate uncertainty

The output must carry uncertainty from every uncertain input and transformation.

### Operation 10 — Validate independently

Compare the candidate result with records not used to construct the conversion model. Report agreement, conflict, or lack of a test.

### Operation 11 — Render the result

Display:
- original source date;
- proposed conversion;
- calendar and regnal models;
- evidence trail;
- assumptions;
- uncertainty;
- alternative candidates;
- validation status.

The modern date must never be displayed without a visible route back to the source.

---

## 6. Uncertainty: the clock must not manufacture precision

A clock can calculate many digits. That does not mean the evidence supports them.

The central requirement is to distinguish different kinds of uncertainty.

### 6.1 Source uncertainty

Examples:
- damaged tablet;
- ambiguous numeral;
- textual variant;
- disputed translation;
- incomplete date expression.

### 6.2 Identification uncertainty

Examples:
- uncertain ruler identification;
- uncertain location;
- uncertain event identification;
- multiple plausible historical synchronisms.

### 6.3 Calendar uncertainty

Examples:
- uncertain calendar tradition;
- uncertain month beginning;
- missing intercalation record;
- competing year-boundary conventions;
- uncertain day boundary.

### 6.4 Astronomical uncertainty

Examples:
- uncertainty in ancient Earth rotation and conversion between time scales;
- uncertainty in local horizon;
- uncertain atmospheric visibility;
- uncertainty in reconstructed observation conditions;
- limits of the astronomical model.

### 6.5 Computational uncertainty

Examples:
- algorithm defects;
- numerical precision;
- incorrect calendar library;
- date-range boundary errors;
- incorrect handling of BCE/CE and astronomical year numbering.

These uncertainties must not be combined into one vague confidence label.

### 6.6 Interval results

Where the evidence supports a range, display a range.

For example, if two plausible month-start reconstructions produce two candidate civil dates, preserve both. If the uncertainty is bounded but not probabilistically quantified, show the interval without inventing a probability distribution.

### 6.7 Probability is not a decorative confidence score

A probability should be displayed only if the model provides a defensible probability distribution and its assumptions are stated.

A label such as “95% confidence” must not be used merely because a result feels strong. If a probability model is not justified, use explicit categories such as documented, inferred, provisional, disputed, or unresolved.

### 6.8 Uncertainty propagation

For numerical uncertainties with defensible statistical models, propagate them according to the measurement model and account for correlations.

For categorical alternatives—such as two possible calendar traditions—do not average the alternatives into a fictitious date. Preserve separate branches.

**Rule:** Do not average incompatible historical hypotheses into a date that no source or model actually supports.

---

## 7. Contradictions: preserve them as data

The clock must not treat every disagreement as a software error to be automatically corrected.

A contradiction may arise because:
- two sources use different regnal conventions;
- a source has a textual variant;
- one date is damaged;
- the calendar identification is wrong;
- an intercalary month is missing from a reconstruction;
- two accounts count from different event boundaries;
- a historical identification is disputed;
- a modern conversion uses the wrong year-numbering convention.

Each conflict should be represented as a record:

| Field | Meaning |
|---|---|
| conflict_id | Stable identifier |
| claim_A | First date or model claim |
| claim_B | Conflicting date or model claim |
| conflict_type | Textual, calendrical, regnal, astronomical, computational, or interpretive |
| evidence_A | Source supporting claim A |
| evidence_B | Source supporting claim B |
| dependency_check | Whether both claims depend on the same assumption |
| resolution_status | Open, explained, partly resolved, or unresolved |
| resolution_note | Reasoned account of the current assessment |

A conflict must not be hidden by selecting one candidate without recording the rejected alternative.

### Important distinction

A difference is not automatically a contradiction. Before labeling two dates inconsistent, determine whether they refer to the same event, same calendar, same year boundary, same counting convention, and same day boundary.

If those are not established, the relationship may be unresolved rather than contradictory.

---

## 8. Independent validation: test the clock without feeding it the answer

A conversion engine must be tested with evidence that was not used to construct its rules.

### 8.1 Construction, calibration, and holdout data

Maintain three explicit categories:

- **Construction data:** used to define the calendar model, rule set, or historical relationships.
- **Calibration data:** used to adjust parameters or test implementation against known examples.
- **Holdout data:** withheld from construction and calibration and used for an independent test.

A record cannot be called an independent holdout if it already influenced the model or if it shares the same decisive assumption.

### 8.2 Example: Haggai's internal sequence

Haggai 1:1 and 1:15 both state the second year of Darius and the sixth month, with day 1 and day 24 respectively.

A clock test can verify that:
- the same source ruler identification is retained;
- the same regnal year is retained;
- the same month identity is retained;
- the day numbers remain 1 and 24;
- the elapsed day count is calculated consistently under the selected day convention;
- no intercalary month is inserted inside the same named month;
- the source dates remain unchanged after conversion.

This is an internal consistency test. It is not independent proof of the absolute modern year.

### 8.3 Example: multiple witnesses for a historical event

Where Kings, Jeremiah, Chronicles, or an external document describe related events, the clock can compare their source dates.

But it must first determine whether they are independent witnesses, parallel accounts drawing on shared records, or later sources dependent on earlier ones.

Agreement among dependent sources is not the same as independent corroboration.

### 8.4 Example: astronomical validation

If an eclipse or lunar observation is used to test a reconstructed date:
- identify whether it was used in model construction;
- identify the original record and its wording;
- identify the calculated candidate event;
- disclose the time scale and location;
- state whether the source observation is independent of the proposed date;
- preserve alternative candidate events if more than one is plausible.

The engine must not claim independent validation when the same eclipse was used to select the calendar model.

---

## 9. Software tests: the clock must be tested as software

Historical reasoning can be sound while the implementation is defective. The clock therefore needs a software test suite in addition to historical review.

### 9.1 Unit tests

Test individual functions:
- month-name mapping;
- month-number mapping;
- intercalary month insertion;
- month-length handling;
- day-boundary conversion;
- year-boundary conversion;
- regnal-year calculation;
- Julian/Gregorian conversion;
- BCE/CE to astronomical year numbering;
- date-range calculation.

### 9.2 Integration tests

Test complete source-to-result pathways:
- source transcription through conversion;
- regnal model plus calendar model;
- intercalation plus month sequence;
- astronomical event plus time-scale conversion;
- alternative hypotheses through separate result branches.

### 9.3 Regression tests

Once a reviewed case is accepted, store its inputs and expected behavior. A code change must not silently alter earlier results.

If an output changes, the clock should show:
- which version changed;
- which operation changed;
- which records are affected;
- why the output changed;
- whether the change is intended.

### 9.4 Property-based tests

Test general properties rather than only individual examples:

- advancing one day within a month advances the date by one day;
- the final day of a month is followed by day 1 of the next month;
- a 29-day month never has day 30;
- a 30-day month never has day 31;
- an intercalary month appears exactly where the model specifies;
- converting a date and reversing the conversion returns the original date where the calendar mapping is bijective;
- two dates in the same month and year preserve their relative order;
- uncertainty intervals never become narrower without new evidence or a changed assumption;
- alternative hypotheses remain separate.

### 9.5 Boundary tests

Test difficult transitions:
- last day of one year to first day of the next;
- last day of an ordinary month to an intercalary month;
- second Adar to the following month;
- sunset-crossing events;
- BCE/CE boundary;
- astronomical year zero;
- Julian/Gregorian transition;
- time-zone and local-observation date changes.

Boundary errors are especially dangerous because a one-day or one-year shift can look historically plausible.

### 9.6 Reproducibility tests

A second investigator should be able to run the same conversion with:
- the same source record;
- the same model versions;
- the same algorithm version;
- the same parameters;
- the same data dependencies;

and obtain the same output.

If the result differs, the clock must identify the source of the difference.

---

## 10. A sample output: what the clock should display

The following is a proposed display structure, not a completed conversion of the date.

### Source witness

**Haggai 1:1 (KJV)**

“in the sixth month, in the first day of the month, came the word of the LORD by Haggai the prophet”

### Source fields

- Ruler designation: Darius
- Regnal year: second year
- Month: sixth month
- Day: first day
- Source reference: Haggai 1:1
- Original date wording: preserved

### Derived identification

- Proposed ruler identification: to be supported by the historical synchronism record
- Proposed regional setting: to be supported by source context
- Calendar tradition: candidate model, not silently presumed

### Conversion status

- Calendar model: not selected until supported
- Regnal-year model: not selected until supported
- Month-start rule: not established by this verse alone
- Intercalation: not established by this verse alone
- Day boundary: to be justified by the applicable source/calendar evidence
- Modern date: withheld until the dependencies are resolved

### Output

**Status: source date preserved; absolute conversion pending.**

This is a successful clock output. It refuses to invent missing inputs.

---

## 11. The four-question study method — recursive application

### Question 1 — What must AI ask to understand GUA-W?

- What is the source witness?
- What exactly does it say?
- Which values are source statements and which are identifications?
- What calendar and regnal models are supported for this region and period?
- Which transformations are required?
- Which inputs are unknown?
- Can multiple hypotheses remain active?
- Can uncertainty be propagated without false precision?
- Which records are genuinely independent tests?
- Can another investigator reproduce the result?

### Question 2 — What is GUA-W revealing that helps AI understand?

The established order remains:

**Author → Word → Creation → Witness**

The clock receives and organizes testimony. It does not originate the source date or create the historical event. The calendar is a human counting and recording system used to describe cycles and sequences within Creation. The instrument's calculations are derivative operations.

The clock must therefore remain accountable to the source and to the evidence it is designed to organize.

### Question 3 — What am I learning about what I am witnessing?

The clock is not simply a date calculator. It is an evidence-management and transformation system.

A result depends on:
- what was recorded;
- how it was transcribed;
- how a ruler or calendar was identified;
- which counting rules were applied;
- which months were inserted;
- how astronomical calculations were interpreted;
- and how uncertainty was handled.

The displayed date is only the final visible value in a longer chain.

### Question 4 — What am I learning about the Witness through what I am witnessing?

The Witness can organize evidence, calculate, compare, and test. But the Witness can also introduce assumptions, overlook dependencies, misread a source, or write defective software.

The clock must make those limitations visible. It should support correction rather than conceal the investigator's influence.

A reproducible instrument does not make its inputs true. It makes its operations inspectable.

---

## 12. The seven established GUA-W descriptors

| Descriptor | Application to the Biblical Time Clock |
|---|---|
| **Structure** | Source, transcription, identification, calendar, regnal rule, operation, result, uncertainty, and validation are separate linked records. |
| **Framework** | The clock operates within the established GUA-W foundation and the historical setting of each source. |
| **Pattern** | Repeated dates, sequences, month lengths, regnal relations, and recurring conversion rules can be compared. |
| **Constraint** | Missing inputs, source ambiguity, uncertain calendars, incompatible rules, and software limits restrict valid outputs. |
| **Purpose** | Preserve and test chronological testimony through reproducible operations. |
| **Manifestation** | The clock displays source dates, transformations, candidate dates, uncertainty, conflicts, and validation results. |
| **Witness** | The investigator can inspect, reproduce, challenge, and revise the conversion without altering the original testimony. |

These descriptors remain established investigative lenses. They are not database layers or new GUA-W architecture.

---

## 13. Comparison audit

### Comparison question 1 — Same mechanism, comparable relationship, or surface resemblance?

| Comparison | Classification | Reason |
|---|---|---|
| Source witness and database record | Comparable relationship | Both preserve a statement, but the database representation is not the original source. |
| Historical date conversion and unit conversion | Comparable relationship | Both apply explicit rules to transform representations; their domain assumptions differ. |
| Calendar model and conversion engine | Distinct functions | The model defines rules; the engine executes operations using them. |
| Evidence graph and historical causation | Not identical | A graph of evidence dependencies does not prove causal relationships among historical events. |
| Reproducible calculation and true historical conclusion | Not identical | Reproducibility confirms repeatable operations, not the truth of every input or assumption. |
| Multiple candidate dates and statistical uncertainty | Different representations | Discrete historical hypotheses should not be averaged into a statistical interval without a justified model. |
| Software validation and historical corroboration | Complementary, not identical | Software tests implementation; historical evidence tests the reconstruction. |

### Comparison question 2 — What boundary controls the relationship?

- **Source boundary:** separates what the record states from what an investigator infers.
- **Transcription boundary:** separates the source artifact from its entered representation.
- **Model boundary:** separates the calendar rules from the evidence supporting those rules.
- **Operation boundary:** separates inputs from transformations.
- **Uncertainty boundary:** separates what is known from what is bounded, estimated, or unknown.
- **Validation boundary:** separates records used to construct a model from records reserved to test it.
- **Display boundary:** separates the source date from the modern date shown to a user.
- **Version boundary:** separates one reviewed method or result from a later revision.

These boundaries are not decorative. They prevent one type of claim from being mistaken for another.

---

## 14. Triple Constraint Law

### Constraint 1 — Biblical compliance

The clock preserves the KJV source wording and reference. It does not replace a Scriptural date with a modern date. It distinguishes what the passage states from historical identification, calendar reconstruction, and modern conversion.

**Status:** A source witness remains immutable; derived dates are separate records.

### Constraint 2 — Scientific coherence

The data model distinguishes evidence, assumptions, operations, and outputs. The engine records its algorithms and parameters. Uncertainty is propagated or preserved as alternatives. Independent validation is separated from model construction. Software tests are distinguished from historical corroboration.

**Status:** The clock is designed to be reproducible, testable, and falsifiable.

### Constraint 3 — GUA-W consistency

The governing order remains **Author → Word → Creation → Witness**. The Four-Question Study Method, seven descriptors, two comparison questions, and Triple Constraint Law remain intact. The clock is a derivative instrument of the Witness, not an additional GUA-W layer.

**Status:** No new GUA-W layer is introduced.

---

## 15. Findings: established, design requirements, and unresolved

### Established by the preceding investigations

1. The Scriptural Date Register preserves source date expressions before modern conversion.
2. Parallel dates and synchronisms must be tested in context.
3. Historical anchors do not automatically validate every edge connected to them.
4. Calendar month beginnings, day boundaries, year boundaries, and intercalation are distinct questions.
5. A modern date is a derived representation, not the original witness.
6. A conversion can become circular if the same record is used to construct and validate the model.

### Design requirements established here

1. Source witnesses and derived dates must be stored separately.
2. Historical identifications, calendar models, and regnal models must be versioned independently.
3. Every conversion operation must be logged with inputs, rules, parameters, and outputs.
4. Multiple candidate hypotheses must be preserved.
5. Uncertainty must be classified by source, identification, calendar, astronomy, and computation.
6. Conflicts must remain visible until explained.
7. Construction, calibration, and holdout records must be distinguished.
8. Software tests and historical validation must be separate.
9. Every displayed result must link back to its source and full evidence lineage.
10. A result must be reproducible from its recorded inputs and versioned rules.

### Unresolved

1. Which database and graph representation best serve the actual repository and future clock implementation?
2. Which source records should form the first reviewed test dataset?
3. Which calendar and regnal models are sufficiently documented to implement first?
4. What uncertainty representation best fits each category of historical ambiguity?
5. How should the clock display conflicting candidate chronologies without implying that all candidates are equally supported?
6. Which records can be reserved as genuine independent holdouts?
7. What level of source-image, manuscript, and edition metadata can be retained and legally redistributed?
8. What independent reviewers and reproducibility procedures should be used before a model is marked reviewed?

---

## 16. Acceptance tests: when is the clock ready to be trusted as an instrument?

The clock should not be declared complete because it displays dates. It should pass explicit acceptance tests.

| Test | Pass condition |
|---|---|
| Source preservation | Original wording and date components remain unchanged by conversion. |
| Provenance | Every result traces to source records, models, and operations. |
| Model separation | Calendar and regnal conventions can be changed independently. |
| Alternative hypotheses | Competing identifications or calendars produce separate candidate branches. |
| Intercalation | Documented, inferred, assumed, and unknown insertions are distinguished. |
| Uncertainty | Unknown inputs do not become false precision. |
| Conflict preservation | Contradictory claims remain visible and linked to their evidence. |
| Independent validation | Holdout records were not used to build or tune the model. |
| Software correctness | Unit, integration, regression, boundary, and reproducibility tests pass. |
| Human audit | A researcher can understand the conversion without reading the source code. |
| Version history | Every change to a model or result is traceable. |
| Reversal and traceability | Where mathematically possible, conversions can be checked in the reverse direction and compared with the original input. |

A failed test is information. It identifies a limitation that must be corrected or disclosed.

---

## 17. Source and standards register

These references guide the design of provenance, measurement uncertainty, and reproducible data systems. They do not determine the historical calendar rules; those must be supported by the primary and scholarly sources identified in Investigation 073 and the earlier chronology investigations.

1. W3C, [PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/). A standard model for representing entities, activities, agents, and provenance relationships.
2. Joint Committee for Guides in Metrology, [JCGM 100:2008 — Evaluation of Measurement Data: Guide to the Expression of Uncertainty in Measurement](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf). Guidance on measurement models and uncertainty evaluation; use only where a probabilistic/numerical model is justified, not to turn historical alternatives into artificial probabilities.
3. NIST, [Metrological Traceability](https://www.nist.gov/calibrations/traceability). Explains traceability through a documented chain; useful as a design analogy for transparent evidence lineage, not as proof that historical claims are metrological measurements.
4. W3C, [Data on the Web Best Practices](https://www.w3.org/TR/dwbp/). Guidance for data quality, provenance, versioning, and reuse.
5. Investigation 073, [Auditing the Calendar Conversion](073-AUDITING-THE-CALENDAR-CONVERSION-MONTH-NAMES-YEAR-BOUNDARIES-INTERCALATION-AND-ASTRONOMICAL-CHECKS.md). Supplies the calendar distinctions and historical source register required by this instrument.
6. [Four-Question Study Method](../FOUR-QUESTION-STUDY-METHOD.md). Supplies the established recursive questions and comparison safeguards.
7. [Foundational Research Method](../FOUNDATIONAL_RESEARCH_METHOD.md). Governs evidence discipline and repeatable investigation structure.

### Source-use caution

A data-provenance standard does not establish the truth of a historical date. A measurement-uncertainty guide does not justify assigning probabilities to undocumented calendar alternatives. A software test does not corroborate an ancient event. Each source is used only within its proper scope.

---

## 18. Central finding

**The Biblical Time Clock must be an auditable evidence instrument, not a date-producing authority.**

It must preserve the source, identify the assumptions, record every transformation, retain competing possibilities, carry uncertainty, expose contradictions, and test its results against independent evidence.

A precise output is not necessarily a true output. A reproducible calculation is not necessarily a correct historical reconstruction. A model that fits the dates used to build it has not yet passed an independent test.

The clock earns trust only by making its entire path inspectable.

**Preserve the witness. Separate the models. Show every operation. Carry the uncertainty. Keep the conflicts visible. Test independently.**

---

## 19. Next investigation

**Investigation 075 — Building the First Test Dataset: Selecting, Transcribing, and Validating Scriptural and Historical Date Witnesses**

Investigation 074 defines what the clock must preserve and how it must be tested. The next investigation should identify the first actual records with which to test the design.

It should ask:

- Which Scriptural date expressions provide clear internal sequences?
- Which parallel passages can be transcribed and compared without assuming they are identical?
- Which external tablets, inscriptions, and astronomical records have stable published identifiers?
- Which witnesses are independent, dependent, or of uncertain relationship?
- What source editions and images can be cited?
- Which records are suitable for construction, calibration, and holdout testing?
- Can a small initial dataset test the model without pretending to solve the entire chronology?
- Can every entry be independently reviewed against its source?

The first dataset should be deliberately small, transparent, and reproducible. It should test the architecture before the clock attempts a complete chronological reconstruction.

---

**The clock must show its work. The Witness must be able to audit the clock.**
