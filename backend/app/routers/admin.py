from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import require_role
from app.db.deps import get_db
from app.models.users import User
from app.models.vendors import Vendor
from sqlalchemy import func
from app.models.orders import Order

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/vendors")
def get_all_vendor_requests(
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_role("admin")),
):
    """Get all pending vendor applications"""
    vendors = db.query(Vendor).filter(
        Vendor.approval_status == "pending"
    ).all()
    return {
        "total": len(vendors),
        "vendors": [
            {
                "id": v.id,
                "user_id": v.user_id,
                "store_name": v.store_name,
                "approval_status": v.approval_status,
            }
            for v in vendors
        ],
    }


@router.patch("/vendor/{vendor_id}/approve")
def approve_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_role("admin")),
):
    """Approve a vendor and upgrade user role to vendor"""
    vendor = db.query(Vendor).filter(Vendor.id == vendor_id).first()
    
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor application not found")
    
    if vendor.approval_status != "pending":
        raise HTTPException(
            status_code=400,
            detail=f"Vendor already {vendor.approval_status}",
        )
    
    # Update vendor status
    vendor.approval_status = "approved"
    
    # Update user role to vendor
    user = db.query(User).filter(User.id == vendor.user_id).first()
    if user:
        user.role = "vendor"
    
    db.commit()
    
    return {"message": f"Vendor '{vendor.store_name}' approved successfully"}


@router.get("/stats")
def admin_stats(
    db: Session = Depends(get_db),
    admin: User = Depends(require_role("admin")),
):
    total_vendors = db.query(func.count(Vendor.id)).scalar()
    total_users = db.query(func.count(User.id)).scalar()
    total_orders = db.query(func.count(Order.id)).filter(Order.payment_status == "paid").scalar()
    total_revenue = db.query(func.sum(Order.total_amount)).filter(Order.payment_status == "paid").scalar()

    return {
        "total_vendors": total_vendors,
        "total_users": total_users,
        "total_orders": total_orders,
        "total_revenue": total_revenue,
    }