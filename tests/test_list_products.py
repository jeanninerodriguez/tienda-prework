import pytest
from app.product_model import Category, Product
from app.product_service import list_products, list_products_page


@pytest.fixture
def cinco_productos(session):
    tablets = Category(name="tablets")
    for numero in range(1, 6):
        session.add(
            Product(
                name=f"Tablet {numero}",
                category=tablets,
                price_cents=1000,
                stock=1,
            )
        )
    session.commit()


def test_primera_pagina(session, cinco_productos):
    pagina = list_products(session, limit=2)
    assert [p.id for p in pagina] == [1, 2]


def test_pagina_siguiente(session, cinco_productos):
    pagina = list_products(session, cursor=2, limit=2)
    assert [p.id for p in pagina] == [3, 4]


def test_hay_mas_paginas(session, cinco_productos):
    pagina = list_products_page(session, limit=2)
    assert [p.id for p in pagina["items"]] == [1, 2]
    assert pagina["next_cursor"] == 2


def test_ultima_pagina(session, cinco_productos):
    pagina = list_products_page(session, cursor=3, limit=2)
    assert [p.id for p in pagina["items"]] == [4, 5]
    assert pagina["next_cursor"] is None


def test_filtra_por_categoria(session, cinco_productos):
    perifericos = Category(name="perifericos")
    session.add(Product(name="Mouse", category=perifericos, price_cents=2499, stock=1))
    session.commit()

    pagina = list_products_page(session, category_id=perifericos.id)
    assert [p.name for p in pagina["items"]] == ["Mouse"]