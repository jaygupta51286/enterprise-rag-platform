from uuid import UUID
from src.retrieval.chunking import semantic_chunks, Chunk


class RetrievalService:
    def index(self, document_id: UUID, text: str) -> list[Chunk]:
        return semantic_chunks(document_id, text)

    def lexical_candidates(self, question: str, documents: dict, allowed: set[UUID]):
        terms = set(question.lower().split())
        results = []
        for doc in documents.values():
            if doc["collection_id"] not in allowed:
                continue
            for chunk in semantic_chunks(doc["id"], doc["content"]):
                overlap = len(terms & set(chunk.text.lower().split()))
                if overlap:
                    results.append((overlap / max(1, len(terms)), chunk, doc["filename"]))
        return sorted(results, key=lambda item: item[0], reverse=True)[:10]
