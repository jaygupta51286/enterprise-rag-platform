from enum import StrEnum
from uuid import UUID
from pydantic import BaseModel, Field


class Confidence(StrEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INSUFFICIENT = "insufficient_evidence"


class CollectionRead(BaseModel):
    id: UUID
    name: str
    description: str = ""
    document_count: int = 0


class DocumentCreate(BaseModel):
    collection_id: UUID
    filename: str = Field(min_length=1, max_length=255)
    content: str = Field(min_length=1)


class QueryRequest(BaseModel):
    question: str = Field(min_length=3, max_length=4000)
    collection_ids: list[UUID] = Field(min_length=1, max_length=20)


class Citation(BaseModel):
    document_id: UUID
    chunk_id: str
    filename: str
    text: str
    score: float


class QueryResponse(BaseModel):
    request_id: UUID
    answer: str
    confidence: Confidence
    citations: list[Citation]
    retrieval_ms: int
