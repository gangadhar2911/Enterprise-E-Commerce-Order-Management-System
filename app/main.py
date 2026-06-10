from fastapi import FastAPI

from app.core.database import Base, engine

# ==========================
# MODELS
# ==========================

from app.models.user import User

from app.models.category import Category
from app.models.brand import Brand

from app.models.product import Product
from app.models.product_image import ProductImage

from app.models.inventory import Inventory

from app.models.cart import Cart, CartItem

from app.models.wishlist import Wishlist, WishlistItem

from app.models.order import Order, OrderItem

from app.models.shipping import ShippingDetail

from app.models.payment import Payment
from app.models.refund import Refund

from app.models.review import Review

from app.models.address import Address

from app.models.coupon import Coupon
from app.models.coupon_usage import CouponUsage

from app.models.notification import Notification

from app.models.audit_log import AuditLog

from app.models.return_request import ReturnRequest

from app.models.invoice import Invoice

# ==========================
# ROUTERS
# ==========================

from app.routers.auth import router as auth_router

from app.routers.categories import router as category_router

from app.routers.brands import router as brand_router

from app.routers.products import router as product_router

from app.routers.inventory import router as inventory_router

from app.routers.cart import router as cart_router

from app.routers.wishlist import router as wishlist_router

from app.routers.orders import router as order_router

from app.routers.shipping import router as shipping_router

from app.routers.payment import router as payment_router

from app.routers.refund import router as refund_router

from app.routers.review import router as review_router

from app.routers.address import router as address_router

from app.routers.coupon import router as coupon_router

from app.routers.notification import router as notification_router

from app.routers.audit_log import router as audit_log_router

from app.routers.returns import router as return_router

from app.routers.invoices import router as invoice_router

from app.routers.reports import router as report_router

# ==========================
# CREATE TABLES
# ==========================

Base.metadata.create_all(bind=engine)

# ==========================
# APP
# ==========================

app = FastAPI(
    title="ECOMPRO API",
    version="1.0.0",
    description="Enterprise E-Commerce Order Management System"
)

# ==========================
# REGISTER ROUTERS
# ==========================

app.include_router(auth_router)

app.include_router(category_router)

app.include_router(brand_router)

app.include_router(product_router)

app.include_router(inventory_router)

app.include_router(cart_router)

app.include_router(wishlist_router)

app.include_router(order_router)

app.include_router(shipping_router)

app.include_router(payment_router)

app.include_router(refund_router)

app.include_router(review_router)

app.include_router(address_router)

app.include_router(coupon_router)

app.include_router(notification_router)

app.include_router(audit_log_router)

app.include_router(return_router)

app.include_router(invoice_router)

app.include_router(report_router)

# ==========================
# HOME
# ==========================

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "ECOMPRO Backend Running Successfully"
    }

# ==========================
# HEALTH
# ==========================

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "database": "connected"
    }

# ==========================
# API INFO
# ==========================

@app.get("/api-info")
def api_info():
    return {
        "project": "ECOMPRO",
        "version": "1.0.0",
        "modules": [
            "Authentication",
            "Categories",
            "Brands",
            "Products",
            "Inventory",
            "Cart",
            "Wishlist",
            "Orders",
            "Shipping",
            "Payments",
            "Refunds",
            "Reviews",
            "Addresses",
            "Coupons",
            "Notifications",
            "Audit Logs",
            "Returns",
            "Invoices",
            "Reports"
        ]
    }