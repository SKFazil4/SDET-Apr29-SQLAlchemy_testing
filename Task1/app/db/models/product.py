from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.orm import relationship
from app.db.base import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    title = Column(String(255))
    price = Column(Float)
    thumbnail = Column(String(500))

    # relationship
    carts = relationship("CartProduct", back_populates="product")