SELECT *
FROM {{ source('foodflow', 'orders') }};