from sqlalchemy import Column, Integer, String, Float,String, ForeignKey
from app.db.database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"))

    quantity = Column(Integer, nullable=False)
    total_amount = Column(Float, nullable=False)
    payment_status = Column(String, default="pending")  # pending, completed, failed
    order_status = Column(String, default="created")  # pending, shipped, delivered, cancelled