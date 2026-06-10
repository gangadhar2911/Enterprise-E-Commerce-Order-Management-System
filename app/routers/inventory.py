from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.inventory import Inventory

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)

@router.put("/{product_id}")
def update_stock(
    product_id: int,
    quantity: int,
    db: Session = Depends(get_db)
):

    stock = db.query(Inventory).filter(
        Inventory.product_id == product_id
    ).first()

    if stock:
        stock.stock_quantity = quantity
    else:
        stock = Inventory(
            product_id=product_id,
            stock_quantity=quantity
        )
        db.add(stock)

    db.commit()

    return {
        "message":"Stock Updated"
    }