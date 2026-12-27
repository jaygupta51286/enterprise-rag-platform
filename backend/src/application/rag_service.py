from time import perf_counter
from uuid import UUID, uuid4
from src.domain.models import QueryRequest, QueryResponse, Citation, Confidence


class RagService:
    def __init__(self):
        self.documents = {}

    def accept(self, collection_id: UUID, filename: str, content: str) -> UUID:
        i = uuid4()
        self.documents[i] = {
            "id": i,
            "collection_id": collection_id,
            "filename": filename,
            "content": content,
        }
        return i

    def answer(self, request: QueryRequest, permitted: set[UUID]) -> QueryResponse:
        started = perf_counter()
        terms = set(request.question.lower().split())
        found = []
        for d in self.documents.values():
            if (
                d["collection_id"] not in permitted
                or d["collection_id"] not in request.collection_ids
            ):
                continue
            score = len(terms & set(d["content"].lower().split())) / max(1, len(terms))
            if score:
                found.append(
                    Citation(
                        document_id=d["id"],
                        chunk_id=f"{d['id']}:0",
                        filename=d["filename"],
                        text=d["content"][:1200],
                        score=round(score, 3),
                    )
                )
        found = sorted(found, key=lambda x: x.score, reverse=True)[:5]
        confidence = Confidence.INSUFFICIENT if not found else Confidence.MEDIUM
        answer = (
            "I couldn't find sufficient evidence in your permitted collections."
            if not found
            else f"I found {len(found)} relevant source(s)."
        )
        return QueryResponse(
            request_id=uuid4(),
            answer=answer,
            confidence=confidence,
            citations=found,
            retrieval_ms=round((perf_counter() - started) * 1000),
        )
