from datetime import date
import logging
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload
from app.product_model import Category, PriceHistory, Product
from app.validaciones import es_precio_valido

log = logging.getLogger(__name__)


class ProductNotFoundError(Exception):
    """Se lanza cuando no existe un producto con el id indicado."""


def change_price(session, product_id, new_price_cents, changed_on=None):
    if not es_precio_valido(new_price_cents):
        raise ValueError(f"Precio no válido: {new_price_cents}")

    if changed_on is None:
        changed_on = date.today()

    product = session.get(Product, product_id)

    if product is None:
        raise ProductNotFoundError(f"No existe un producto con id={product_id}")

    if product.price_cents == new_price_cents:
        log.info(
            "Precio sin cambios para producto %s (id=%s): se mantiene en %s céntimos",
            product.name,
            product.id,
            product.price_cents,
        )
        return None

    old_price_cents = product.price_cents
    history_entry = PriceHistory(
        product_id=product.id,
        changed_on=changed_on,
        price_cents=new_price_cents,
    )
    session.add(history_entry)

    product.price_cents = new_price_cents

    session.commit()

    log.info(
        "Precio actualizado para producto %s (id=%s): %s -> %s céntimos",
        product.name,
        product.id,
        old_price_cents,
        new_price_cents,
    )
    return history_entry


def list_products(session: Session, cursor=None, limit=12, category_id=None):
    query = (
        select(Product)
        .options(joinedload(Product.category))
        .order_by(Product.id)
        .limit(limit)
    )
    if cursor is not None:
        query = query.where(Product.id > cursor)
    if category_id is not None:
        query = query.where(Product.category_id == category_id)
    return session.scalars(query).all()


def list_products_page(session: Session, cursor=None, limit=12, category_id=None):
    encontrados = list_products(
        session,
        cursor=cursor,
        limit=limit + 1,
        category_id=category_id,
    )
    hay_mas = len(encontrados) > limit
    items = encontrados[:limit]
    next_cursor = items[-1].id if hay_mas else None
    return {"items": items, "next_cursor": next_cursor}


def list_categories(session: Session):
    return session.scalars(
        select(Category)
        .order_by(Category.name)
    ).all()


def get_product(session: Session, product_id: int):
    product = session.get(
        Product,
        product_id,
        options=[joinedload(Product.category)],
    )
    if product is None:
        raise ProductNotFoundError(f"No existe un producto con id={product_id}")
    return product