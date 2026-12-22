def retrieve_documents(collection, query_embedding, n_results=3):
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        include=["documents", "metadatas", "distances"]
    )


def build_context(results):
    context_parts = []

    documents = (results.get("documents") or [[]])[0] or []
    metadatas = (results.get("metadatas") or [[]])[0] or []

    for i, document in enumerate(documents):
        if not document:
            continue

        metadata = metadatas[i] if i < len(metadatas) else {}
        service = (metadata or {}).get("service", "نامشخص")

        context_parts.append(
            f"[خدمت: {service}]\n{document}"
        )

    return "\n\n".join(context_parts)


def retrieval_confidence(results):
    distances = (results.get("distances") or [[]])[0] or []

    if not distances:
        return {
            "level": "UNKNOWN",
            "best_distance": None,
            "gap": None
        }

    best_distance = distances[0]

    if len(distances) < 2:
        return {
            "level": "UNKNOWN",
            "best_distance": best_distance,
            "gap": None
        }

    gap = distances[1] - best_distance

    if gap >= 0.08:
        level = "HIGH"
    elif gap >= 0.03:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "level": level,
        "best_distance": best_distance,
        "gap": gap
    }