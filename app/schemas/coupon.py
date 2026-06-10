from pydantic import BaseModel

class CouponCreate(BaseModel):
    coupon_code: str
    discount_percentage: int