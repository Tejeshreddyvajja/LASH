from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.orders import Order
from app.models.users import User
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/payment", tags=["payment"])


@router.post("/mock-pay/{order_id}")
def mock_payment(
    order_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    order = db.query(Order).filter(Order.id == order_id, Order.user_id == user.id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    if order.payment_status != "pending":
        raise HTTPException(status_code=400, detail="Payment already processed")
    
    # Mock payment processing
    order.payment_status = "paid"
    order.order_status = "confirmed"  # Update to confirmed after payment
    
    db.commit()
    db.refresh(order)
    
    return {"message": "Payment successful",
             "order_id": order.id,
             "payment_status": order.payment_status,}