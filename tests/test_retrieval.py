from src.retrieval import build_context, retrieval_confidence


def test_build_context():
    results = {
        "documents": [["طراحی لوگو"]],
        "metadatas": [[{"service": "طراحی لوگو"}]]
    }
    context = build_context(results)
    assert "طراحی لوگو" in context


def test_empty_retrieval_confidence():
    result = retrieval_confidence({"distances": [[]]})
    assert result["level"] == "UNKNOWN"


def test_single_result_confidence():
    result = retrieval_confidence({"distances": [[0.2]]})
    assert result["level"] == "UNKNOWN"
