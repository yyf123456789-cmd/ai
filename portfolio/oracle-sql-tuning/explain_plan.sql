-- Explain the statement immediately before this script.
EXPLAIN PLAN FOR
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

SELECT *
FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PREDICATE +COST'));

-- For a cursor that has actually executed, prefer:
-- SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY_CURSOR(NULL, NULL, 'ALLSTATS LAST'));
