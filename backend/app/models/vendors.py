from sqlalchemy import Column, ForeignKey, Integer, String
from app.db.database import Base


class Vendor(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    store_name = Column(String, nullable=False)

    approval_status = Column(String, default="pending")  # pending, approved, rejected