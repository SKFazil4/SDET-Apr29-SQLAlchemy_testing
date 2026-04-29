from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.base import Base

from app.db.models.cart import Cart
from app.db.models.product import Product
from app.db.models.cart_product import CartProduct


engine = create_engine("mssql+pyodbc://ATMECSINLT-1507\\SQLEXPRESS/TestDB?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes&TrustServerCertificate=yes")
Session = sessionmaker(bind=engine)
session = Session()

Base.metadata.create_all(engine)