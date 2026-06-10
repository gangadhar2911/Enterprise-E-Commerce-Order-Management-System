from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.review import Review

from app.schemas.review import ReviewCreate

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)

@router.post("/add")
def add_review(
    review: ReviewCreate,
    db: Session = Depends(get_db)
):
    new_review = Review(
        product_id=review.product_id,
        customer_id=review.customer_id,
        rating=review.rating,
        review_text=review.review_text
    )

    db.add(new_review)
    db.commit()
    db.refresh(new_review)

    return {
        "message": "Review Added",
        "id": new_review.id
    }


@router.get("/")
def get_reviews(
    db: Session = Depends(get_db)
):
    return db.query(Review).all()