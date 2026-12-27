from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)
collection = "00000000-0000-0000-0000-000000000001"
headers = {"x-user-collections": collection}


def test_upload_creates_tracked_ingestion_job():
    response = client.post(
        "/api/v1/documents",
        json={
            "collection_id": collection,
            "filename": "handbook.md",
            "content": "secure ingestion",
        },
        headers=headers,
    )
    assert response.status_code == 202 and response.json()["status"] == "queued"
    status = client.get("/api/v1/ingestion/" + response.json()["job_id"], headers=headers)
    assert status.status_code == 200 and status.json()["filename"] == "handbook.md"


def test_upload_rejects_path_traversal_and_unknown_types():
    bad = {"collection_id": collection, "filename": "../secret.exe", "content": "x"}
    assert client.post("/api/v1/documents", json=bad, headers=headers).status_code == 400
