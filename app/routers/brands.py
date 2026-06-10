from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.brand import Brand
from app.schemas.brand import BrandCreate

router = APIRouter(
    prefix="/brands",
    tags=["Brands"]
)

@router.post("/")
def create_brand(
    brand: BrandCreate,
    db: Session = Depends(get_db)
):
    new_brand = Brand(
        name=brand.name
    )

    db.add(new_brand)
    db.commit()

    return {"message":"Brand Added"}