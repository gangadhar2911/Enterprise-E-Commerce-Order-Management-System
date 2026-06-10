from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.product import Product
from app.schemas.product import ProductCreate

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.post("/")
def add_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    new_product = Product(
        category_id=product.category_id,
        brand_id=product.brand_id,
        vendor_id=product.vendor_id,
        name=product.name,
        description=product.description,
        price=product.price
    )

    db.add(new_product)
    db.commit()

    return {
        "message":"Product Added"
    }

@router.get("/")
def get_products(
    db: Session = Depends(get_db)
):
    return db.query(Product).all()