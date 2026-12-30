import secrets

from sqlalchemy.orm import Session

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