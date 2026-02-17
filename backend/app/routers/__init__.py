from .admin import router as admin_router
from .auth import router as auth_router
from .product import router as products_router
from .users import router as users_router
from .vendors import router as vendors_router
from .orders import router as orders_router
from .payment import router as payment_router

__all__ = [
	"admin_router",
	"auth_router",
	"products_router",
	"users_router",
	"vendors_router",
	"orders_router",
	"payment_router",
]
