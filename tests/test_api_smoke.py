import pytest


@pytest.mark.parametrize("path", ["/health", "/products", "/categories"])
def test_existing_routes_still_respond(client, path):
    response = client.get(path)

    assert response.status_code == 200