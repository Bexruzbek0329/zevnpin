from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.schemas.order import (
    CatalogResponse,
    OrderCreate,
    OrderListResponse,
    OrderRead,
    OrderStatusUpdate,
    PaymentActionResponse,
)
from backend.services.catalog_service import get_catalog_items
from backend.services.order_service import (
    create_order,
    get_orders,
    get_order_by_id,
    update_order_status,
)
from backend.services.payments.factory import get_payment_provider

router = APIRouter(prefix="/api", tags=["Mini App"])


@router.get("/catalog", response_model=CatalogResponse)
def catalog() -> CatalogResponse:
    """Return static game/package catalog for the Mini App."""
    return CatalogResponse(items=get_catalog_items())


@router.post("/orders", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
def create_order_endpoint(payload: OrderCreate, db: Session = Depends(get_db)) -> OrderRead:
    """Create a new order and auto-create the user if needed."""
    return create_order(db, payload)


@router.get("/orders", response_model=OrderListResponse)
def get_orders_endpoint(
    telegram_id: int = Query(..., description="Telegram foydalanuvchi ID"),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
) -> OrderListResponse:
    """Return order history for a Telegram user."""
    items = get_orders(db, telegram_id=telegram_id, limit=limit)
    return OrderListResponse(items=items)


@router.patch("/orders/{order_id}/status", response_model=OrderRead)
def update_order_status_endpoint(
    order_id: int,
    payload: OrderStatusUpdate,
    db: Session = Depends(get_db),
) -> OrderRead:
    """Update order state manually or from future payment callbacks."""
    order = update_order_status(db, order_id=order_id, new_status=payload.status)
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order topilmadi")
    return order


@router.post("/payments/mock/{order_id}", response_model=PaymentActionResponse)
def run_mock_payment(order_id: int, db: Session = Depends(get_db)) -> PaymentActionResponse:
    """Run mock payment flow so the UI can simulate a real provider."""
    order = get_order_by_id(db, order_id)
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order topilmadi")

    provider = get_payment_provider("mock")
    result = provider.create_payment(order)
    updated_order = update_order_status(db, order_id=order_id, new_status=result.status)
    return PaymentActionResponse(
        message="Mock payment muvaffaqiyatli bajarildi",
        provider=result.provider,
        transaction_id=result.transaction_id,
        order=updated_order,
    )
