from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.refund import Refund

from app.schemas.refund import (
    RefundCreate,
    RefundUpdate
)

router = APIRouter(
    prefix="/refund",
    tags=["Refund"]
)


@router.post("/create")
def create_refund(
    refund: RefundCreate,
    db: Session = Depends(get_db)
):
    new_refund = Refund(
        payment_id=refund.payment_id,
        refund_amount=refund.refund_amount
    )

    db.add(new_refund)
    db.commit()
    db.refresh(new_refund)

    return {
        "message": "Refund Request Created",
        "refund_id": new_refund.id
    }


@router.put("/{refund_id}")
def approve_refund(
    refund_id: int,
    data: RefundUpdate,
    db: Session = Depends(get_db)
):
    refund = db.query(
        Refund
    ).filter(
        Refund.id == refund_id
    ).first()

    refund.refund_status = (
        data.refund_status
    )

    db.commit()

    return {
        "message": "Refund Updated"
    }


@router.get("/")
def get_refunds(
    db: Session = Depends(get_db)
):
    return db.query(
        Refund
    ).all()