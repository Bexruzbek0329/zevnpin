from dataclasses import dataclass
from typing import Protocol

from backend.models.order import Order
from backend.schemas.order import OrderStatus


@dataclass
class PaymentResult:
    provider: str
    transaction_id: str
    status: OrderStatus


class PaymentProvider(Protocol):
    """Shared contract for mock and future real providers."""

    provider_name: str

    def create_payment(self, order: Order) -> PaymentResult:
        ...
