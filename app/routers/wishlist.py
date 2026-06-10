from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.wishlist import Wishlist
from app.models.wishlist import WishlistItem

from app.schemas.wishlist import AddWishlist

router = APIRouter(
    prefix="/wishlist",
    tags=["Wishlist"]
)

@router.post("/add")
def add_wishlist(
    item: AddWishlist,
    db: Session = Depends(get_db)
):

    wishlist = db.query(Wishlist).filter(
        Wishlist.customer_id == item.customer_id
    ).first()

    if not wishlist:
        wishlist = Wishlist(
            customer_id=item.customer_id
        )

        db.add(wishlist)
        db.commit()
        db.refresh(wishlist)

    wishlist_item = WishlistItem(
        wishlist_id=wishlist.id,
        product_id=item.product_id
    )

    db.add(wishlist_item)
    db.commit()

    return {
        "message": "Added To Wishlist"
    }