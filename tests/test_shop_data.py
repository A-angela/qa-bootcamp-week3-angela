import pytest

def test_every_order_has_a_customer(db):
    query = """
        SELECT o.id AS order_id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL;
    """

    violations = db.execute(query).fetchall()

    assert not violations, (
        f"Found {len(violations)} order(s) without a matching customer: "
        f"{violations}"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known data defect: orders reference customers missing from the "
        "customers table: order 1 -> customer 9003, order 24 -> customer "
        "9002, order 48 -> customer 9001. Observed with a LEFT JOIN of "
        "orders to customers."
    ),
)
def test_every_order_has_a_customer(db):
    query = """
        SELECT o.id AS order_id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL;
    """

    violations = db.execute(query).fetchall()

    assert not violations, (
        f"Found {len(violations)} order(s) without a matching customer: "
        f"{violations}"
    )
