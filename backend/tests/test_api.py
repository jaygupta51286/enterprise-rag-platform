import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from src.main import COLLECTIONS, app

COLLECTION = str(next(iter(COLLECTIONS)))


@pytest_asyncio.fixture
async def client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as value:
        yield value


@pytest.mark.asyncio
async def test_health(client):
    assert (await client.get("/health")).json()["status"] == "ok"


@pytest.mark.asyncio
async def test_ingest_requires_collection_permission(client):
    response = await client.post(
        "/api/v1/documents",
        json={"collection_id": COLLECTION, "filename": "a.md", "content": "secret"},
        headers={"x-user-collections": ""},
    )
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_query_cannot_escape_collection_scope(client):
    response = await client.post(
        "/api/v1/query",
        json={"question": "secret", "collection_ids": [COLLECTION]},
        headers={"x-user-collections": ""},
    )
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_query_returns_insufficient_evidence(client):
    response = await client.post(
        "/api/v1/query",
        json={"question": "unknown question", "collection_ids": [COLLECTION]},
        headers={"x-user-collections": COLLECTION},
    )
    assert response.status_code == 200
    assert response.json()["confidence"] == "insufficient_evidence"
