from uuid import uuid4

from backend.models.order import Order
from backend.services.payments.base import PaymentProvider, PaymentResult


class MockPaymentProvider(PaymentProvider):
    """Simple fake provider for development and UI testing."""

    provider_name = "mock"

    def create_payment(self, order: Order) -> PaymentResult:
        transaction_id = f"MOCK-{order.id}-{uuid4().hex[:8].upper()}"
        return PaymentResult(
            provider=self.provider_name,
            transaction_id=transaction_id,
            status="paid",
        )
