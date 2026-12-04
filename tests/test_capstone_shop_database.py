""" Test that every order must reference a customer in the company """

import pytest
from pathlib import Path
import sqlite3


DATABASE_PATH = Path(__file__).parents[1] / "data" / "shop.db"


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known data defect: orders reference customers missing from the "
        "customers table: order 1 -> customer 9003, order 24 -> customer "
        "9002, order 48 -> customer 9001. Observed with a LEFT JOIN of "
        "orders to customers."
    ),
)
def test_every_order_has_a_customer():
    connection = sqlite3.connect(
        f"file:{DATABASE_PATH}?mode=ro",
        uri=True,
    )

    try:
        query = """
            SELECT o.id AS order_id, o.customer_id
            FROM orders AS o
            LEFT JOIN customers AS c
                ON c.id = o.customer_id
            WHERE c.id IS NULL;
        """

        violations = connection.execute(query).fetchall()
    finally:
        connection.close()

    assert not violations, (
        f"Found {len(violations)} order(s) without a matching customer: "
        f"{violations}"
    )

def test_every_order_item_has_a_product():
    connection = sqlite3.connect(
        f"file:{DATABASE_PATH}?mode=ro",
        uri=True,
    )

    try:
        query = """
            SELECT oi.id AS order_item_id, oi.product_id
            FROM order_items AS oi
            LEFT JOIN products AS p
                ON p.id = oi.product_id
            WHERE p.id IS NULL;
        """

        violations = connection.execute(query).fetchall()
    finally:
        connection.close()

    assert not violations, (
        f"Found {len(violations)} order item(s) without a matching product: "
        f"{violations}"
    )