from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


OrderStatus = Literal["pending", "paid", "completed", "cancelled"]


class PackageRead(BaseModel):
    label: str
    amount: int
    price: float


class CatalogItemRead(BaseModel):
    key: str
    title: str
    subtitle: str
    accent: str
    packages: list[PackageRead]


class CatalogResponse(BaseModel):
    items: list[CatalogItemRead]


class OrderCreate(BaseModel):
    telegram_id: int = Field(..., description="Telegram user ID")
    game: str
    player_id: str
    package_name: str
    amount: int
    price: float

    model_config = ConfigDict(extra="ignore")


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class OrderRead(BaseModel):
    id: int
    user_id: int
    game: str
    player_id: str
    package_name: str
    amount: int
    price: float
    status: OrderStatus
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class OrderListResponse(BaseModel):
    items: list[OrderRead]


class PaymentActionResponse(BaseModel):
    message: str
    provider: str
    transaction_id: str
    order: OrderRead
