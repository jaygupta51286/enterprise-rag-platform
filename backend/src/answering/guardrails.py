from dataclasses import dataclass


@dataclass(frozen=True)
class Evidence:
    chunk_id: str
    text: str
    source_name: str


def build_context(evidence: list[Evidence]) -> str:
    return "\n\n".join(
        f"[SOURCE {item.chunk_id} | {item.source_name}]\n{item.text}" for item in evidence
    )


def validate_answer(answer: str, evidence: list[Evidence]) -> bool:
    if not evidence or not answer.strip():
        return False
    return any(
        f"[SOURCE {item.chunk_id}]" in answer or item.chunk_id in answer for item in evidence
    )
