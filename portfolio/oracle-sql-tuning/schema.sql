-- Synthetic demo schema. Run only in a disposable test schema.
CREATE TABLE demo_customer (
    customer_id   NUMBER(10)    NOT NULL,
    customer_name VARCHAR2(100) NOT NULL,
    CONSTRAINT pk_demo_customer PRIMARY KEY (customer_id)
);

CREATE TABLE demo_order (
    order_id      NUMBER(12)    NOT NULL,
    customer_id   NUMBER(10)    NOT NULL,
    order_date    DATE          NOT NULL,
    order_status  VARCHAR2(20)  NOT NULL,
    total_amount  NUMBER(12,2)  NOT NULL,
    CONSTRAINT pk_demo_order PRIMARY KEY (order_id),
    CONSTRAINT fk_demo_order_customer
      FOREIGN KEY (customer_id) REFERENCES demo_customer(customer_id)
);

INSERT INTO demo_customer
SELECT LEVEL, 'Customer ' || TO_CHAR(LEVEL)
FROM dual CONNECT BY LEVEL <= 1000;

INSERT INTO demo_order
SELECT LEVEL,
       MOD(LEVEL, 1000) + 1,
       DATE '2024-01-01' + MOD(LEVEL, 730),
       CASE MOD(LEVEL, 4)
         WHEN 0 THEN 'NEW'
         WHEN 1 THEN 'PAID'
         WHEN 2 THEN 'SHIPPED'
         ELSE 'CANCELLED'
       END,
       ROUND(MOD(LEVEL * 37, 100000) / 100, 2)
FROM dual CONNECT BY LEVEL <= 100000;

COMMIT;

BEGIN
  DBMS_STATS.GATHER_TABLE_STATS(USER, 'DEMO_CUSTOMER');
  DBMS_STATS.GATHER_TABLE_STATS(USER, 'DEMO_ORDER');
END;
/
