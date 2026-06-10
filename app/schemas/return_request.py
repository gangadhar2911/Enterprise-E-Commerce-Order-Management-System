from pydantic import BaseModel

class ReturnRequestCreate(BaseModel):
    order_id: int
    customer_id: int
    reason: str