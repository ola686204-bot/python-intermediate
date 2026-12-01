"""Top-level API response handling."""

from dataclasses import asdict

from .processor import PaymentProcessor
from .exceptions import (
    PaymentServiceError,
    ValidationError,
    FraudBlockError,
    CardDeclinedError,
    InsufficientFundsError,
    DuplicateTransactionError,
    GatewayTimeoutError,
)


processor = PaymentProcessor()


def handle_payment(request):
    """Process a payment and convert exceptions into API responses.

    Args:
        request: Dictionary containing payment request information.

    Returns:
        Dictionary representing an HTTP-style API response.
    """

    try:
        result = processor.process(request)

        return {
            "status": 200,
            "data": asdict(result),
        }

    except ValidationError as error:
        return {
            "status": 400,
            "error": "VALIDATION_ERROR",
            "field": error.field,
            "message": str(error),
        }

    except FraudBlockError as error:
        return {
            "status": 403,
            "error": "FRAUD_BLOCK",
            "message": str(error),
        }

    except CardDeclinedError as error:
        return {
            "status": 402,
            "error": "CARD_DECLINED",
            "decline_reason": error.decline_reason,
            "message": str(error),
        }

    except InsufficientFundsError as error:
        return {
            "status": 402,
            "error": "INSUFFICIENT_FUNDS",
            "message": str(error),
        }

    except DuplicateTransactionError as error:
        return {
            "status": 409,
            "error": "DUPLICATE_TRANSACTION",
            "original_id": error.original_transaction_id,
            "message": str(error),
        }

    except GatewayTimeoutError:
        return {
            "status": 504,
            "error": "GATEWAY_TIMEOUT",
            "message": "Payment gateway timed out. Please retry.",
        }

    except PaymentServiceError as error:
        return {
            "status": 500,
            "error": "INTERNAL_ERROR",
            "message": str(error),
        }