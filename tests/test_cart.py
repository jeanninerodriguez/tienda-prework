import pytest
from sqlalchemy import select

from app.cart_service import cart_summary, create_cart, set_cart_item
from app.product_model import CartItem, Category, Product


@pytest.fixture
def mouse(session):
    product = Product(
        name="Mouse",
        category=Category(name="perifericos"),
        price_cents=2999,
        stock=5,
    )
    session.add(product)
    session.commit()
    return product


def test_each_cart_gets_a_different_token(session):
    first = create_cart(session)
    second = create_cart(session)

    assert first.token != second.token


def test_repeating_the_same_request_keeps_one_line(session, mouse):
    cart = create_cart(session)

    set_cart_item(session, cart.token, mouse.id, 1)
    set_cart_item(session, cart.token, mouse.id, 1)

    lines = session.scalars(select(CartItem)).all()
    assert len(lines) == 1
    assert lines[0].quantity == 1


def test_new_quantity_replaces_the_old_one(session, mouse):
    cart = create_cart(session)

    set_cart_item(session, cart.token, mouse.id, 1)
    set_cart_item(session, cart.token, mouse.id, 3)

    line = session.scalars(select(CartItem)).one()
    assert line.quantity == 3


def test_empty_cart_total_is_zero(session):
    cart = create_cart(session)

    summary = cart_summary(session, cart.token)

    assert summary["items"] == []
    assert summary["total_cents"] == 0


def test_summary_uses_the_current_product_price(session, mouse):
    cart = create_cart(session)
    set_cart_item(session, cart.token, mouse.id, 2)
    mouse.price_cents = 2500
    session.commit()

    summary = cart_summary(session, cart.token)

    assert summary["items"][0]["subtotal_cents"] == 5000
    assert summary["total_cents"] == 5000