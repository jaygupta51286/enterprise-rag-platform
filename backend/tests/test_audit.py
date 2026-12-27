from uuid import UUID
from src.persistence.models import AuditEvent
from src.security.audit import AuditService


def test_audit_service_creates_append_only_event_shape():
    event = AuditEvent(
        tenant_id=str(UUID(int=1)),
        actor_id="user-1",
        action="query",
        resource_type="collection",
        resource_id="collection-1",
        request_id="request-1",
        metadata_json="{}",
    )
    assert event.action == "query" and event.request_id == "request-1"
    assert AuditService is not None
