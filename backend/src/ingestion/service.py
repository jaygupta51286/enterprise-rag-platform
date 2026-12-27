from pathlib import PurePath
from uuid import UUID, uuid4
from fastapi import HTTPException
from src.ingestion.models import IngestionJob, IngestionStatus

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".md", ".markdown", ".html", ".txt", ".csv"}
MAX_DOCUMENT_BYTES = 25 * 1024 * 1024


class IngestionService:
    def __init__(self):
        self.jobs: dict[UUID, IngestionJob] = {}

    def validate_filename(self, filename: str) -> None:
        if (
            PurePath(filename).name != filename
            or PurePath(filename).suffix.lower() not in ALLOWED_EXTENSIONS
        ):
            raise HTTPException(400, "Unsupported document filename")

    def enqueue(self, document_id: UUID, filename: str) -> IngestionJob:
        self.validate_filename(filename)
        job = IngestionJob(
            id=uuid4(), document_id=document_id, filename=filename, status=IngestionStatus.QUEUED
        )
        self.jobs[job.id] = job
        return job

    def get(self, job_id: UUID) -> IngestionJob:
        job = self.jobs.get(job_id)
        if not job:
            raise HTTPException(404, "Ingestion job not found")
        return job
