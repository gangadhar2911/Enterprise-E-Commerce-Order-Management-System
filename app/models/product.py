from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import Float
from sqlalchemy import ForeignKey

from app.core.database import Base

class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True)

    category_id = Column(
        Integer,
        ForeignKey("categories.id")
    )

    brand_id = Column(
        Integer,
        ForeignKey("brands.id")
    )

    vendor_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    name = Column(String(255))

    description = Column(Text)

    price = Column(Float)