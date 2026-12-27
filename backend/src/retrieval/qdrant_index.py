from uuid import UUID
from qdrant_client import QdrantClient, models
from src.retrieval.chunking import Chunk


class QdrantIndex:
    def __init__(self, url: str, collection_name: str = "atlas_chunks"):
        self.client = QdrantClient(url=url)
        self.collection_name = collection_name

    def ensure_collection(self, vector_size: int) -> None:
        if not self.client.collection_exists(self.collection_name):
            self.client.create_collection(
                self.collection_name,
                vectors_config=models.VectorParams(
                    size=vector_size, distance=models.Distance.COSINE
                ),
            )

    def upsert(self, collection_id: UUID, chunks: list[Chunk], vectors: list[list[float]]) -> None:
        points = [
            models.PointStruct(
                id=chunk.id,
                vector=vector,
                payload={
                    "tenant_collection_id": str(collection_id),
                    "document_id": str(chunk.document_id),
                    "chunk_id": chunk.id,
                    "text": chunk.text,
                },
            )
            for chunk, vector in zip(chunks, vectors, strict=True)
        ]
        self.client.upsert(self.collection_name, points)

    def search(self, collection_ids: set[UUID], vector: list[float], limit: int = 10) -> list[dict]:
        result = self.client.query_points(
            self.collection_name,
            query=vector,
            query_filter=models.Filter(
                must=[
                    models.FieldCondition(
                        key="tenant_collection_id",
                        match=models.MatchAny(any=[str(value) for value in collection_ids]),
                    )
                ]
            ),
            limit=limit,
        ).points
        return [
            {
                "chunk_id": point.payload["chunk_id"],
                "document_id": point.payload["document_id"],
                "text": point.payload["text"],
                "score": point.score,
            }
            for point in result
        ]
