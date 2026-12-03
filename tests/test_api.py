import requests

URL = "https://api.practicesoftwaretesting.com"

def test_get_products():
    resp = requests.get(f"{URL}/products", timeout=10)

    assert resp.status_code == 200

    assert resp.json()["total"] > 0

def test_first_product_has_name_and_price():
    resp = requests.get(f"{URL}/products", timeout=10)

    first_product = resp.json()["data"][0]

    assert "name" in first_product
    assert "price" in first_product
