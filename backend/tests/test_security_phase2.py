from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)
collection = "00000000-0000-0000-0000-000000000001"


def test_collection_list_uses_authenticated_scope():
    assert (
        len(client.get("/api/v1/collections", headers={"x-user-collections": collection}).json())
        == 1
    )
    assert client.get("/api/v1/collections", headers={"x-user-collections": ""}).json() == []


def test_development_principal_allows_local_admin_write():
    response = client.post(
        "/api/v1/documents",
        json={
            "collection_id": collection,
            "filename": "security.md",
            "content": "OIDC authorization",
        },
        headers={"x-user-collections": collection},
    )
    assert response.status_code == 202
