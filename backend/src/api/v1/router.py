from uuid import UUID
from fastapi import APIRouter,Header
from src.application.access_policy import permitted_collection_ids,require_scope
from src.application.rag_service import RagService
from src.domain.models import CollectionRead,DocumentCreate,QueryRequest,QueryResponse
router=APIRouter(); rag=RagService(); ENGINEERING=UUID('00000000-0000-0000-0000-000000000001')
@router.get('/collections',response_model=list[CollectionRead])
def collections(x_user_collections:str|None=Header(default=None)):
    allowed=permitted_collection_ids(x_user_collections)
    return [CollectionRead(id=ENGINEERING,name='Engineering',description='Platform knowledge',document_count=sum(d['collection_id']==ENGINEERING for d in rag.documents.values()))] if ENGINEERING in allowed else []
@router.post('/documents',status_code=202)
def create_document(payload:DocumentCreate,x_user_collections:str|None=Header(default=None)):
    require_scope([payload.collection_id],permitted_collection_ids(x_user_collections));return {'document_id':rag.accept(payload.collection_id,payload.filename,payload.content),'status':'accepted'}
@router.post('/search',response_model=QueryResponse)
def search(payload:QueryRequest,x_user_collections:str|None=Header(default=None)):
    allowed=permitted_collection_ids(x_user_collections);require_scope(payload.collection_ids,allowed);return rag.answer(payload,allowed)
