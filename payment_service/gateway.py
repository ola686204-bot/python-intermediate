"""Simulated payment gateway integration."""

from .exceptions import (
    GatewayTimeoutError,
    GatewayResponseError,
    CardDeclinedError,
    FraudBlockError,
    InsufficientFundsError,
    DuplicateTransactionError,
)


class GatewayClient:
    """Simulated client for communicating with a payment gateway."""

    def __init__(self):
        """Initialize the gateway client."""
        self.processed_idempotency_keys = set()

    def charge(self, amount, currency, card_token, idempotency_key):
        """Process a simulated payment charge.

        Args:
            amount: Amount to charge.
            currency: Currency of the transaction.
            card_token: Token representing the customer's card.
            idempotency_key: Unique key used to prevent duplicate charges.

        Returns:
            A dictionary containing the successful transaction response.

        Raises:
            GatewayTimeoutError: If the simulated gateway times out.
            FraudBlockError: If the transaction is blocked for fraud.
            CardDeclinedError: If the card is declined.
            InsufficientFundsError: If the card has insufficient funds.
            DuplicateTransactionError: If the idempotency key was already used.
            GatewayResponseError: If an unexpected gateway error occurs.
        """

        try:
            # Check for duplicate transactions first.
            if idempotency_key in self.processed_idempotency_keys:
                raise DuplicateTransactionError(
                    original_transaction_id=idempotency_key
                )

            # Simulate a gateway timeout.
            if "timeout" in card_token:
                raise GatewayTimeoutError()

            # Fraud must be checked before general decline.
            if "fraud" in card_token:
                raise FraudBlockError(
                    amount=amount,
                    card_last_four=self._get_last_four(card_token),
                    decline_reason="Transaction blocked for suspected fraud",
                )

            # Simulate a declined card.
            if "decline" in card_token:
                raise CardDeclinedError(
                    amount=amount,
                    card_last_four=self._get_last_four(card_token),
                    decline_reason="Card was declined by the issuer",
                )

            # Simulate insufficient funds.
            if "insufficient" in card_token:
                raise InsufficientFundsError(
                    "Card has insufficient funds"
                )

            # Simulate a successful gateway request.
            response = self._simulate_network_call(
                amount,
                currency,
                card_token,
                idempotency_key,
            )

            # Track the key only after a successful transaction.
            self.processed_idempotency_keys.add(idempotency_key)

            return response

        except (
            GatewayTimeoutError,
            CardDeclinedError,
            InsufficientFundsError,
            DuplicateTransactionError,
        ):
            # These are expected payment errors.
            # Re-raise them unchanged.
            raise

        except Exception as error:
            # Convert unexpected errors into a gateway-specific exception.
            raise GatewayResponseError(
                gateway_response_code="GATEWAY_ERROR",
                gateway_message="Unexpected error from payment gateway",
            ) from error

    @staticmethod
    def _get_last_four(card_token):
        """Extract the last four characters from a card token.

        Args:
            card_token: Card token string.

        Returns:
            The last four characters of the token.
        """
        return card_token[-4:]

    @staticmethod
    def _simulate_network_call(
        amount,
        currency,
        card_token,
        idempotency_key,
    ):
        """Simulate a successful network request to a payment gateway.

        Args:
            amount: Amount to charge.
            currency: Currency of the transaction.
            card_token: Card token.
            idempotency_key: Unique transaction key.

        Returns:
            A successful payment response dictionary.
        """
        return {
            "status": "success",
            "transaction_id": f"txn_{idempotency_key}",
            "amount": amount,
            "currency": currency,
            "message": "Payment processed successfully",
        }
