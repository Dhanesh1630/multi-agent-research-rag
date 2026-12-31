
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing")

client = genai.Client(api_key=api_key)

for model in client.models.list():
    if "generateContent" in (model.supported_actions or []):
        print(model.name)
