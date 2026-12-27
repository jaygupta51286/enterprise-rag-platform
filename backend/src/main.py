from fastapi import FastAPI
from src.api.v1.router import router
from pydantic import BaseModel, Field
from typing import Literal
from uuid import UUID, uuid4

app = FastAPI(title="Atlas Enterprise RAG", version="1.0.0", docs_url="/api/docs", openapi_url="/api/openapi.json")
app.include_router(router, prefix="/api/v1")

class Collection(BaseModel):
    id: UUID
    name: str
    description: str = ""

class DocumentIn(BaseModel):
    collection_id: UUID
    filename: str = Field(min_length=1)
    content: str = Field(min_length=1)

class QueryIn(BaseModel):
    question: str = Field(min_length=3)
    collection_ids: list[UUID] = Field(min_length=1)

class Source(BaseModel):
    document_id: UUID
    chunk_id: str
    text: str
    score: float

class Answer(BaseModel):
    answer: str
    confidence: Literal["high", "medium", "low", "insufficient_evidence"]
    sources: list[Source]

COLLECTIONS = {UUID("00000000-0000-0000-0000-000000000001"): Collection(id=UUID("00000000-0000-0000-0000-000000000001"), name="Engineering", description="Platform documentation")}
DOCUMENTS: dict[UUID, dict] = {}

def permitted_collections(x_user_collections: str | None) -> set[UUID]:
    if not x_user_collections:
        return set()
    try:
        return {UUID(value.strip()) for value in x_user_collections.split(",") if value.strip()}
    except ValueError as exc:
        raise HTTPException(400, "Invalid collection permission header") from exc

@app.get("/health")
def health():
    return {"status": "ok", "service": "enterprise-rag-api"}

@app.get("/api/v1/collections", response_model=list[Collection])
def list_collections(x_user_collections: str | None = Header(default=None)):
    allowed = permitted_collections(x_user_collections)
    return [c for cid, c in COLLECTIONS.items() if cid in allowed]

@app.post("/api/v1/documents", status_code=202)
def ingest(document: DocumentIn, x_user_collections: str | None = Header(default=None)):
    allowed = permitted_collections(x_user_collections)
    if document.collection_id not in allowed:
        raise HTTPException(403, "User is not permitted to write to this collection")
    document_id = uuid4()
    DOCUMENTS[document_id] = {"id": document_id, **document.model_dump(), "status": "queued"}
    return {"document_id": document_id, "status": "queued"}

@app.post("/api/v1/query", response_model=Answer)
def query(request: QueryIn, x_user_collections: str | None = Header(default=None)):
    allowed = permitted_collections(x_user_collections)
    if not set(request.collection_ids).issubset(allowed):
        raise HTTPException(403, "Query includes a collection outside the user's permission scope")
    terms = set(request.question.lower().split())
    matches = []
    for doc in DOCUMENTS.values():
        if doc["collection_id"] not in allowed or doc["collection_id"] not in request.collection_ids:
            continue
        overlap = len(terms & set(doc["content"].lower().split()))
        if overlap:
            matches.append(Source(document_id=doc["id"], chunk_id=f"{doc['id']}:0", text=doc["content"][:1200], score=min(1.0, overlap / max(1, len(terms)))))
    matches.sort(key=lambda source: source.score, reverse=True)
    if not matches:
        return Answer(answer="I don't have enough evidence in the permitted collections to answer that.", confidence="insufficient_evidence", sources=[])
    return Answer(answer=f"Relevant evidence found in {len(matches)} permitted document(s). A configured LLM will synthesize the cited answer in the next workflow stage.", confidence="medium", sources=matches[:5])
