from uuid import UUID
from fastapi import APIRouter
from src.application.access_policy import require_scope
from src.application.rag_service import RagService
from src.domain.models import CollectionRead,DocumentCreate,QueryRequest,QueryResponse
from src.security.dependencies import PrincipalDependency
from src.security.policy import require_collection_access
router=APIRouter(); rag=RagService(); ENGINEERING=UUID('00000000-0000-0000-0000-000000000001')
@router.get('/collections',response_model=list[CollectionRead])
def collections(principal: PrincipalDependency):
    return [CollectionRead(id=ENGINEERING,name='Engineering',description='Platform knowledge',document_count=sum(d['collection_id']==ENGINEERING for d in rag.documents.values()))] if ENGINEERING in principal.collection_ids else []
@router.post('/documents',status_code=202)
def create_document(payload:DocumentCreate,principal: PrincipalDependency):
    require_collection_access(principal,payload.collection_id,write=True);return {'document_id':rag.accept(payload.collection_id,payload.filename,payload.content),'status':'accepted'}
@router.post('/search',response_model=QueryResponse)
def search(payload:QueryRequest,principal: PrincipalDependency):
    require_scope(payload.collection_ids,set(principal.collection_ids));return rag.answer(payload,set(principal.collection_ids))
