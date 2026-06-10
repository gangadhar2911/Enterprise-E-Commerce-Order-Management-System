from fastapi import Depends
from fastapi import HTTPException

from app.dependencies.auth import get_current_user


def admin_only(
    current_user=Depends(
        get_current_user
    )
):

    if current_user["role"] != "ADMIN":
        raise HTTPException(
            status_code=403,
            detail="Admin Access Required"
        )

    return current_user


def vendor_only(
    current_user=Depends(
        get_current_user
    )
):

    if current_user["role"] != "VENDOR":
        raise HTTPException(
            status_code=403,
            detail="Vendor Access Required"
        )

    return current_user


def customer_only(
    current_user=Depends(
        get_current_user
    )
):

    if current_user["role"] != "CUSTOMER":
        raise HTTPException(
            status_code=403,
            detail="Customer Access Required"
        )

    return current_user


def delivery_only(
    current_user=Depends(
        get_current_user
    )
):

    if current_user["role"] != "DELIVERY":
        raise HTTPException(
            status_code=403,
            detail="Delivery Access Required"
        )

    return current_user