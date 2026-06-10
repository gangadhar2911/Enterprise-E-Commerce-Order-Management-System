from sqlalchemy import Column, Integer, String
from app.core.database import Base

class Coupon(Base):
    __tablename__ = "coupons"

    id = Column(Integer, primary_key=True, index=True)
    coupon_code = Column(String(100), unique=True)
    discount_percentage = Column(Integer)