import uuid

def generate_invoice_number():
    return "INV-" + str(uuid.uuid4())[:8]