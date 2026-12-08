-- Baseline query: broad date filter and customer join.
SELECT c.customer_id,
       c.customer_name,
       COUNT(o.order_id) AS order_count,
       SUM(o.total_amount) AS total_amount
FROM demo_customer c
JOIN demo_order o
  ON o.customer_id = c.customer_id
WHERE TO_CHAR(o.order_date, 'YYYYMM') = '202501'
  AND o.order_status <> 'CANCELLED'
GROUP BY c.customer_id, c.customer_name
ORDER BY total_amount DESC;
