from pydantic import BaseModel

class InvoiceCreate(BaseModel):
    order_id: int
    amount: float