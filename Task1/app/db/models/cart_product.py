from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class CartProduct(Base):
    __tablename__ = "cart_products"

    id = Column(Integer, primary_key=True)

    cart_id = Column(Integer, ForeignKey("carts.id"))
    product_id = Column(Integer, ForeignKey("products.id"))

    quantity = Column(Integer)
    total = Column(Float)
    discount_percentage = Column(Float)
    discounted_total = Column(Float)

    # relationships
    cart = relationship("Cart", back_populates="products")
    product = relationship("Product", back_populates="carts")