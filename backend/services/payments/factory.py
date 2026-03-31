from backend.services.payments.base import PaymentProvider
from backend.services.payments.mock import MockPaymentProvider


def get_payment_provider(provider_name: str = "mock") -> PaymentProvider:
    """Return selected provider. Add Click/Payme providers here later."""
    providers: dict[str, PaymentProvider] = {
        "mock": MockPaymentProvider(),
    }
    return providers.get(provider_name, providers["mock"])
