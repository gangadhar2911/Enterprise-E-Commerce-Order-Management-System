from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.cart import Cart
from app.models.cart import CartItem

from app.schemas.cart import AddToCart

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)

@router.post("/add")
def add_to_cart(
    item: AddToCart,
    db: Session = Depends(get_db)
):

    cart = db.query(Cart).filter(
        Cart.customer_id == item.customer_id
    ).first()

    if not cart:
        cart = Cart(
            customer_id=item.customer_id
        )

        db.add(cart)
        db.commit()
        db.refresh(cart)

    cart_item = CartItem(
        cart_id=cart.id,
        product_id=item.product_id,
        quantity=item.quantity
    )

    db.add(cart_item)
    db.commit()

    return {
        "message": "Added To Cart"
    }


@router.get("/{customer_id}")
def view_cart(
    customer_id: int,
    db: Session = Depends(get_db)
):

    cart = db.query(Cart).filter(
        Cart.customer_id == customer_id
    ).first()

    return cart