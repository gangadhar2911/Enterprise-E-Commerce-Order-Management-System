from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import ForeignKey

from app.core.database import Base

class Cart(Base):

    __tablename__ = "carts"

    id = Column(Integer, primary_key=True)

    customer_id = Column(
        Integer,
        ForeignKey("users.id")
    )


class CartItem(Base):

    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True)

    cart_id = Column(
        Integer,
        ForeignKey("carts.id")
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id")
    )

    quantity = Column(Integer)