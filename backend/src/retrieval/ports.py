from typing import Protocol
from uuid import UUID
from src.retrieval.chunking import Chunk


class Embedder(Protocol):
    def embed(self, texts: list[str]) -> list[list[float]]: ...


class VectorIndex(Protocol):
    def upsert(
        self, collection_id: UUID, chunks: list[Chunk], vectors: list[list[float]]
    ) -> None: ...
    def search(
        self, collection_ids: set[UUID], vector: list[float], limit: int = 10
    ) -> list[dict]: ...
