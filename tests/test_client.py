"""LLMClient with the Gemini SDK replaced by a fake: no network, no API key needed."""


#namespace help us to create a simple object with attributes 
#here it is used to simulate the response returned by sdk during testing
from types import SimpleNamespace
#magicbokk creates a fake object tp test the application
from unittest.mock import MagicMock

import httpx
import pytest
from google.genai import errors

from src.llm_client.client import LLMClient
from src.llm_client.exception import LLMClientError, LLMTimeoutError


# setting up the mock gemini client from client.py
@pytest.fixture
def setup(monkeypatch):
    """Return (LLMClient, fake_sdk). The real genai.Client is never created."""
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "test-model")
    #here it simulates the behaviour of real gemini sdk
    fake_sdk = MagicMock()
    #here it call to the mock gemini client instead of calling to the original client
    monkeypatch.setattr("src.llm_client.client.genai.Client", MagicMock(return_value=fake_sdk))
    return LLMClient(), fake_sdk

#takes 3 argument cls-> error class , code -> http status code , message-> error message
def api_error(cls, code, message):
    return cls(code, {"error": {"message": message, "status": "ERROR"}})



#this function check the missing api key and raise the  error if absent
#  configuration 
def test_missing_api_key_raises(monkeypatch):
    #del the env key from the envirenment 
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    #check the model if api key is missing
    monkeypatch.setenv("GEMINI_MODEL", "test-model")
    #raise the error is key not present
    with pytest.raises(LLMClientError, match="GEMINI_API_KEY"):
        LLMClient()

#this function checks that the gemini model is available to test or raise the error
def test_missing_model_raises(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.delenv("GEMINI_MODEL", raising=False)
    with pytest.raises(LLMClientError, match="GEMINI_MODEL"):
        LLMClient()


#  success 
def test_success_returns_text(setup):
    client, sdk = setup
    #creates an namespace object 
    sdk.models.generate_content.return_value = SimpleNamespace(text='{"name": "Priya"}')
    #calls the generate method in client.py 
    assert client.generate("prompt") == '{"name": "Priya"}'
    sdk.models.generate_content.assert_called_once()
    assert sdk.models.generate_content.call_args.kwargs["model"] == "test-model"


#  invalid / empty output
@pytest.mark.parametrize("text", ["", None], ids=["empty_string", "none"])
def test_empty_response_raises(setup, text):
    client, sdk = setup
    sdk.models.generate_content.return_value = SimpleNamespace(text=text)
    with pytest.raises(LLMClientError, match="empty"):
        client.generate("prompt")


# provider failure 
@pytest.mark.parametrize("exc", [
    api_error(errors.ServerError, 500, "internal error"),
    api_error(errors.ServerError, 503, "model overloaded"),
    api_error(errors.ClientError, 429, "quota exceeded"),
    api_error(errors.ClientError, 401, "bad api key"),
], ids=["500", "503", "429", "401"])


def test_provider_error_becomes_llm_client_error(setup, exc):
    client, sdk = setup
    sdk.models.generate_content.side_effect = exc
    with pytest.raises(LLMClientError) as info:
        client.generate("prompt")
    assert not isinstance(info.value, LLMTimeoutError)


def test_unexpected_error_becomes_llm_client_error(setup):
    client, sdk = setup
    sdk.models.generate_content.side_effect = RuntimeError("boom")
    with pytest.raises(LLMClientError):
        client.generate("prompt")


#  timeout
def test_builtin_timeout_becomes_llm_timeout_error(setup):
    client, sdk = setup
    sdk.models.generate_content.side_effect = TimeoutError()
    with pytest.raises(LLMTimeoutError):
        client.generate("prompt")


def test_httpx_timeout_becomes_llm_timeout_error(setup):
    """The Gemini SDK uses httpx, which raises its own timeout exceptions."""
    client, sdk = setup
    sdk.models.generate_content.side_effect = httpx.ReadTimeout("timed out")
    with pytest.raises(LLMTimeoutError):
        client.generate("prompt")


#  cleanup 
def test_close_closes_sdk_client(setup):
    client, sdk = setup
    client.close()
    sdk.close.assert_called_once()
