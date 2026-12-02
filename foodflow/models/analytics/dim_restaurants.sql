with source as
(
    select * from
    {{source('foodflow','restaurants')}}

),

renamed as
(
    select
    id as restaurant_id,
    name as restaurant_name,
    description,
    address_id,
    is_active,
    rating as restaurant_rating
    from
    source
)

select * from renamed