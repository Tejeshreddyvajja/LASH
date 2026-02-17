from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import require_role
from app.db.deps import get_db
from app.models.product import Product
from app.models.users import User
from app.schemas.product import ProductCreate

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/")
def create_product(
    data: ProductCreate,
    db: Session = Depends(get_db),
    vendor: User = Depends(require_role("vendor")),
):
    product = Product(
        title=data.title,
        description=data.description,
        price=data.price,
        stock=data.stock,
        vendor_id=vendor.id,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


@router.get("/")
def list_products(db: Session = Depends(get_db)):
    return db.query(Product).all()
