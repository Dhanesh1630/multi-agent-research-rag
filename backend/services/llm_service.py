
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

env_path = Path(__file__).resolve().parent.parent / ".env"

load_dotenv(dotenv_path=env_path)

class LLMService:

    def __init__(self):

        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model_name = os.getenv("GEMINI_MODEL")

        if not self.api_key:
            raise ValueError("Gemini API key is missing")

        if not self.model_name:
            raise ValueError("Gemini model name is missing")

        self.client = genai.Client(
            api_key=self.api_key
        )

    def generate_response(self, prompt: str) -> str:

        if not prompt.strip():
            raise ValueError("Prompt cannot be empty")

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )

            if not response.text:
                raise RuntimeError("Model returned an empty response")

            return response.text

        except Exception as e:
            raise RuntimeError(
                f"LLM generation failed: {e}"
            ) from e
