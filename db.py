from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError


from product_model import Base, Product

engine = create_engine("sqlite:///:memory:", echo=False)
Base.metadata.create_all(engine)

session = Session(engine)

ipad = Product(name="iPad", category="tablets", price_cents=44900, stock=1)
mouse = Product(name="Mouse", category="perifericos", price_cents=2499, stock=0)

session.add_all([ipad, mouse])

print("ANTES del commit, id:", ipad.id)
session.commit()
print("DESPUÉS del commit, id:", ipad.id)

ipad.stock = Product.stock - 1
session.commit()
print("Primera venta, stock:", ipad.stock)

try:
    ipad.stock = Product.stock - 1
    session.commit()
    print("Segunda venta, stock:", ipad.stock)
except IntegrityError:
    session.rollback()
    print("Venta rechazada, stock:", ipad.stock)