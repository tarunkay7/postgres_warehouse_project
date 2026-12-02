
WITH order_items AS (
    SELECT *
    FROM {{ ref('stg_order_items') }}
),

orders AS (
    SELECT *
    FROM {{ ref('stg_orders') }}
),

enriched AS (
    SELECT
        oi.order_item_id,
        oi.order_id,
        o.user_id AS customer_id,
        o.restaurant_id,
        oi.menu_item_id,
        oi.quantity,
        oi.unit_price,
        oi.gross_item_amount,
        o.order_date

    FROM order_items oi

    LEFT JOIN orders o
        ON oi.order_id = o.order_id
)

SELECT *
FROM enriched

