import secrets

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.product_model import Cart, CartItem
from app.product_service import get_product
from app.validaciones import es_cantidad_valida


class CartNotFoundError(Exception):
    """Se lanza cuando no existe un carrito con el token indicado."""


def get_cart(session: Session, token: str):
    cart = session.get(Cart, token)
    if cart is None:
        raise CartNotFoundError("No existe un carrito con ese token")
    return cart


def create_cart(session: Session):
    cart = Cart(token=secrets.token_urlsafe(32))
    session.add(cart)
    session.commit()
    return cart


def set_cart_item(session: Session, token: str, product_id: int, quantity: int):
    if not es_cantidad_valida(quantity):
        raise ValueError(f"Cantidad no válida: {quantity}")
    get_cart(session, token)
    get_product(session, product_id)

    line = session.get(CartItem, (token, product_id))
    if line is None:
        line = CartItem(cart_token=token, product_id=product_id, quantity=quantity)
        session.add(line)
    else:
        line.quantity = quantity
    session.commit()
    return line


def cart_summary(session: Session, token: str):
    get_cart(session, token)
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


def remove_cart_item(session: Session, token: str, product_id: int):
    get_cart(session, token)
    line = session.get(CartItem, (token, product_id))
    if line is not None:
        session.delete(line)
        session.commit()