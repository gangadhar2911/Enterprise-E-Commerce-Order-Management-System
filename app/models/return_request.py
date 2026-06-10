from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base

class ReturnRequest(Base):
    __tablename__ = "return_requests"

    id = Column(Integer, primary_key=True, index=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.id")
    )

    customer_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    reason = Column(String(500))

    status = Column(
        String(50),
        default="PENDING"
    )