from sqlalchemy.orm import Session
from app.models.inventory import Inventory

def reduce_stock(
    db: Session,
    product_id: int,
    quantity: int
):
    stock = db.query(
        Inventory
    ).filter(
        Inventory.product_id == product_id
    ).first()

    if not stock:
        return False

    if stock.stock_quantity < quantity:
        return False

    stock.stock_quantity -= quantity

    db.commit()

    return True