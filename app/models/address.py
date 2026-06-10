from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base

class Address(Base):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    address_line = Column(String(500))

    city = Column(String(100))

    state = Column(String(100))

    pincode = Column(String(20))