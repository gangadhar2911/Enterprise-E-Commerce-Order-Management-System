from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.return_request import ReturnRequest

from app.schemas.return_request import (
    ReturnRequestCreate
)

router = APIRouter(
    prefix="/returns",
    tags=["Returns"]
)

@router.post("/create")
def create_return(
    data: ReturnRequestCreate,
    db: Session = Depends(get_db)
):
    obj = ReturnRequest(
        order_id=data.order_id,
        customer_id=data.customer_id,
        reason=data.reason
    )

    db.add(obj)
    db.commit()
    db.refresh(obj)

    return {
        "message": "Return Request Created",
        "id": obj.id
    }

@router.get("/")
def get_returns(
    db: Session = Depends(get_db)
):
    return db.query(ReturnRequest).all()