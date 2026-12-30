import secrets

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.product_model import Cart, CartItem


def create_cart(session: Session):
    cart = Cart(token=secrets.token_urlsafe(32))
    session.add(cart)
    session.commit()
    return cart


def set_cart_item(session: Session, token: str, product_id: int, quantity: int):
    line = session.get(CartItem, (token, product_id))
    if line is None:
        line = CartItem(cart_token=token, product_id=product_id, quantity=quantity)
        session.add(line)
    else:
        line.quantity = quantity
    session.commit()
    return line


def cart_summary(session: Session, token: str):
    lines = session.scalars(
        select(CartItem)
        .options(joinedload(CartItem.product))
        .where(CartItem.cart_token == token)
        .order_by(CartItem.product_id)
    ).all()

    items = []
    total_cents = 0
    for line in lines:
        subtotal_cents = line.quantity * line.product.price_cents
        items.append(
            {
                "product_id": line.product_id,
                "name": line.product.name,
                "price_cents": line.product.price_cents,
                "quantity": line.quantity,
                "subtotal_cents": subtotal_cents,
            }
        )
        total_cents += subtotal_cents

    return {"token": token, "items": items, "total_cents": total_cents}