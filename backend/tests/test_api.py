from fastapi.testclient import TestClient
from src.main import app, COLLECTIONS

client = TestClient(app)
COLLECTION = str(next(iter(COLLECTIONS)))

def test_health():
    assert client.get('/health').json()['status'] == 'ok'

def test_ingest_requires_collection_permission():
    response = client.post('/api/v1/documents', json={'collection_id': COLLECTION, 'filename': 'a.md', 'content': 'secret'}, headers={'x-user-collections': ''})
    assert response.status_code == 403

def test_query_cannot_escape_collection_scope():
    response = client.post('/api/v1/query', json={'question': 'secret', 'collection_ids': [COLLECTION]}, headers={'x-user-collections': ''})
    assert response.status_code == 403

def test_query_returns_insufficient_evidence():
    response = client.post('/api/v1/query', json={'question': 'unknown question', 'collection_ids': [COLLECTION]}, headers={'x-user-collections': COLLECTION})
    assert response.status_code == 200
    assert response.json()['confidence'] == 'insufficient_evidence'
