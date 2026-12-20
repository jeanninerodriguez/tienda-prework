from datetime import date
from sqlalchemy.orm import Session
from app.product_model import PriceHistory, Product
from app.validaciones import es_precio_valido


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
        return None

    history_entry = PriceHistory(product_id=product.id, changed_on=changed_on, price_cents=new_price_cents, )
    session.add(history_entry)

    product.price_cents = new_price_cents

    session.commit()
    return history_entry