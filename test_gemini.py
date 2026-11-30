from src.llm_client.client import LLMClient

client = LLMClient()

try:
    response = client.generate(
        'Return this JSON: {"status": "success"}'
    )

    print("Gemini response:", response)

finally:
    client.close()