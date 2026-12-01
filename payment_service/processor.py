"""Main payment processing logic."""

from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone

from . import validators
from .exceptions import PaymentServiceError
from .gateway import GatewayClient


@dataclass
class PaymentResult:
    """Represent the result of a successfully processed payment.

    Attributes:
        transaction_id: Unique identifier for the transaction.
        status: Current status of the payment.
        amount: Payment amount.
        currency: Payment currency.
        timestamp: Time at which the payment was processed.
    """

    transaction_id: str
    status: str
    amount: float
    currency: str
    timestamp: datetime


@contextmanager
def payment_attempt_logger(request):
    """Log the start and end of a payment attempt.

    Args:
        request: Payment request being processed.
    """
    idempotency_key = request.get("idempotency_key", "unknown")

    print(f"[PAYMENT START] idempotency_key={idempotency_key}")

    try:
        yield
    finally:
        print(f"[PAYMENT END] idempotency_key={idempotency_key}")


class PaymentProcessor:
    """Process payment requests through validation and a gateway."""

    def __init__(self, gateway=None):
        """Initialize the payment processor.

        Args:
            gateway: Gateway client to use for processing payments.
        """
        self.gateway = gateway or GatewayClient()

    def process(self, request):
        """Validate and process a payment request.

        Args:
            request: Dictionary containing payment request information.

        Returns:
            PaymentResult containing transaction details.

        Raises:
            PaymentServiceError: If a payment service error occurs.
        """

        with payment_attempt_logger(request):

            # 1. Validate the payment request.
            validators.validate_payment_request(request)

            try:
                # 2. Charge the payment through the gateway.
                gateway_response = self.gateway.charge(
                    amount=request["amount"],
                    currency=request["currency"],
                    card_token=request["card_token"],
                    idempotency_key=request["idempotency_key"],
                )

            except PaymentServiceError:
                # Preserve the original specific exception.
                # This allows handlers.py to distinguish:
                # CardDeclinedError, FraudBlockError,
                # GatewayTimeoutError, etc.
                raise

            # 3. Extract the gateway response.
            transaction_id = gateway_response["transaction_id"]
            status = gateway_response["status"]

            # 4. Internal invariants.
            assert isinstance(transaction_id, str)
            assert transaction_id.strip() != ""

            assert status in ("success", "pending")

            # 5. Return the payment result.
            return PaymentResult(
                transaction_id=transaction_id,
                status=status,
                amount=request["amount"],
                currency=request["currency"],
                timestamp=datetime.now(timezone.utc),
            )
