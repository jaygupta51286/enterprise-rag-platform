from src.persistence.models import Collection, Document


def test_persistence_models_define_tenant_bound_document_schema():
    assert Collection.__tablename__ == "collections"
    assert Document.__table__.c.collection_id.foreign_keys
    assert Document.__table__.c.status.default.arg == "queued"
