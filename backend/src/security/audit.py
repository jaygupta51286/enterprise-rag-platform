import json
from uuid import UUID, uuid4
from sqlalchemy.orm import Session
from src.persistence.models import AuditEvent


class AuditService:
    def record(
        self,
        session: Session,
        tenant_id: UUID,
        actor_id: str,
        action: str,
        resource_type: str,
        resource_id: str,
        request_id: str | None = None,
        metadata: dict | None = None,
    ) -> AuditEvent:
        event = AuditEvent(
            tenant_id=str(tenant_id),
            actor_id=actor_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            request_id=request_id or str(uuid4()),
            metadata_json=json.dumps(metadata or {}, separators=(",", ":")),
        )
        session.add(event)
        return event
