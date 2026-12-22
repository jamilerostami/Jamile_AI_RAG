from src.validator import (
    normalize_text,
    extract_claims,
    validate_answer
)


def test_normalize_text():
    assert normalize_text("مي‌رود") == "می رود"


def test_extract_claims():
    assert extract_claims("۳ روز کاری") == {("3", "روز کاری")}


def test_empty_answer():
    result = validate_answer("", "اطلاعات موجود")
    assert result["is_valid"] is False


def test_empty_context():
    result = validate_answer("یک پاسخ", "")
    assert result["is_valid"] is False
