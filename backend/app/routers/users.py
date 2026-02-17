from fastapi import APIRouter, Depends

from app.core.dependencies import get_current_user, require_role
from app.models.users import User

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me")
def get_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "name": current_user.name,
    }


@router.get("/vendor-only")
def vendor_only(user: User = Depends(require_role("vendor"))):
    return {"message": f"Hello {user.name}, you have access to vendor-only endpoint!"}