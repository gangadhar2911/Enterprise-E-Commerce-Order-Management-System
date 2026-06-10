from pydantic import BaseModel

class ProductCreate(BaseModel):
    category_id: int
    brand_id: int
    vendor_id: int
    name: str
    description: str
    price: float