from pydantic import BaseModel


class ShippingCreate(BaseModel):
    order_id: int
    address_id: int


class ShippingUpdate(BaseModel):
    delivery_status: str