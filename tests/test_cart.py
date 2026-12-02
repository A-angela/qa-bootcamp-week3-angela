import requests

URL = "https://api.practicesoftwaretesting.com"


def test_add_product_to_cart(cart, product_id):
    response = requests.post(
        f"{URL}/carts/{cart}",
        json={
            "product_id": product_id,
            # "quantity": 1,
        },
        timeout=10,
    )

    assert response.status_code == 200

    cart_response = requests.get(
        f"{URL}/carts/{cart}",
        timeout=10,
    )

    assert cart_response.status_code == 200

    cart_items = cart_response.json()["cart_items"]

    assert any(
        item["product_id"] == product_id
        for item in cart_items
    )