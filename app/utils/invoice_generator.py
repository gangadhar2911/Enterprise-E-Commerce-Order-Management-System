from app.utils.tax import calculate_tax

def generate_invoice_data(amount):
    tax = calculate_tax(amount)

    return {
        "amount": amount,
        "tax": tax,
        "total": amount + tax
    }