from uuid import UUID
from fastapi import HTTPException
from src.security.principal import Principal


def require_collection_access(
    principal: Principal, collection_id: UUID, *, write: bool = False
) -> None:
    if collection_id not in principal.collection_ids:
        raise HTTPException(status_code=403, detail="Collection access denied")
    if write and not (principal.has_role("collection_admin") or principal.has_role("tenant_admin")):
        raise HTTPException(status_code=403, detail="Write access denied")
