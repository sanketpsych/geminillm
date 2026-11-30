import os

import httpx
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

from src.llm_client.exception import LLMClientError, LLMTimeoutError

# Load environment variables from the .env file
load_dotenv()

# Request timeout in milliseconds 
TIMEOUT_MS = 120_000  # 120 seconds


class LLMClient:

    def __init__(self):
        """
        Initialize the Gemini client and configure the model.
        """

        # Read the API key from environment variables
        self.api_key = os.getenv("GEMINI_API_KEY")

        # Read the Gemini model name from environment variables
        self.model = os.getenv("GEMINI_MODEL")

        # Check whether the API key is available
        if not self.api_key:
            raise LLMClientError("GEMINI_API_KEY is missing")

        # Check whether the model name is available
        if not self.model:
            raise LLMClientError("GEMINI_MODEL is missing")

        try:
            # Create the Gemini client using the API key
            # and configure the HTTP request timeout (120 seconds)
            self.client = genai.Client(
                api_key=self.api_key,
                http_options=types.HttpOptions(timeout=TIMEOUT_MS)
            )

        except Exception as exc:
            raise LLMClientError(
                "Failed to initialize Gemini client"
            ) from exc

    def generate(self, prompt: str) -> str:
        """Send a prompt to Gemini and return its response."""

        try:
            # Configure Gemini to return JSON output
            config = types.GenerateContentConfig(
                response_mime_type="application/json"
            )
            print("Prompt length:", len(prompt), "characters")

            # Send the prompt to Gemini
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=config
            )

            # Check whether Gemini returned any text
            if not response.text:
                raise LLMClientError("Gemini returned an empty response")

            # Return the generated response text
            return response.text

        except LLMClientError:
            raise

        except errors.APIError as exc:
            # Handle errors returned by the Gemini API
            print("gemini api status code", exc.code)
            print("gemini api error message", exc.message)
            raise LLMClientError(
                "Gemini API request failed"
            ) from exc

        # Timeouts must be handled BEFORE the generic "except Exception",
        # otherwise that block catches them first and this one never runs.
        # httpx raises its own timeout classes, so both types are listed.
        except (TimeoutError, httpx.TimeoutException) as exc:
            raise LLMTimeoutError(
                "Gemini request timed out"
            ) from exc

        except Exception as exc:
            # Handle unexpected errors
            raise LLMClientError(
                "Unexpected error while communicating with Gemini"
            ) from exc

    def close(self):
        """
        Close the Gemini client and release resources.
        """

        # Close the underlying client connection
        self.client.close()