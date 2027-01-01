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