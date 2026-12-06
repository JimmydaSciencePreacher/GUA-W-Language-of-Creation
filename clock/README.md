# GUA-W Biblical Time Clock — implementation core

**Implementation stage:** 0.1.0 — source-preserving evidence core  
**Status:** Initial implementation; no historical calendar conversion is implemented.

## Purpose

This package begins the clock as an auditable instrument. Its first responsibility is to preserve the source record and report what precision the source supports. It does not infer missing date components or calculate modern dates.

## Current files

- `gua_w_clock.py`: immutable assessment records, source-component validation, precision classification, and JSON-compatible output.
- `data/pap_berlin_13582.json`: source-preserving fixture for Elephantine dataset 100280.
- `../tests/test_clock_evidence.py`: initial unit tests.

## Run tests

From the repository root, with Python 3.10 or later:

```bash
python -m unittest discover -s tests -v
```

No third-party dependencies are required for this first core.

## First data rule

Keep these separate:
1. source date expression;
2. published transcription;
3. translation;
4. normalized date metadata;
5. modern conversion metadata.

A missing source day remains `null`. The assessment must not derive a day from a catalogue's modern date interval.

## Scope limits

This version:
- validates positive integer date components where supplied;
- retains source and normalized fields separately;
- reports supported precision as day, month, regnal-year, or undetermined;
- reports that no conversion was performed.

This version does **not**:
- identify historical rulers;
- choose or calculate an ancient calendar;
- resolve month beginnings or intercalation;
- calculate Julian or Gregorian dates;
- assign probabilities or confidence scores;
- claim independent validation of a chronological hypothesis.

Those operations require separately versioned models, evidence, and tests as specified in Investigation 074.

## Versioning rule

The schema version in code is not a claim that a full clock model is frozen. Any later conversion engine must record its own implementation version, calendar-model version, regnal-model version, configuration, and test results.
