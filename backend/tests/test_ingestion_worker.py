from uuid import uuid4
from src.ingestion.service import IngestionService
from src.ingestion.worker import IngestionWorker


def test_worker_transitions_queued_job_to_completed():
    service = IngestionService()
    job = service.enqueue(uuid4(), "handbook.md")
    result = IngestionWorker(service).process(job.id)
    assert result.status == "completed"


def test_worker_is_idempotent_for_completed_job():
    service = IngestionService()
    job = service.enqueue(uuid4(), "handbook.md")
    worker = IngestionWorker(service)
    worker.process(job.id)
    assert worker.process(job.id).status == "completed"
