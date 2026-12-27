from uuid import uuid4
from src.retrieval.chunking import semantic_chunks


def test_chunk_payload_has_collection_safe_metadata():
    document = uuid4()
    chunk = semantic_chunks(document, "private engineering policy")[0]
    payload = {
        "tenant_collection_id": str(uuid4()),
        "document_id": str(chunk.document_id),
        "chunk_id": chunk.id,
        "text": chunk.text,
    }
    assert payload["document_id"] == str(document) and payload["chunk_id"].startswith(str(document))
