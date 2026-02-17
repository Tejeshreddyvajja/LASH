from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func 

from app.core.dependencies import get_current_user
from app.db.deps import get_db
from app.models.vendors import Vendor
from app.models.users import User
from app.schemas.vendor import VendorApply

from app.models.orders import Order
from app.models.product import Product
from app.core.dependencies import require_role

router = APIRouter(prefix="/vendor", tags=["vendor"])


@router.post("/apply")
def apply_vendor(
    data: VendorApply,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    existing = db.query(Vendor).filter(Vendor.user_id == current_user.id).first()
    if existing:
        raise HTTPException(status_code=400, detail="You have already applied to be a vendor")

    vendor = Vendor(
        user_id=current_user.id,
        store_name=data.store_name,
    )
    db.add(vendor)
    db.commit()
    db.refresh(vendor)
    return {"message": "Vendor application submitted"}

@router.get("/orders")
def vendor_orders(
    db: Session = Depends(get_db),
    vendor: User = Depends(require_role("vendor")),
):
    vendor_products = db.query(Product).filter(Product.vendor_id == vendor.id).all()
    product_ids = [p.id for p in vendor_products]
    orders = db.query(Order).filter(Order.product_id.in_(product_ids)).all()
    return orders


@router.get("/stats")
def vendor_stats(
    db: Session = Depends(get_db),
    vendor: User = Depends(require_role("vendor")),
):
    vendor_products = db.query(Product).filter(Product.vendor_id == vendor.id).all()
    product_ids = [p.id for p in vendor_products]

    total_orders = db.query(func.count(Order.id)).filter(
        Order.product_id.in_(product_ids),
        Order.payment_status == "paid"
    ).scalar()

    total_revenue = db.query(func.sum(Order.total_amount)).filter(
        Order.product_id.in_(product_ids),
        Order.payment_status == "paid"
    ).scalar()
    
    return {
        "total_orders": total_orders,
        "total_revenue": total_revenue,
    }