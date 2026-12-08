-- Sargable date range: avoids applying TO_CHAR to the indexed date column.
-- Candidate index (validate with actual plans and workload before keeping):
-- CREATE INDEX ix_demo_order_date_status_customer
--   ON demo_order(order_date, order_status, customer_id);

SELECT c.customer_id,
       c.customer_name,
       COUNT(*) AS order_count,
       SUM(o.total_amount) AS total_amount
FROM demo_order o
JOIN demo_customer c
  ON c.customer_id = o.customer_id
WHERE o.order_date >= DATE '2025-01-01'
  AND o.order_date <  DATE '2025-02-01'
  AND o.order_status <> 'CANCELLED'
GROUP BY c.customer_id, c.customer_name
ORDER BY total_amount DESC;

-- Index choice is workload-dependent. Compare plans, logical reads and elapsed time.
