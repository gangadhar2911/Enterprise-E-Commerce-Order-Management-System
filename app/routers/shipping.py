from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.shipping import ShippingDetail

from app.schemas.shipping import (
    ShippingCreate,
    ShippingUpdate
)

router = APIRouter(
    prefix="/shipping",
    tags=["Shipping"]
)


@router.post("/assign")
def assign_shipping(
    shipping: ShippingCreate,
    db: Session = Depends(get_db)
):
    data = ShippingDetail(
        order_id=shipping.order_id,
        address_id=shipping.address_id
    )

    db.add(data)
    db.commit()
    db.refresh(data)

    return {
        "message": "Shipping Assigned",
        "shipping_id": data.id
    }


@router.put("/{shipping_id}")
def update_shipping(
    shipping_id: int,
    update: ShippingUpdate,
    db: Session = Depends(get_db)
):
    shipping = db.query(
        ShippingDetail
    ).filter(
        ShippingDetail.id == shipping_id
    ).first()

    shipping.delivery_status = (
        update.delivery_status
    )

    db.commit()

    return {
        "message": "Status Updated"
    }


@router.get("/")
def all_shipping(
    db: Session = Depends(get_db)
):
    return db.query(
        ShippingDetail
    ).all()