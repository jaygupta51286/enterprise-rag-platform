from uuid import UUID
from fastapi import HTTPException


def permitted_collection_ids(header: str | None) -> set[UUID]:
    if not header:
        return set()
    try:
        return {UUID(x.strip()) for x in header.split(",") if x.strip()}
    except ValueError as exc:
        raise HTTPException(400, "Malformed collection scope") from exc


def require_scope(requested: list[UUID], permitted: set[UUID]) -> None:
    if not set(requested).issubset(permitted):
        raise HTTPException(403, "Collection access denied")
