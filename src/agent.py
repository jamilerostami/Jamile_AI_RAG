from .embeddings import get_embedding
from .retrieval import (
    retrieve_documents,
    build_context,
    retrieval_confidence
)
from .answer_generator import generate_rag_answer
from .validator import validate_answer


def run_agent(query, collection, n_results=3):

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query must be a non-empty string.")

    query = query.strip()

    query_embedding = get_embedding(query)

    results = retrieve_documents(
        collection,
        query_embedding,
        n_results=n_results
    )

    context = build_context(results)
    confidence = retrieval_confidence(results)

    # Stop if no relevant context is retrieved
    if not context.strip():
        return {
            "query": query,
            "answer": "اطلاعات کافی برای پاسخ به این سؤال در پایگاه دانش موجود نیست.",
            "context": "",
            "confidence": confidence,
            "validation": {
                "is_valid": True,
                "unsupported_words": [],
                "unsupported_claims": [],
                "message": "پاسخ مبتنی بر نبود اطلاعات کافی است."
            },
            "needs_review": True
        }

    answer = generate_rag_answer(query, context)
    validation = validate_answer(answer, context)

    return {
        "query": query,
        "answer": answer,
        "context": context,
        "confidence": confidence,
        "validation": validation,
        "needs_review": (
            confidence["level"] in ("LOW", "UNKNOWN")
            or not validation["is_valid"]
        )
    }