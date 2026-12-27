from enum import StrEnum
from uuid import UUID
from pydantic import BaseModel


class IngestionStatus(StrEnum):
    QUEUED = "queued"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class IngestionJob(BaseModel):
    id: UUID
    document_id: UUID
    filename: str
    status: IngestionStatus
    error: str | None = None
