-- RFM segmentation in pure SQL using window functions (NTILE).
-- Demonstrates CTEs, window functions and CASE-based labelling.

WITH customer_orders AS (
    SELECT
        c.customer_unique_id,
        o.order_id,
        o.order_purchase_timestamp,
        p.payment_value
    FROM orders     o
    JOIN customers  c ON c.customer_id = o.customer_id
    JOIN (
        SELECT order_id, SUM(payment_value) AS payment_value
        FROM order_payments
        GROUP BY order_id
    ) p ON p.order_id = o.order_id
    WHERE o.order_status = 'delivered'
),
rfm AS (
    SELECT
        customer_unique_id,
        DATE_DIFF('day', MAX(order_purchase_timestamp),
                  (SELECT MAX(order_purchase_timestamp) FROM customer_orders)) AS recency,
        COUNT(DISTINCT order_id)                                               AS frequency,
        SUM(payment_value)                                                     AS monetary
    FROM customer_orders
    GROUP BY customer_unique_id
),
scored AS (
    SELECT
        *,
        NTILE(4) OVER (ORDER BY recency DESC)   AS r,   -- recent = high score
        NTILE(4) OVER (ORDER BY frequency ASC)  AS f,
        NTILE(4) OVER (ORDER BY monetary ASC)   AS m
    FROM rfm
)
SELECT
    customer_unique_id,
    recency, frequency, monetary,
    r, f, m,
    (r + f + m) AS rfm_score,
    CASE
        WHEN r + f + m >= 10           THEN 'Champions'
        WHEN r >= 3 AND f >= 3         THEN 'Loyal'
        WHEN r >= 3                    THEN 'Recent / Promising'
        WHEN f >= 3                    THEN 'At risk'
        ELSE 'Hibernating'
    END AS segment
FROM scored
ORDER BY rfm_score DESC;
