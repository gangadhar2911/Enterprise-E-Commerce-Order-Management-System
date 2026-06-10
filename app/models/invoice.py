from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.core.database import Base

class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.id")
    )

    invoice_number = Column(
        String(100)
    )

    amount = Column(Float)

    tax = Column(Float)

    total = Column(Float)