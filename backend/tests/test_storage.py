from uuid import uuid4
from src.storage.s3 import ObjectStorage


def test_storage_keys_are_tenant_and_document_scoped():
    storage = ObjectStorage.__new__(ObjectStorage)
    key = storage.key_for(uuid4(), uuid4(), "../handbook.md")
    assert key.endswith("/handbook.md") and ".." not in key
