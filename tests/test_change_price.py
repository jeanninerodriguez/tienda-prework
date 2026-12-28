import pytest
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from app.product_model import Base, PriceHistory, Product, Category
from app.product_service import change_price


@pytest.fixture
def session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    with Session(engine) as db_session:
        yield db_session


@pytest.fixture
def ipad(session):
    tablets = Category(name="tablets")
    product = Product(
        name="iPad",
        category=tablets,
        price_cents=44900,
        stock=10,
    )
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def test_change_price_crea_una_fila_en_historico(session, ipad):
    change_price(session, ipad.id, 37900)

    count = session.scalar(
        select(func.count()).where(PriceHistory.product_id == ipad.id)
    )
    assert count == 1


def test_change_price_mismo_precio_no_crea_fila_en_historico(session, ipad):
    change_price(session, ipad.id, ipad.price_cents)

    count = session.scalar(
        select(func.count()).where(PriceHistory.product_id == ipad.id)
    )
    assert count == 0
