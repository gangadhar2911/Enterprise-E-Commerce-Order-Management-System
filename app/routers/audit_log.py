from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.audit_log import AuditLog

from app.schemas.audit_log import AuditLogCreate

router = APIRouter(
    prefix="/audit",
    tags=["Audit Logs"]
)

@router.post("/create")
def create_log(
    log: AuditLogCreate,
    db: Session = Depends(get_db)
):
    obj = AuditLog(**log.dict())

    db.add(obj)
    db.commit()

    return {
        "message": "Log Created"
    }

@router.get("/")
def get_logs(
    db: Session = Depends(get_db)
):
    return db.query(AuditLog).all()