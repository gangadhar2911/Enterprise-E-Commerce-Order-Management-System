from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.address import Address
from app.schemas.address import AddressCreate

router = APIRouter(
    prefix="/addresses",
    tags=["Addresses"]
)

@router.post("/add")
def add_address(address: AddressCreate, db: Session = Depends(get_db)):
    new_address = Address(
        user_id=address.user_id,
        address_line=address.address_line,
        city=address.city,
        state=address.state,
        pincode=address.pincode
    )

    db.add(new_address)
    db.commit()
    db.refresh(new_address)

    return {
        "message": "Address Added Successfully",
        "id": new_address.id
    }