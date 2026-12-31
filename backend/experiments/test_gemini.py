import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

env_path = Path(__file__).resolve().parent.parent / ".env"

load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

if not model_name:
    raise ValueError("GEMINI_MODEL is missing")

client = genai.Client(api_key=api_key)

print("API key loaded successfully!")
print("Selected model:", model_name)

response = client.models.generate_content(
    model=model_name,
    contents="Explain Retrieval Augmented Generation in 3 sentences."
)

print("\nGenerated Response:")
print(response.text)