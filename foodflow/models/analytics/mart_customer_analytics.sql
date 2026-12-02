WITH customers AS (
    SELECT *
    FROM {{ ref('dim_customers') }}
),

orders AS (
    SELECT *
    FROM {{ ref('fct_orders') }}
),

customer_metrics AS (
    SELECT
        c.user_id AS customer_id,
        count(o.order_id) as total_orders,
        coalesce(sum(o.total_amount),0) as total_spending,
        avg(o.total_amount) as avg_order_value,
        min(o.order_date) as first_order_date,
        max(o.order_date) as last_order_date
        -- Total orders
        -- Total spending
        -- Average order value
        -- First order date
        -- Last order date

    FROM customers c

    LEFT JOIN orders o
        ON c.user_id  = o.customer_id

    GROUP BY
        c.user_id
)

SELECT *
FROM customer_metrics