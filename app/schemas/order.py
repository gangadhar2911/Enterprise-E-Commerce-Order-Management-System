from pydantic import BaseModel

class PlaceOrderSchema(BaseModel):
    customer_id: int