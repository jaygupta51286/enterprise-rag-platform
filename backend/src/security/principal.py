from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class Principal:
    subject: str
    tenant_id: UUID
    roles: frozenset[str]
    collection_ids: frozenset[UUID]

    def has_role(self, role: str) -> bool:
        return role in self.roles
