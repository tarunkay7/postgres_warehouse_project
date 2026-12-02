
WITH source AS (

    SELECT *
    FROM {{ source('foodflow', 'order_items') }}

),

renamed AS (

    SELECT
        id AS order_item_id,
        order_id,
        menu_item_id,
        quantity,
        unit_price
    FROM source

),

calculated AS (

    SELECT
        *,
        quantity * unit_price AS gross_item_amount
    FROM renamed

)

SELECT *
FROM calculated
