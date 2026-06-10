from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.coupon import Coupon
from app.schemas.coupon import CouponCreate

router = APIRouter(
    prefix="/coupons",
    tags=["Coupons"]
)

@router.post("/create")
def create_coupon(
    coupon: CouponCreate,
    db: Session = Depends(get_db)
):
    new_coupon = Coupon(
        coupon_code=coupon.coupon_code,
        discount_percentage=coupon.discount_percentage
    )

    db.add(new_coupon)
    db.commit()
    db.refresh(new_coupon)

    return {
        "message": "Coupon Created"
    }

@router.get("/")
def get_coupons(
    db: Session = Depends(get_db)
):
    return db.query(Coupon).all()