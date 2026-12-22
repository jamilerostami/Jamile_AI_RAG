
import os
import requests
from pathlib import Path
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("OPENROUTER_API_KEY")
EMBEDDING_MODEL = "openai/text-embedding-3-small"
API_URL = "https://openrouter.ai/api/v1/embeddings"


def get_embedding(text):

    if not API_KEY:
        raise ValueError("OPENROUTER_API_KEY is missing from .env")

    if not isinstance(text, str) or not text.strip():
        raise ValueError("Input text must be a non-empty string.")

    try:
        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": EMBEDDING_MODEL,
                "input": text.strip()
            },
            timeout=60
        )

        response.raise_for_status()

    except requests.exceptions.HTTPError as e:
        status_code = (
            e.response.status_code
            if e.response is not None
            else "Unknown"
        )
        raise RuntimeError(
            f"OpenRouter embedding HTTP error: {status_code}"
        ) from e

    except requests.exceptions.RequestException as e:
        raise RuntimeError(
            "Could not connect to OpenRouter embedding service."
        ) from e

    try:
        data = response.json()
    except ValueError as e:
        raise RuntimeError(
            "OpenRouter returned invalid embedding JSON."
        ) from e

    if not isinstance(data, dict):
        raise RuntimeError("Unexpected embedding response format.")

    items = data.get("data")

    if not isinstance(items, list) or not items:
        raise RuntimeError("No embedding was returned.")

    embedding = items[0].get("embedding") if isinstance(items[0], dict) else None

    if (
        not isinstance(embedding, list)
        or not embedding
        or not all(
            isinstance(value, (int, float)) and not isinstance(value, bool)
            for value in embedding
        )
    ):
        raise RuntimeError("Invalid embedding vector returned by API.")

    return embedding
