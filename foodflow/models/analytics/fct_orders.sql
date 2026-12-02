WITH orders AS (
    SELECT *
    FROM {{ ref('stg_orders') }}
),

enriched_info AS (
    SELECT
        o.order_id,
        c.user_id AS customer_id,
        r.restaurant_id,
        o.address_id,
        o.order_created_at,
        o.order_date,
        o.order_status,
        o.total_amount,
        o.delivery_fee,
        o.tax_amount

    FROM orders o

    LEFT JOIN {{ ref('dim_customers') }} c
        ON o.user_id = c.user_id
    LEFT JOIN {{ ref('dim_restaurants') }} r
        ON o.restaurant_id = r.restaurant_id
)

SELECT *
FROM enriched_info