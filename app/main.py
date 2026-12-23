from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from app.db import get_session
from app.product_service import list_products

app = FastAPI(title="Tienda API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def get_products(session: Session = Depends(get_session)):
    return list_products(session)