from pydantic import BaseModel

class AddWishlist(BaseModel):
    customer_id: int
    product_id: int