from sqlalchemy.orm import Session

from app.db import engine
from app.product_model import Product
from app.product_service import list_products

with Session(engine) as session:
    if list_products(session):
        print("Ya hay productos, no se agrega nada")
    else:
        session.add_all([
            Product(name="iPad", category="tablets", price_cents=44900, stock=1),
            Product(name="Mouse", category="perifericos", price_cents=2499, stock=0),
        ])
        session.commit()
        print("Productos agregados")