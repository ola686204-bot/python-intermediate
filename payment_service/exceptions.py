"""Custom exceptions for the payment service."""


class PaymentServiceError(Exception):
    """Base exception for all payment service errors."""

    pass


class ValidationError(PaymentServiceError):
    """Base exception for input validation errors.

    Args:
        field: The name of the field that failed validation.
        value: The value that failed validation.
        reason: The reason the value is invalid.
    """

    def __init__(self, field, value, reason):
        self.field = field
        self.value = value
        self.reason = reason

        message = (
            f"Validation error for '{field}': {reason}. "
            f"Received value: {value!r}"
        )

        super().__init__(message)


class MissingFieldError(ValidationError):
    """Exception raised when a required field is missing."""

    def __init__(self, field, value=None, reason="Field is required"):
        super().__init__(field, value, reason)


class InvalidFieldError(ValidationError):
    """Exception raised when a field contains an invalid value."""

    def __init__(self, field, value, reason):
        super().__init__(field, value, reason)


class GatewayError(PaymentServiceError):
    """Base exception for payment gateway errors.

    Args:
        gateway_response_code: Response code returned by the gateway.
        gateway_message: Message returned by the gateway.
    """

    def __init__(self, gateway_response_code, gateway_message):
        self.gateway_response_code = gateway_response_code
        self.gateway_message = gateway_message

        message = (
            f"Gateway error [{gateway_response_code}]: "
            f"{gateway_message}"
        )

        super().__init__(message)


class GatewayTimeoutError(GatewayError):
    """Exception raised when the payment gateway times out."""

    def __init__(
        self,
        gateway_response_code="TIMEOUT",
        gateway_message="Payment gateway request timed out",
    ):
        super().__init__(gateway_response_code, gateway_message)


class GatewayResponseError(GatewayError):
    """Exception raised when the gateway returns an error response."""

    def __init__(self, gateway_response_code, gateway_message):
        super().__init__(gateway_response_code, gateway_message)


class TransactionError(PaymentServiceError):
    """Base exception for transaction-related errors."""

    pass


class InsufficientFundsError(TransactionError):
    """Exception raised when a card has insufficient funds."""

    def __init__(self, message="Insufficient funds"):
        super().__init__(message)


class CardDeclinedError(TransactionError):
    """Exception raised when a card transaction is declined.

    Args:
        amount: The transaction amount.
        card_last_four: The last four digits of the card.
        decline_reason: The reason the card was declined.
    """

    def __init__(self, amount, card_last_four, decline_reason):
        self.amount = amount
        self.card_last_four = card_last_four
        self.decline_reason = decline_reason

        message = (
            f"Card ending in {card_last_four} was declined. "
            f"Amount: {amount}. Reason: {decline_reason}"
        )

        super().__init__(message)


class FraudBlockError(CardDeclinedError):
    """Exception raised when a transaction is blocked for suspected fraud."""

    def __init__(self, amount, card_last_four, decline_reason="Fraud detected"):
        super().__init__(
            amount,
            card_last_four,
            decline_reason,
        )


class DuplicateTransactionError(TransactionError):
    """Exception raised when a transaction has already been processed.

    Args:
        original_transaction_id: ID of the original transaction.
    """

    def __init__(self, original_transaction_id):
        self.original_transaction_id = original_transaction_id

        message = (
            f"Duplicate transaction detected. "
            f"Original transaction ID: {original_transaction_id}"
        )

        super().__init__(message)


class AuthorizationError(PaymentServiceError):
    """Base exception for authorization-related errors."""

    pass


class UnauthorizedError(AuthorizationError):
    """Exception raised when a request is not authorized."""

    def __init__(self, message="Unauthorized request"):
        super().__init__(message)


class RateLimitError(AuthorizationError):
    """Exception raised when a client exceeds the allowed request rate."""

    def __init__(self, message="Rate limit exceeded"):
        super().__init__(message)
