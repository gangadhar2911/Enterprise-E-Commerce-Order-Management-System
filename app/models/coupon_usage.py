from sqlalchemy import Column, Integer, ForeignKey
from app.core.database import Base

class CouponUsage(Base):
    __tablename__ = "coupon_usage"

    id = Column(Integer, primary_key=True, index=True)

    coupon_id = Column(
        Integer,
        ForeignKey("coupons.id")
    )

    customer_id = Column(
        Integer,
        ForeignKey("users.id")
    )