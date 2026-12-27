from typing import Annotated
from fastapi import Depends, Header, HTTPException
from src.core.config import settings
from src.security.oidc import principal_from_token
from src.security.principal import Principal


def current_principal(
    authorization: Annotated[str | None, Header()] = None,
    x_user_collections: Annotated[str | None, Header()] = None,
) -> Principal:
    if settings.auth_mode == "development":
        from uuid import UUID

        try:
            ids = frozenset(
                UUID(x.strip()) for x in (x_user_collections or "").split(",") if x.strip()
            )
        except ValueError as exc:
            raise HTTPException(400, "Malformed collection scope") from exc
        return Principal(
            subject="local-development",
            tenant_id=UUID("00000000-0000-0000-0000-000000000001"),
            roles=frozenset({"tenant_admin"}),
            collection_ids=ids,
        )
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Bearer token required")
    return principal_from_token(authorization.removeprefix("Bearer ").strip())


PrincipalDependency = Annotated[Principal, Depends(current_principal)]
