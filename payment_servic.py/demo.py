"""Demonstration of the payment service exception architecture."""

from payment_service.handler import handle_payment
from payment_service.exceptions import PaymentServiceError
from payment_service.processor import PaymentProcessor
import payment_service.handler as handlers_module


def print_scenario(number, title, request):
    """Run a payment scenario and print its response.

    Args:
        number: Scenario number.
        title: Description of the scenario.
        request: Payment request dictionary.
    """
    print(f"\n{'=' * 50}")
    print(f"SCENARIO {number}: {title}")
    print(f"{'=' * 50}")

    response = handle_payment(request)

    print(response)


# =========================================================
# 1. Successful payment
# =========================================================

print_scenario(
    1,
    "Successful Payment",
    {
        "amount": 150.00,
        "currency": "NGN",
        "card_token": "tok_visa_4242",
        "merchant_id": "MERCH-001",
        "idempotency_key": "order-success-001",
        "metadata": {
            "order_id": "1001",
            "customer_email": "ada@example.com",
        },
    },
)


# =========================================================
# 2. Validation failure
# =========================================================

print_scenario(
    2,
    "Validation Failure",
    {
        "amount": -50.00,
        "currency": "NGN",
        "card_token": "tok_visa_4242",
        "merchant_id": "MERCH-001",
        "idempotency_key": "order-validation-001",
        "metadata": {},
    },
)


# =========================================================
# 3. Card declined
# =========================================================

print_scenario(
    3,
    "Card Declined",
    {
        "amount": 200.00,
        "currency": "NGN",
        "card_token": "tok_decline_4242",
        "merchant_id": "MERCH-001",
        "idempotency_key": "order-decline-001",
        "metadata": {},
    },
)


# =========================================================
# 4. Fraud block
# =========================================================

print_scenario(
    4,
    "Fraud Block",
    {
        "amount": 5000.00,
        "currency": "NGN",
        "card_token": "tok_fraud_4242",
        "merchant_id": "MERCH-001",
        "idempotency_key": "order-fraud-001",
        "metadata": {},
    },
)


# =========================================================
# 5. Insufficient funds
# =========================================================

print_scenario(
    5,
    "Insufficient Funds",
    {
        "amount": 750000.00,
        "currency": "NGN",
        "card_token": "tok_insufficient_4242",
        "merchant_id": "MERCH-001",
        "idempotency_key": "order-funds-001",
        "metadata": {},
    },
)


# =========================================================
# 6. Duplicate transaction
# =========================================================

duplicate_request = {
    "amount": 150.00,
    "currency": "NGN",
    "card_token": "tok_visa_4242",
    "merchant_id": "MERCH-001",
    "idempotency_key": "order-duplicate-001",
    "metadata": {},
}


# First attempt should succeed.
print_scenario(
    6,
    "Duplicate Transaction - First Attempt",
    duplicate_request,
)


# Second attempt should return 409.
print_scenario(
    6,
    "Duplicate Transaction - Second Attempt",
    duplicate_request,
)


# =========================================================
# 7. Gateway timeout
# =========================================================

print_scenario(
    7,
    "Gateway Timeout",
    {
        "amount": 300.00,
        "currency": "NGN",
        "card_token": "tok_timeout_4242",
        "merchant_id": "MERCH-001",
        "idempotency_key": "order-timeout-001",
        "metadata": {},
    },
)


# =========================================================
# 8. Other PaymentServiceError
# =========================================================

class FailingGateway:
    """Gateway that simulates an unexpected payment service error."""

    def charge(self, amount, currency, card_token, idempotency_key):
        """Raise a generic payment service error."""
        raise PaymentServiceError(
            "Unexpected internal payment error"
        )


# Save the normal processor.
original_processor = handlers_module.processor

# Replace it with a processor using the failing gateway.
handlers_module.processor = PaymentProcessor(
    gateway=FailingGateway()
)


print_scenario(
    8,
    "Other PaymentServiceError",
    {
        "amount": 100.00,
        "currency": "NGN",
        "card_token": "tok_visa_4242",
        "merchant_id": "MERCH-001",
        "idempotency_key": "order-internal-error-001",
        "metadata": {},
    },
)


# Restore the normal processor.
handlers_module.processor = original_processor
