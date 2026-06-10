from pydantic import BaseModel

class AddToCart(BaseModel):
    customer_id: int
    product_id: int
    quantity: int