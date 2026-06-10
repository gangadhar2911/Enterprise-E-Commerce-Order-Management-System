from pydantic import BaseModel


class RefundCreate(BaseModel):
    payment_id: int
    refund_amount: float


class RefundUpdate(BaseModel):
    refund_status: str