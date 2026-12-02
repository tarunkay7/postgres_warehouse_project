
WITH source AS (

    SELECT *
    FROM {{ source('foodflow', 'orders') }}

),

renamed AS (

    SELECT
        id AS order_id,
        user_id,
        restaurant_id,
        address_id,
        created_at AS order_created_at,
        status AS order_status,
        total_amount,
        delivery_fee,
        tax_amount
    FROM source

),

calculated AS (

    SELECT
        *,
        order_created_at::DATE AS order_date,
        EXTRACT(YEAR FROM order_created_at)::INT AS order_year,
        EXTRACT(MONTH FROM order_created_at)::INT AS order_month
    FROM renamed

)

SELECT *
FROM calculated
