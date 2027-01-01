import os

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.cart_service import (
    CartNotFoundError,
    cart_summary,
    create_cart,
    remove_cart_item,
    set_cart_item,
)
from app.config import IMAGES_DIR
from app.db import get_session
from app.product_service import (
    ProductNotFoundError,
    get_product,
    list_categories,
    list_products_page,
)

app = FastAPI(title="Tienda API")

CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[CORS_ORIGIN],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
)

app.mount("/images", StaticFiles(directory=IMAGES_DIR), name="images")


class CartItemIn(BaseModel):
    quantity: int = Field(gt=0)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def get_products(
    cursor: int | None = None,
    limit: int = Query(default=12, ge=1, le=100),
    category_id: int | None = None,
    session: Session = Depends(get_session),
):
    return list_products_page(
        session,
        cursor=cursor,
        limit=limit,
        category_id=category_id,
    )


@app.get("/categories")
def get_categories(session: Session = Depends(get_session)):
    return list_categories(session)


@app.get("/products/{product_id}")
def read_product(product_id: int, session: Session = Depends(get_session)):
    try:
        return get_product(session, product_id)
    except ProductNotFoundError:
        raise HTTPException(status_code=404, detail="Product not found")


@app.post("/carts", status_code=201)
def post_cart(session: Session = Depends(get_session)):
    cart = create_cart(session)
    return cart_summary(session, cart.token)


@app.get("/carts/{token}")
def read_cart(token: str, session: Session = Depends(get_session)):
    try:
        return cart_summary(session, token)
    except CartNotFoundError:
        raise HTTPException(status_code=404, detail="Cart not found")


@app.put("/carts/{token}/items/{product_id}")
def put_cart_item(
    token: str,
    product_id: int,
    body: CartItemIn,
    session: Session = Depends(get_session),
):
    try:
        set_cart_item(session, token, product_id, body.quantity)
    except CartNotFoundError:
        raise HTTPException(status_code=404, detail="Cart not found")
    except ProductNotFoundError:
        raise HTTPException(status_code=404, detail="Product not found")
    return cart_summary(session, token)


@app.delete("/carts/{token}/items/{product_id}")
def delete_cart_item(
    token: str,
    product_id: int,
    session: Session = Depends(get_session),
):
    try:
        remove_cart_item(session, token, product_id)
    except CartNotFoundError:
        raise HTTPException(status_code=404, detail="Cart not found")
    return cart_summary(session, token)