from sqlalchemy import Column, Integer, Float
from sqlalchemy.orm import relationship
from app.db.base import Base

class Cart(Base):
    __tablename__ = "carts"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    total = Column(Float)
    discounted_total = Column(Float)
    total_products = Column(Integer)
    total_quantity = Column(Integer)

    # relationship
    products = relationship("CartProduct", back_populates="cart")