import requests

resp = requests.get(
    'https://api.practicesoftwaretesting.com/products',
    timeout=10,
    )

print(resp.status_code)
print(resp.json()["total"])