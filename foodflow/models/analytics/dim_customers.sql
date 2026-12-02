with source as (

    select *
    from {{source('foodflow','users')}}

),

renamed as (
    select
    id as user_id,
    first_name,
    last_name,
    email,
    phone,
    address_id
    from source
)

select *
from renamed