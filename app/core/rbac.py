from fastapi import Depends, HTTPException
from app.dependencies.auth import get_current_user

def admin_required(current_user=Depends(get_current_user)):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )
    return current_user

def vendor_required(current_user=Depends(get_current_user)):
    if current_user.role != "VENDOR":
        raise HTTPException(
            status_code=403,
            detail="Vendor access required"
        )
    return current_user

def customer_required(current_user=Depends(get_current_user)):
    if current_user.role != "CUSTOMER":
        raise HTTPException(
            status_code=403,
            detail="Customer access required"
        )
    return current_user

def delivery_required(current_user=Depends(get_current_user)):
    if current_user.role != "DELIVERY_PARTNER":
        raise HTTPException(
            status_code=403,
            detail="Delivery access required"
        )
    return current_user