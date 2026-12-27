"""Keycloak-compatible OIDC token validation. No token parsing without signature verification."""

from functools import lru_cache
from uuid import UUID
import jwt
from fastapi import HTTPException
from src.core.config import settings
from src.security.principal import Principal


@lru_cache(maxsize=1)
def jwks_client():
    return jwt.PyJWKClient(f"{settings.oidc_issuer_url}/protocol/openid-connect/certs")


def principal_from_token(token: str) -> Principal:
    try:
        signing_key = jwks_client().get_signing_key_from_jwt(token)
        claims = jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            audience=settings.oidc_audience,
            issuer=settings.oidc_issuer_url,
        )
        tenant_id = UUID(str(claims["tenant_id"]))
        collections = frozenset(UUID(str(value)) for value in claims.get("collection_ids", []))
        roles = frozenset(claims.get("realm_access", {}).get("roles", []))
        return Principal(
            subject=str(claims["sub"]), tenant_id=tenant_id, roles=roles, collection_ids=collections
        )
    except (KeyError, ValueError, jwt.PyJWTError) as exc:
        raise HTTPException(status_code=401, detail="Invalid OIDC access token") from exc
