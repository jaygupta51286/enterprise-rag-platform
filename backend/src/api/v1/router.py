from uuid import UUID
from fastapi import APIRouter
from src.application.access_policy import require_scope
from src.application.rag_service import RagService
from src.domain.models import CollectionRead, DocumentCreate, QueryRequest, QueryResponse
from src.security.dependencies import PrincipalDependency
from src.security.policy import require_collection_access
from src.ingestion.service import IngestionService
from src.ingestion.worker import IngestionWorker
from src.ingestion.models import IngestionJob
from src.retrieval.service import RetrievalService

router = APIRouter()
rag = RagService()
ingestion = IngestionService()
worker = IngestionWorker(ingestion)
retrieval = RetrievalService()
ENGINEERING = UUID("00000000-0000-0000-0000-000000000001")


@router.get("/collections", response_model=list[CollectionRead])
def collections(principal: PrincipalDependency):
    return (
        [
            CollectionRead(
                id=ENGINEERING,
                name="Engineering",
                description="Platform knowledge",
                document_count=sum(
                    d["collection_id"] == ENGINEERING for d in rag.documents.values()
                ),
            )
        ]
        if ENGINEERING in principal.collection_ids
        else []
    )


@router.post("/documents", status_code=202)
def create_document(payload: DocumentCreate, principal: PrincipalDependency):
    require_collection_access(principal, payload.collection_id, write=True)
    document_id = rag.accept(payload.collection_id, payload.filename, payload.content)
    job = ingestion.enqueue(document_id, payload.filename)
    return {"document_id": document_id, "job_id": job.id, "status": job.status}


@router.get("/ingestion/{job_id}", response_model=IngestionJob)
def ingestion_status(job_id: UUID, principal: PrincipalDependency):
    job = ingestion.get(job_id)
    require_collection_access(principal, rag.documents[job.document_id]["collection_id"])
    return job


@router.post("/ingestion/{job_id}/process", response_model=IngestionJob)
def process_ingestion(job_id: UUID, principal: PrincipalDependency):
    job = ingestion.get(job_id)
    require_collection_access(
        principal, rag.documents[job.document_id]["collection_id"], write=True
    )
    return worker.process(job_id)


@router.post("/search", response_model=QueryResponse)
def search(payload: QueryRequest, principal: PrincipalDependency):
    require_scope(payload.collection_ids, set(principal.collection_ids))
    return rag.answer(payload, set(principal.collection_ids))


@router.post("/query", response_model=QueryResponse, include_in_schema=False)
def query_compat(payload: QueryRequest, principal: PrincipalDependency):
    return search(payload, principal)
