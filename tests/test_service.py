"""ResumeExtractionService with a FAKE LLM client: Gemini is never called."""

from unittest.mock import Mock

import pytest

from src.llm_client.client import LLMClient
from src.llm_client.exception import EmptyInputError, LLMClientError, LLMTimeoutError
from src.schemas.resume_schema import ResumeSchema
from src.service.resume_extraction_service import ResumeExtractionService
from tests.mock_responses import (
    INVALID_ENUM_JSON, NOT_A_RESUME_JSON, NOT_JSON, VALID_JSON, VALIDATION_ERROR,
)

RESUME_TEXT = "Priya Sharma\npriya@example.com\nSkills: Python"


@pytest.fixture
def client():
    return Mock(spec=LLMClient)

#this functions check that client get valid json
#get the resume test and assert check resumeschema
def test_success(client):
    client.generate.return_value = VALID_JSON
    result = ResumeExtractionService(client).extract(RESUME_TEXT)
    assert isinstance(result, ResumeSchema)
    assert result.name == "Priya Sharma"
    client.generate.assert_called_once()


def test_resume_text_is_sent_to_the_model(client):
    client.generate.return_value = VALID_JSON
    ResumeExtractionService(client).extract(RESUME_TEXT)
    prompt = client.generate.call_args.args[0]
    assert "priya@example.com" in prompt


def test_not_a_resume_is_returned_as_flag(client):
    client.generate.return_value = NOT_A_RESUME_JSON
    result = ResumeExtractionService(client).extract("Preheat oven to 180C")
    assert result.is_resume is False


@pytest.mark.parametrize("text", ["", "   ", "\n\t "], ids=["empty", "spaces", "whitespace"])
def test_empty_input_never_reaches_the_model(client, text):
    with pytest.raises(EmptyInputError):
        ResumeExtractionService(client).extract(text)
    client.generate.assert_not_called()


@pytest.mark.parametrize("bad_output", [NOT_JSON, INVALID_ENUM_JSON],
                         ids=["not_json", "invalid_enum"])
def test_invalid_model_output_is_rejected(client, bad_output):
    client.generate.return_value = bad_output
    with pytest.raises(VALIDATION_ERROR):
        ResumeExtractionService(client).extract(RESUME_TEXT)


def test_provider_failure_is_passed_up(client):
    client.generate.side_effect = LLMClientError("Gemini API request failed")
    with pytest.raises(LLMClientError):
        ResumeExtractionService(client).extract(RESUME_TEXT)


def test_timeout_is_passed_up(client):
    client.generate.side_effect = LLMTimeoutError("Gemini request timed out")
    with pytest.raises(LLMTimeoutError):
        ResumeExtractionService(client).extract(RESUME_TEXT)
