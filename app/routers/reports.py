from fastapi import APIRouter

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)

@router.get("/monthly-revenue")
def monthly_revenue():
    return {
        "revenue": 500000
    }

@router.get("/top-products")
def top_products():
    return {
        "products": [
            "Laptop",
            "Mobile",
            "Headphones"
        ]
    }

@router.get("/vendor-sales")
def vendor_sales():
    return {
        "sales": 250000
    }

@router.get("/customer-purchases")
def customer_purchases():
    return {
        "customers": 100
    }

@router.get("/low-stock")
def low_stock():
    return {
        "products": []
    }