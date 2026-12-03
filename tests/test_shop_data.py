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


def test_no_duplicate_customer_emails(db):
    query = """
        SELECT LOWER(TRIM(email)) AS normalized_email,
               COUNT(*) AS customer_count,
               GROUP_CONCAT(id) AS customer_ids
        FROM customers
        WHERE email IS NOT NULL AND TRIM(email) <> ''
        GROUP BY LOWER(TRIM(email))
        HAVING COUNT(*) > 1;
    """

    violations = db.execute(query).fetchall()

    assert not violations, (
        f"Found {len(violations)} duplicate email group(s): "
        f"{violations}"
    )