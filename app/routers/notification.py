from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.notification import Notification
from app.schemas.notification import NotificationCreate

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)

@router.post("/create")
def create_notification(
    notification: NotificationCreate,
    db: Session = Depends(get_db)
):
    obj = Notification(**notification.dict())

    db.add(obj)
    db.commit()

    return {
        "message": "Notification Created"
    }

@router.get("/")
def get_notifications(
    db: Session = Depends(get_db)
):
    return db.query(Notification).all()