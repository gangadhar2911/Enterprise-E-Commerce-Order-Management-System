from sqlalchemy import Column, Integer, String, ForeignKey

from app.core.database import Base


class ShippingDetail(Base):
    __tablename__ = "shipping_details"

    id = Column(Integer, primary_key=True, index=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.id")
    )

    address_id = Column(Integer)

    delivery_status = Column(
        String(50),
        default="PENDING"
    )