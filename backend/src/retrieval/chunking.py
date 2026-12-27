from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class Chunk:
    id: str
    document_id: UUID
    ordinal: int
    text: str


def semantic_chunks(
    document_id: UUID, text: str, target_words: int = 220, overlap_words: int = 40
) -> list[Chunk]:
    """Deterministic paragraph-aware chunks; replace with embedding-aware splitting later."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks = []
    buffer = []
    count = 0
    ordinal = 0
    for paragraph in paragraphs or [text.strip()]:
        words = paragraph.split()
        if count and count + len(words) > target_words:
            chunk_text = " ".join(buffer)
            chunks.append(Chunk(f"{document_id}:{ordinal}", document_id, ordinal, chunk_text))
            ordinal += 1
            buffer = buffer[-overlap_words:]
            count = len(buffer)
        buffer.extend(words)
        count += len(words)
    if buffer:
        chunks.append(Chunk(f"{document_id}:{ordinal}", document_id, ordinal, " ".join(buffer)))
    return chunks
