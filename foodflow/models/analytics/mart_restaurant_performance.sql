with orders as
(
   select * from
   {{ref('fct_orders')}}
),

restaurants as
(
   select * from
   {{ref('dim_restaurants')}}
),

restaurants_metrics as
(
    select
    r.restaurant_id,
    r.restaurant_name,
    count(o.order_id) as total_orders,
    sum(o.total_amount) as total_order_value,
    avg(o.total_amount) as avg_order_value


    from restaurants r
    left join orders o
    on r.restaurant_id = o.restaurant_id
    group by r.restaurant_id,r.restaurant_name
)

select * from restaurants_metrics