from pydantic import BaseModel

class AddressCreate(BaseModel):
    user_id: int
    address_line: str
    city: str
    state: str
    pincode: str