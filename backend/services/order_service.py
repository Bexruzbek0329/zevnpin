from sqlalchemy.orm import Session

from backend.models.order import Order
from backend.schemas.order import OrderCreate, OrderStatus
from backend.services.user_service import get_or_create_user


def create_order(db: Session, payload: OrderCreate) -> Order:
    """Persist a new order from the Mini App."""
    user = get_or_create_user(db, telegram_id=payload.telegram_id)
    order = Order(
        user_id=user.id,
        game=payload.game,
        player_id=payload.player_id,
        package_name=payload.package_name,
        amount=payload.amount,
        price=payload.price,
        status="pending",
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return order


def get_orders(db: Session, telegram_id: int, limit: int = 20) -> list[Order]:
    """Return latest orders for one Telegram user."""
    user = get_or_create_user(db, telegram_id=telegram_id)
    return (
        db.query(Order)
        .filter(Order.user_id == user.id)
        .order_by(Order.created_at.desc())
        .limit(limit)
        .all()
    )


def get_order_by_id(db: Session, order_id: int) -> Order | None:
    """Fetch order by primary key."""
    return db.query(Order).filter(Order.id == order_id).first()


def update_order_status(db: Session, order_id: int, new_status: OrderStatus) -> Order | None:
    """Update order status and return the changed record."""
    order = get_order_by_id(db, order_id)
    if not order:
        return None

    order.status = new_status
    db.commit()
    db.refresh(order)
    return order
