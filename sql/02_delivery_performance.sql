-- Delivery performance by customer state.
-- Demonstrates date arithmetic, conditional aggregation and ranking.

SELECT
    c.customer_state                                                          AS state,
    COUNT(*)                                                                  AS delivered_orders,
    ROUND(AVG(DATE_DIFF('day', o.order_purchase_timestamp,
                               o.order_delivered_customer_date)), 1)          AS avg_delivery_days,
    ROUND(AVG(CASE
                WHEN o.order_delivered_customer_date <= o.order_estimated_delivery_date
                THEN 1.0 ELSE 0.0
              END) * 100, 1)                                                  AS on_time_rate_pct
FROM orders     o
JOIN customers  c ON c.customer_id = o.customer_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY c.customer_state
HAVING COUNT(*) >= 50
ORDER BY on_time_rate_pct DESC;
