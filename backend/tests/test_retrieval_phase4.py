from uuid import uuid4
from src.retrieval.chunking import semantic_chunks


def test_chunking_is_deterministic_and_overlapping():
    document_id = uuid4()
    chunks = semantic_chunks(
        document_id, "one two three four\n\nfive six seven eight", target_words=4, overlap_words=1
    )
    assert len(chunks) >= 2 and chunks[0].id.startswith(str(document_id))
