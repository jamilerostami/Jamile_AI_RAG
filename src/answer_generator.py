
import os
import requests
from pathlib import Path
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "upstage/solar-pro4"


def generate_rag_answer(query, context):

    if not API_KEY:
        raise ValueError("OPENROUTER_API_KEY is missing from .env")

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query must be a non-empty string.")

    if not isinstance(context, str) or not context.strip():
        raise ValueError("Context must be a non-empty string.")

    prompt = f"""
تو «مشاور هوشمند جمیله» هستی.

فقط و فقط به زبان فارسی پاسخ بده؛
به‌جز نام فایل‌ها و فرمت‌هایی مانند AI، SVG، PDF، PNG و JPG.

وظیفه تو پاسخ دادن به سؤال کاربر فقط بر اساس اطلاعات موجود در Context است.

قوانین بسیار مهم:

1. فقط از اطلاعات صریح و موجود در Context استفاده کن.
2. هیچ قیمت، زمان تحویل، ویژگی، خدمت یا ادعایی را که در Context وجود ندارد اضافه نکن.
3. اگر موضوعی در Context ذکر نشده است، از نبودن آن موضوع نتیجه‌گیری نکن.
   ذکر نشدن به معنی وجود نداشتن یا ارائه نشدن نیست.
4. فقط زمانی پاسخ منفی بده که Context صریحاً آن را تأیید کند.
5. اگر درباره بخشی از سؤال اطلاعات کافی وجود ندارد، بگو:
   «این اطلاعات در داده‌های فعلی من موجود نیست.»
6. اگر سؤال چند بخش دارد، هر بخش را جداگانه بررسی کن.
7. قیمت، ویژگی یا زمان تحویل جدیدی حدس نزن و اختراع نکن.
8. از دانش عمومی یا اطلاعات خارج از Context استفاده نکن.
9. اگر فقط یک خدمت مرتبط در Context وجود دارد، فقط درباره همان خدمت پاسخ بده.
10. پاسخ کوتاه، دقیق، طبیعی و حرفه‌ای باشد.
11. پاسخ را مستقیم به سؤال کاربر بده.

Context:
{context}

سؤال کاربر:
{query}

پاسخ فارسی:
"""

    try:
        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": MODEL,
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.2
            },
            timeout=60
        )

        response.raise_for_status()

    except requests.exceptions.HTTPError as e:
        status_code = e.response.status_code if e.response is not None else "Unknown"
        raise RuntimeError(
            f"OpenRouter returned HTTP error: {status_code}"
        ) from e

    except requests.exceptions.RequestException as e:
        raise RuntimeError(
            "Could not connect to OpenRouter."
        ) from e

    try:
        data = response.json()
    except ValueError as e:
        raise RuntimeError(
            "OpenRouter returned invalid JSON."
        ) from e

    if not isinstance(data, dict):
        raise RuntimeError("Unexpected API response format.")

    choices = data.get("choices")

    if not isinstance(choices, list) or not choices:
        raise RuntimeError("No answer was returned by OpenRouter.")

    message = choices[0].get("message") if isinstance(choices[0], dict) else None

    if not isinstance(message, dict):
        raise RuntimeError("Invalid message structure in API response.")

    answer = message.get("content")

    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError("The generated answer is empty or invalid.")

    return answer.strip()
