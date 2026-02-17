from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.orders import Order
from app.models.product import Product
from app.models.users import User
from app.core.dependencies import get_current_user
from app.schemas.orders import CreateOrder
router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/")
def create_order(
    data: CreateOrder,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    product = db.query(Product).filter(Product.id == data.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product.stock < data.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    
    # Create order
    order = Order(
        user_id=user.id,
        product_id=product.id,
        quantity=data.quantity,
        total_amount=product.price * data.quantity,
    )
    db.add(order)
    
    # Update product stock
    product.stock -= data.quantity

    db.add(order)
    db.commit()
    db.refresh(order)
    
    return order
@router.get("/my")
def my_orders(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return db.query(Order).filter(Order.user_id == user.id).all()