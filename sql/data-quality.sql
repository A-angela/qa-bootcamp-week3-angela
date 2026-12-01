
# 1. Every order belongs to a customer that exists.
SELECT o.id AS order_id, o.customer_id
FROM orders o
LEFT JOIN customers c ON c.id = o.customer_id
WHERE c.id IS NULL;

# 2. No two customers share an email address.
SELECT LOWER(TRIM(email)) AS normalized_email,
       COUNT(*) AS customer_count,
       GROUP_CONCAT(id) AS customer_ids
FROM customers
WHERE email IS NOT NULL AND TRIM(email) <> ''
GROUP BY LOWER(TRIM(email))
HAVING COUNT(*) > 1;

# 3. Every order item has a quantity of at least 1.
SELECT id, order_id, quantity
FROM order_items
WHERE quantity IS NULL OR quantity < 1;

#4. No product has negative stock.
SELECT id, name, stock
FROM products
WHERE stock < 0;

# 5. Every order has at least one item.
SELECT id, order_id, quantity
FROM order_items
WHERE quantity < 1;
