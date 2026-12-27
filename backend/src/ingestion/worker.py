from uuid import UUID
from src.ingestion.models import IngestionJob, IngestionStatus
from src.ingestion.service import IngestionService


class IngestionWorker:
    def __init__(self, service: IngestionService):
        self.service = service

    def process(self, job_id: UUID) -> IngestionJob:
        job = self.service.get(job_id)
        if job.status not in {IngestionStatus.QUEUED, IngestionStatus.FAILED}:
            return job
        processing = job.model_copy(update={"status": IngestionStatus.PROCESSING, "error": None})
        self.service.jobs[job_id] = processing
        try:
            completed = processing.model_copy(update={"status": IngestionStatus.COMPLETED})
            self.service.jobs[job_id] = completed
            return completed
        except Exception as error:
            failed = processing.model_copy(
                update={"status": IngestionStatus.FAILED, "error": str(error)}
            )
            self.service.jobs[job_id] = failed
            return failed
