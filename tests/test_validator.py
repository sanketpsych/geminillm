"""ResponseValidator turns Gemini's raw text into a ResumeSchema (no mocks needed)."""

import pytest

from src.schemas.resume_schema import ResumeSchema
from src.validators.response_validator import ResponseValidator
from tests.mock_responses import (
    BAD_EMAIL_JSON, BAD_PHONE_JSON, EXTRA_FIELD_JSON, INVALID_ENUM_JSON,
    MINIMAL_JSON, NOT_A_RESUME_JSON, NOT_JSON, TRUNCATED_JSON, VALID_JSON,
    VALIDATION_ERROR, YEAR_OUT_OF_RANGE_JSON,
)


def test_valid_json_returns_schema():
    result = ResponseValidator.validate(VALID_JSON)
    assert isinstance(result, ResumeSchema)
    assert result.name == "Priya Sharma"
    assert result.phone == ["+919820011111"]
    assert result.experience_level.value == "experienced"
    assert len(result.education) == 1


def test_missing_fields_use_defaults_not_made_up_values():
    result = ResponseValidator.validate(MINIMAL_JSON)
    assert result.name is None
    assert result.phone == []
    assert result.email  is None
    assert result.skills == []
    assert result.experience_level.value == "unknown"


def test_not_a_resume_flag_is_kept():
    result = ResponseValidator.validate(NOT_A_RESUME_JSON)
    assert result.is_resume is False


@pytest.mark.parametrize("bad_output", [
    NOT_JSON,
    TRUNCATED_JSON,
    "",
], ids=["plain_text", "truncated_json", "empty_string"])
def test_non_json_output_is_rejected(bad_output):
    with pytest.raises(VALIDATION_ERROR):
        ResponseValidator.validate(bad_output)


@pytest.mark.parametrize("bad_output", [
    INVALID_ENUM_JSON,
    EXTRA_FIELD_JSON,
    BAD_PHONE_JSON,
    BAD_EMAIL_JSON,
    YEAR_OUT_OF_RANGE_JSON,
], ids=["bad_enum", "extra_field", "bad_phone", "bad_email", "year_out_of_range"])
def test_schema_violations_are_rejected(bad_output):
    with pytest.raises(VALIDATION_ERROR):
        ResponseValidator.validate(bad_output)
