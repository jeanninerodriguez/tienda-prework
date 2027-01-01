import pytest


def test_create_cart_returns_201_and_an_empty_cart(client):
    response = client.post("/carts")

    assert response.status_code == 201
    body = response.json()
    assert body["token"]
    assert body["items"] == []
    assert body["total_cents"] == 0


def test_read_cart_returns_the_same_cart(client):
    token = client.post("/carts").json()["token"]

    response = client.get(f"/carts/{token}")

    assert response.status_code == 200
    assert response.json()["token"] == token


def test_unknown_cart_returns_404(client):
    response = client.get("/carts/no-existe")

    assert response.status_code == 404
    assert response.json()["detail"] == "Cart not found"


def test_put_item_ignores_the_price_sent_by_the_client(client, mouse):
    token = client.post("/carts").json()["token"]

    response = client.put(
        f"/carts/{token}/items/{mouse.id}",
        json={"quantity": 2, "price_cents": 10},
    )

    assert response.status_code == 200
    assert response.json()["total_cents"] == 5998


def test_put_unknown_product_returns_404(client):
    token = client.post("/carts").json()["token"]

    response = client.put(f"/carts/{token}/items/999", json={"quantity": 1})

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_put_in_unknown_cart_returns_404(client, mouse):
    response = client.put(f"/carts/no-existe/items/{mouse.id}", json={"quantity": 1})

    assert response.status_code == 404
    assert response.json()["detail"] == "Cart not found"


@pytest.mark.parametrize("quantity", [0, -1])
def test_put_invalid_quantity_returns_422(client, mouse, quantity):
    token = client.post("/carts").json()["token"]

    response = client.put(
        f"/carts/{token}/items/{mouse.id}", json={"quantity": quantity}
    )

    assert response.status_code == 422


def test_delete_twice_leaves_the_cart_empty(client, mouse):
    token = client.post("/carts").json()["token"]
    url = f"/carts/{token}/items/{mouse.id}"
    client.put(url, json={"quantity": 2})

    first = client.delete(url)
    second = client.delete(url)

    assert first.status_code == 200
    assert second.status_code == 200
    assert second.json()["items"] == []
    assert second.json()["total_cents"] == 0


def test_delete_in_unknown_cart_returns_404(client, mouse):
    response = client.delete(f"/carts/no-existe/items/{mouse.id}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Cart not found"