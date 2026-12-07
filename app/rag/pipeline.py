"""RAG: embed -> vector search -> rerank. Uses an in-memory store for the demo; swap for pgvector."""
KB = [
    "Refunds are processed within 5-7 business days to the original payment method.",
    "Standard shipping takes 3-5 business days; express takes 1-2.",
    "You can reset your password from Settings > Security.",
    "Appointments can be rescheduled up to 24 hours in advance.",
]


def embed(text: str) -> set[str]:
    return set(text.lower().split())


def vector_search(query: str, k: int = 3) -> list[str]:
    q = embed(query)
    return sorted(KB, key=lambda d: -len(q & embed(d)))[:k]


def rerank(query: str, docs: list[str]) -> list[str]:
    q = embed(query)
    return [d for d in docs if q & embed(d)]


def retrieve(query: str) -> list[str]:
    return rerank(query, vector_search(query))
