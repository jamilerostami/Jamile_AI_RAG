import re


STOPWORDS = {
    "است", "هست", "را", "به", "از", "در", "با",
    "و", "یا", "این", "آن", "برای", "می", "شود",
    "شده", "دارد", "شامل", "انجام", "می‌شود"
}


def normalize_text(text):
    text = str(text)
    text = text.replace("ي", "ی").replace("ك", "ک")
    text = text.replace("\u200c", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def get_words(text):
    return {
        word
        for word in re.findall(r"[\w]+", text)
        if len(word) > 1 and word not in STOPWORDS
    }


def extract_claims(text):
    digit_map = str.maketrans(
        "۰۱۲۳۴۵۶۷۸۹",
        "0123456789"
    )

    text = text.translate(digit_map)

    pattern = (
        r'(\d+)\s*'
        r'(مرحله اصلاح|اتود|روز کاری|روز|بار|تومان)'
    )

    return set(re.findall(pattern, text))


def validate_answer(answer, context):

    answer = normalize_text(answer)
    context = normalize_text(context)

    if not answer:
        return {
            "is_valid": False,
            "unsupported_words": [],
            "unsupported_claims": [],
            "message": "پاسخ خالی است."
        }

    if not context:
        return {
            "is_valid": False,
            "unsupported_words": [],
            "unsupported_claims": [],
            "message": "اطلاعات زمینه‌ای برای اعتبارسنجی وجود ندارد."
        }

    answer_words = get_words(answer)
    context_words = get_words(context)

    unsupported_words = answer_words - context_words

    answer_claims = extract_claims(answer)
    context_claims = extract_claims(context)

    unsupported_claims = answer_claims - context_claims

    is_valid = (
        len(unsupported_words) == 0
        and len(unsupported_claims) == 0
    )

    return {
        "is_valid": is_valid,
        "unsupported_words": sorted(unsupported_words),
        "unsupported_claims": sorted(unsupported_claims),
        "message": (
            "پاسخ از نظر بررسی واژگانی قابل قبول است."
            if is_valid
            else "پاسخ نیازمند بازبینی است."
        )
    }