import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models.invoice import Invoice

from app.schemas.invoice import (
    InvoiceCreate
)

router = APIRouter(
    prefix="/invoice",
    tags=["Invoice"]
)

@router.post("/generate")
def generate_invoice(
    data: InvoiceCreate,
    db: Session = Depends(get_db)
):
    tax = data.amount * 0.18

    total = data.amount + tax

    invoice = Invoice(
        order_id=data.order_id,
        invoice_number="INV-" + str(uuid.uuid4())[:8],
        amount=data.amount,
        tax=tax,
        total=total
    )

    db.add(invoice)
    db.commit()
    db.refresh(invoice)

    return invoice

@router.get("/")
def get_invoices(
    db: Session = Depends(get_db)
):
    return db.query(Invoice).all()