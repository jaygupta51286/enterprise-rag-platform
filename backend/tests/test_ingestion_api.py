from uuid import UUID
from src.api.v1.router import ingestion, rag, worker
from src.domain.models import DocumentCreate
from src.security.principal import Principal

COLLECTION = UUID("00000000-0000-0000-0000-000000000001")
ADMIN = Principal("local", COLLECTION, frozenset({"tenant_admin"}), frozenset({COLLECTION}))


def test_api_worker_processes_authorized_job():
    document = rag.accept(COLLECTION, "runbook.md", "safe worker processing")
    job = ingestion.enqueue(document, "runbook.md")
    assert worker.process(job.id).status == "completed"
