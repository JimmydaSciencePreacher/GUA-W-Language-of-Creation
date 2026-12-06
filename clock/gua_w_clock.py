from __future__ import annotations

from dataclasses import dataclass
from typing import Any

SCHEMA_VERSION = "0.1.0"


@dataclass(frozen=True)
class ValidationIssue:
    code: str
    field: str
    message: str


@dataclass(frozen=True)
class ClockAssessment:
    witness_id: str
    precision: str
    source_components: dict[str, Any]
    normalized_components: dict[str, Any]
    issues: tuple[ValidationIssue, ...]

    @property
    def valid(self) -> bool:
        return not any(issue.code == "ERROR" for issue in self.issues)


def assess_witness(record: dict[str, Any]) -> ClockAssessment:
    """Validate and describe a source date without converting or completing it."""
    issues: list[ValidationIssue] = []
    witness_id = record.get("witness_id")
    if not isinstance(witness_id, str) or not witness_id.strip():
        issues.append(ValidationIssue("ERROR", "witness_id", "A non-empty witness_id is required."))
        witness_id = "UNIDENTIFIED"

    source = record.get("source_date", {})
    transcription = record.get("transcription", {})
    normalized = record.get("normalized_date", {})
    if not isinstance(source, dict):
        issues.append(ValidationIssue("ERROR", "source_date", "source_date must be an object."))
        source = {}
    if not isinstance(transcription, dict):
        issues.append(ValidationIssue("ERROR", "transcription", "transcription must be an object."))
        transcription = {}
    if not isinstance(normalized, dict):
        issues.append(ValidationIssue("ERROR", "normalized_date", "normalized_date must be an object."))
        normalized = {}

    for field in ("regnal_year", "month", "day"):
        value = source.get(field)
        if value is not None and (not isinstance(value, int) or isinstance(value, bool) or value < 1):
            issues.append(ValidationIssue("ERROR", f"source_date.{field}", "Date components must be positive integers or null."))

    if source.get("day") is None:
        issues.append(ValidationIssue("INFO", "source_date.day", "The source supplies no day; exact-day precision is unavailable."))
    if source.get("month") is None and source.get("month_text") is None:
        issues.append(ValidationIssue("WARNING", "source_date.month", "No source month component is recorded."))
    if transcription.get("exact_wording") is None:
        issues.append(ValidationIssue("WARNING", "transcription.exact_wording", "No exact source wording/transcription is recorded."))
    if normalized.get("month") is not None and source.get("month_text") is None:
        issues.append(ValidationIssue("WARNING", "normalized_date.month", "A normalized month exists without a source month expression."))

    if source.get("day") is not None:
        precision = "day"
    elif source.get("month") is not None or source.get("month_text") is not None:
        precision = "month"
    elif source.get("regnal_year") is not None:
        precision = "regnal-year"
    else:
        precision = "undetermined"

    return ClockAssessment(witness_id, precision, dict(source), dict(normalized), tuple(issues))


def assessment_to_dict(assessment: ClockAssessment) -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "witness_id": assessment.witness_id,
        "valid": assessment.valid,
        "supported_precision": assessment.precision,
        "source_components": assessment.source_components,
        "normalized_components": assessment.normalized_components,
        "issues": [{"severity": i.code, "field": i.field, "message": i.message} for i in assessment.issues],
        "conversion_performed": False,
    }
