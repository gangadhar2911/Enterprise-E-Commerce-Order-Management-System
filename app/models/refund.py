from sqlalchemy import Column, Integer, Float, String, ForeignKey

from app.core.database import Base


class Refund(Base):
    __tablename__ = "refunds"

    id = Column(Integer, primary_key=True, index=True)

    payment_id = Column(
        Integer,
        ForeignKey("payments.id")
    )

    refund_amount = Column(Float)

    refund_status = Column(
        String(50),
        default="PENDING"
    )