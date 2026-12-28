import logging
import os
from sqlalchemy import create_engine, event, select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from datetime import date

from app.product_service import change_price, ProductNotFoundError
from app.product_model import Base, Category, Product, PriceHistory

log_level = os.environ.get("LOG_LEVEL", "INFO").strip().upper()
logging.basicConfig(level=log_level, format="%(asctime)s %(levelname)s %(name)s %(message)s", )

database_url = os.environ.get("DATABASE_URL", "sqlite:///:memory:")
engine = create_engine(database_url, echo=False)

if engine.dialect.name == "sqlite":
    @event.listens_for(engine, "connect")
    def activar_claves_ajenas(conexion, _):
        conexion.execute("PRAGMA foreign_keys=ON")

Base.metadata.create_all(engine)

session = Session(engine)

tablets = Category(name="tablets")
perifericos = Category(name="perifericos")

ipad = Product(name="iPad", category=tablets, price_cents=44900, stock=1)
mouse = Product(name="Mouse", category=perifericos, price_cents=2499, stock=0)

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

try:
    historial = PriceHistory(product_id=99, changed_on=date.today(), price_cents=39900, )
    session.add(historial)
    session.commit()
    print("PriceHistory id:", historial.id)
except IntegrityError:
    session.rollback()
    print("No existe este producto:", historial.product_id)


enero = PriceHistory(product_id=ipad.id, changed_on=date(2026, 1, 1), price_cents=44900, )
febrero = PriceHistory(product_id=ipad.id, changed_on=date(2026, 2, 1), price_cents=39900, )
session.add_all([enero, febrero])
session.commit()

for cambio in ipad.price_history:
    print(cambio.changed_on, cambio.price_cents / 100)


print("Mouse:", mouse.price_history)

for cambio in mouse.price_history:
    print("Cambio del mouse:", cambio.price_cents)

print("Fin")

resultado = change_price(session, ipad.id, 37900)
print("Registrado:", resultado.price_cents)
print("Precio actual:", ipad.price_cents)
print("Cambios del iPad:", len(ipad.price_history))


resultado_igual = change_price(session, ipad.id, 37900)
print("Mismo precio -> retorno:", resultado_igual, "| cambios:", len(ipad.price_history))

try:
    change_price(session, ipad.id, -500)
except ValueError as error:
    print("Rechazado:", error)

try:
    change_price(session, 99, 29900)
except ProductNotFoundError as error:
    print("No encontrado:", error)

cambio_marzo = change_price(session, ipad.id, 39900, changed_on=date(2026, 3, 1),)
print("Marzo -> fecha:", cambio_marzo.changed_on, "| precio:", cambio_marzo.price_cents)

for cambio in ipad.price_history:
    print(cambio.changed_on, cambio.price_cents)

try:
    session.delete(ipad)
    session.commit()
    print("iPad borrado")
except IntegrityError as error:
    session.rollback()
    print("No se pudo borrar:", error.orig)

filas = session.scalars(select(PriceHistory)).all()
print("Filas en el histórico:", len(filas))