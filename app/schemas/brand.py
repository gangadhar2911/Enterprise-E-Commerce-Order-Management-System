from pydantic import BaseModel

class BrandCreate(BaseModel):
    name: str