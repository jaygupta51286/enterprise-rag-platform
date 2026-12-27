from typing import Protocol


class EmbeddingProvider(Protocol):
    """Open-source model boundary; Ollama/BGE implementations can plug in here."""

    def embed_documents(self, texts: list[str]) -> list[list[float]]: ...
    def embed_query(self, text: str) -> list[float]: ...


class DeterministicEmbedding:
    """Small local test implementation; production uses an Ollama embedding model."""

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self.embed_query(text) for text in texts]

    def embed_query(self, text: str) -> list[float]:
        buckets = [0.0] * 32
        for token in text.lower().split():
            buckets[hash(token) % len(buckets)] += 1.0
        norm = max(sum(value * value for value in buckets) ** 0.5, 1.0)
        return [value / norm for value in buckets]
