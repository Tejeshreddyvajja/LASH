from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.db.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    vendor_id = Column(Integer, ForeignKey("users.id"))
