from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.order import Order, OrderItem
from app.models.cart import Cart, CartItem
from app.models.product import Product

from app.schemas.order import PlaceOrderSchema

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post("/place")
def place_order(
    order_data: PlaceOrderSchema,
    db: Session = Depends(get_db)
):
    cart = db.query(Cart).filter(
        Cart.customer_id == order_data.customer_id
    ).first()

    if not cart:
        raise HTTPException(
            status_code=404,
            detail="Cart Not Found"
        )

    cart_items = db.query(CartItem).filter(
        CartItem.cart_id == cart.id
    ).all()

    if not cart_items:
        raise HTTPException(
            status_code=400,
            detail="Cart Empty"
        )

    total = 0

    for item in cart_items:
        product = db.query(Product).filter(
            Product.id == item.product_id
        ).first()

        total += product.price * item.quantity

    order = Order(
        customer_id=order_data.customer_id,
        total_amount=total,
        status="PLACED"
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    for item in cart_items:
        product = db.query(Product).filter(
            Product.id == item.product_id
        ).first()

        order_item = OrderItem(
            order_id=order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            price=product.price
        )

        db.add(order_item)

    db.commit()

    return {
        "message": "Order Placed Successfully",
        "order_id": order.id,
        "total_amount": total
    }


@router.get("/{customer_id}")
def order_history(
    customer_id: int,
    db: Session = Depends(get_db)
):
    return db.query(Order).filter(
        Order.customer_id == customer_id
    ).all()