-- Monthly revenue by product category (English names).
-- Demonstrates multi-table joins, date truncation and aggregation.

SELECT
    DATE_TRUNC('month', o.order_purchase_timestamp)        AS order_month,
    COALESCE(t.product_category_name_english, 'unknown')   AS category,
    COUNT(DISTINCT o.order_id)                             AS orders,
    ROUND(SUM(i.price), 2)                                AS revenue,
    ROUND(SUM(i.freight_value), 2)                        AS freight
FROM orders            o
JOIN order_items       i ON i.order_id = o.order_id
JOIN products          p ON p.product_id = i.product_id
LEFT JOIN category_translation t
       ON t.product_category_name = p.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY 1, 2
ORDER BY order_month, revenue DESC;
