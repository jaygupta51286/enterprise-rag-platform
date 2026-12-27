# Local identity provider

Phase 2 uses Keycloak for open-source OIDC authentication. The API will validate JWTs against the realm's JWKS endpoint and map claims to a `Principal`.

Required claims:

- `sub`: stable user identifier
- `tenant_id`: tenant UUID
- `roles`: realm or client roles
- `collection_ids`: permitted collection UUIDs

Do not put secrets or exported realm data in source control. A development realm import will be added after the API JWT verifier is implemented.
