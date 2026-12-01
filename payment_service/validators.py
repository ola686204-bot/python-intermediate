"""Input validation for payment requests."""

import re

from .exceptions import MissingFieldError, InvalidFieldError


def validate_payment_request(request):
    """Validate a payment request.

    Args:
        request: Dictionary containing payment request data.

    Raises:
        MissingFieldError: If a required field is missing.
        InvalidFieldError: If a field contains an invalid value.
    """

    # Request itself must be a dictionary.
    if not isinstance(request, dict):
        raise InvalidFieldError(
            "request",
            request,
            "Request must be a dictionary",
        )

   
    # amount
   
    if "amount" not in request:
        raise MissingFieldError("amount")

    amount = request["amount"]

    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise InvalidFieldError(
            "amount",
            amount,
            "Amount must be a number",
        )

    if amount <= 0:
        raise InvalidFieldError(
            "amount",
            amount,
            "Amount must be positive",
        )

    if amount > 1_000_000:
        raise InvalidFieldError(
            "amount",
            amount,
            "Amount must not exceed 1,000,000",
        )

    # currency

    if "currency" not in request:
        raise MissingFieldError("currency")

    currency = request["currency"]

    allowed_currencies = ["NGN", "USD", "GBP", "EUR", "KES"]

    if currency not in allowed_currencies:
        raise InvalidFieldError(
            "currency",
            currency,
            f"Currency must be one of {allowed_currencies}",
        )

    # card_token

    if "card_token" not in request:
        raise MissingFieldError("card_token")

    card_token = request["card_token"]

    if not isinstance(card_token, str) or not card_token:
        raise InvalidFieldError(
            "card_token",
            card_token,
            "Card token must be a non-empty string",
        )

    if not card_token.startswith("tok_"):
        raise InvalidFieldError(
            "card_token",
            card_token,
            "Card token must start with 'tok_'",
        )

    # merchant_id

    if "merchant_id" not in request:
        raise MissingFieldError("merchant_id")

    merchant_id = request["merchant_id"]

    if not isinstance(merchant_id, str):
        raise InvalidFieldError(
            "merchant_id",
            merchant_id,
            "Merchant ID must be a string",
        )

    if not re.fullmatch(r"MERCH-\d{3}", merchant_id):
        raise InvalidFieldError(
            "merchant_id",
            merchant_id,
            "Merchant ID must match the pattern MERCH-###",
        )


    # idempotency_key

    if "idempotency_key" not in request:
        raise MissingFieldError("idempotency_key")

    idempotency_key = request["idempotency_key"]

    if not isinstance(idempotency_key, str) or not idempotency_key:
        raise InvalidFieldError(
            "idempotency_key",
            idempotency_key,
            "Idempotency key must be a non-empty string",
        )

    if len(idempotency_key) > 64:
        raise InvalidFieldError(
            "idempotency_key",
            idempotency_key,
            "Idempotency key must not exceed 64 characters",
        )

    # metadata

    if "metadata" in request:
        metadata = request["metadata"]

        if not isinstance(metadata, dict):
            raise InvalidFieldError(
                "metadata",
                metadata,
                "Metadata must be a dictionary",
            )

    return True

