from pydantic import BaseModel

class AuditLogCreate(BaseModel):
    user_id: int
    action: str
    entity: str