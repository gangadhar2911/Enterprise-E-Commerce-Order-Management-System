from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import ForeignKey

from app.core.database import Base

class Wishlist(Base):

    __tablename__ = "wishlists"

    id = Column(Integer, primary_key=True)

    customer_id = Column(
        Integer,
        ForeignKey("users.id")
    )


class WishlistItem(Base):

    __tablename__ = "wishlist_items"

    id = Column(Integer, primary_key=True)

    wishlist_id = Column(
        Integer,
        ForeignKey("wishlists.id")
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id")
    )