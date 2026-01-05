from sqlalchemy import Column, Integer, String, Float
from .base import Base

class Products(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)

    image = Column(String(500), nullable=True)