import pytest
import requests

URL = "https://api.practicesoftwaretesting.com"

@pytest.fixture
def cart():
    #Create a new cart
    response = requests.post(
        f"{URL}/carts",
        timeout = 10,
    )

    cart_id = response.json()["id"]
    print(f"Created cart ID: {cart_id}")

    #Give the cart_id to the test
    yield cart_id

    #Delete the cart after the test is done
    requests.delete(
            f"{URL}/carts/{cart_id}",
            timeout=10,
        )

@pytest.fixture
def product_id():
    response = requests.get(
        f"{URL}/products",
        timeout=10,
    )

    assert response.status_code == 200

    products = response.json()["data"]
    assert products, "The products catalogue is empty"

    return products[0]["id"]

# DB FIXTURE

import sqlite3
from pathlib import Path

@pytest.fixture
def db():
    database_path = Path(__file__).parents[1] / "data" / "shop.db"

    connection = sqlite3.connect(database_path)

    try:
        yield connection
    finally:
        connection.close()