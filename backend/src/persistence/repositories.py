from sqlalchemy import select
from sqlalchemy.orm import Session
from src.persistence.models import Collection, Document


class DocumentRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, collection_id: str, filename: str, content: str) -> Document:
        document = Document(collection_id=collection_id, filename=filename, content=content)
        self.session.add(document)
        self.session.flush()
        return document

    def get_for_collection(self, document_id: str, collection_id: str) -> Document | None:
        return self.session.scalar(
            select(Document).where(
                Document.id == document_id, Document.collection_id == collection_id
            )
        )


class CollectionRepository:
    def __init__(self, session: Session):
        self.session = session

    def list_for_tenant(self, tenant_id: str) -> list[Collection]:
        return list(
            self.session.scalars(select(Collection).where(Collection.tenant_id == tenant_id))
        )
