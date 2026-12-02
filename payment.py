def process_payment(amount):
    return f"Processing payment of {amount}"


def payment_status():
    return "Payment pending"


def payment_complete():
    return True

def payment_failed():
    return False


def validate_payment(amount):
    if amount <= 10:
        return False
    return True
