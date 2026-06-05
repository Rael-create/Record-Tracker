
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base


Base = declarative_base()

class Product(Base):
    __tablename__ = "products"

    id: Column = Column(Integer, primary_key=True, index=True)
    name: Column = Column(String, index=True)
    description: Column = Column(String)
    price: Column = Column(Float, index=True)
    quantity: Column = Column(Integer)